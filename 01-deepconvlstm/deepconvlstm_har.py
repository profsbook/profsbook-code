"""
DeepConvLSTM for Human Activity Recognition (PyTorch)
------------------------------------------------------
ProfsBook video: "DeepConvLSTM Explained: Deep Learning for Wearable Sensors + PyTorch Code"

Paper:   F. J. Ordóñez and D. Roggen, "Deep Convolutional and LSTM Recurrent Neural Networks
         for Multimodal Wearable Activity Recognition", Sensors 16(1):115, 2016.
         https://doi.org/10.3390/s16010115
Dataset: UCI Human Activity Recognition Using Smartphones (Anguita et al., 2013)
         https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones

The paper used the OPPORTUNITY and Skoda datasets. Here we apply the same architecture to the
UCI HAR dataset because it is small and easy to download, so you can run everything on a laptop.

Run:  python deepconvlstm_har.py            (downloads the data automatically)
      python deepconvlstm_har.py --epochs 30
"""
import argparse, os, zipfile, urllib.request
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report

URL = "https://archive.ics.uci.edu/static/public/240/human+activity+recognition+using+smartphones.zip"
SIGNALS = ["body_acc_x", "body_acc_y", "body_acc_z",
           "body_gyro_x", "body_gyro_y", "body_gyro_z",
           "total_acc_x", "total_acc_y", "total_acc_z"]
ACTIVITIES = ["Walking", "Upstairs", "Downstairs", "Sitting", "Standing", "Lying"]


# ---------------------------------------------------------------- 1. data
def download_uci_har(data_dir="data"):
    """Download and unzip UCI HAR. Returns the path to the 'UCI HAR Dataset' folder."""
    target = os.path.join(data_dir, "UCI HAR Dataset")
    if os.path.isdir(target):
        return target
    os.makedirs(data_dir, exist_ok=True)
    outer = os.path.join(data_dir, "uci_har.zip")
    if not os.path.exists(outer):
        print("Downloading UCI HAR (~60 MB)...")
        urllib.request.urlretrieve(URL, outer)
    with zipfile.ZipFile(outer) as z:
        z.extractall(data_dir)
    inner = os.path.join(data_dir, "UCI HAR Dataset.zip")      # the download contains a zip inside a zip
    if os.path.exists(inner):
        with zipfile.ZipFile(inner) as z:
            z.extractall(data_dir)
    if not os.path.isdir(target):
        raise FileNotFoundError("Could not find 'UCI HAR Dataset'. Download it manually from the UCI page "
                                "and unzip it into the data/ folder.")
    return target


def load_split(root, split):
    """Returns X with shape (windows, 128 time steps, 9 channels) and y with labels 0..5."""
    folder = os.path.join(root, split, "Inertial Signals")
    X = np.stack([np.loadtxt(os.path.join(folder, f"{s}_{split}.txt")) for s in SIGNALS], axis=-1)
    y = np.loadtxt(os.path.join(root, split, f"y_{split}.txt")).astype(int) - 1
    return X.astype(np.float32), y


# ---------------------------------------------------------------- 2. model
class DeepConvLSTM(nn.Module):
    """C(64)-C(64)-C(64)-C(64)-R(128)-R(128)-Softmax, as in Ordóñez & Roggen (2016).

    The convolutions slide along TIME only (kernel 5x1), so each sensor channel keeps its own
    feature maps. The LSTM then reads the 64 x channels features at every remaining time step.
    """
    def __init__(self, n_channels=9, n_classes=6, n_filters=64, kernel=5, lstm_units=128, dropout=0.5):
        super().__init__()
        layers, in_ch = [], 1
        for _ in range(4):
            layers += [nn.Conv2d(in_ch, n_filters, kernel_size=(kernel, 1)), nn.ReLU()]
            in_ch = n_filters
        self.conv = nn.Sequential(*layers)
        self.dropout = nn.Dropout(dropout)
        self.lstm = nn.LSTM(n_filters * n_channels, lstm_units, num_layers=2, batch_first=True)
        self.fc = nn.Linear(lstm_units, n_classes)

    def forward(self, x):                 # x: (batch, time, channels)
        x = x.unsqueeze(1)                # (batch, 1, time, channels)
        x = self.conv(x)                  # (batch, 64, time-16, channels)
        b, f, t, c = x.shape
        x = x.permute(0, 2, 1, 3).reshape(b, t, f * c)   # (batch, time-16, 64*channels)
        x, _ = self.lstm(self.dropout(x)) # (batch, time-16, 128)
        x = self.dropout(x[:, -1, :])     # keep the LAST time step, like the paper
        return self.fc(x)                 # class scores (softmax is inside the loss)


# ---------------------------------------------------------------- 3. train / evaluate
def evaluate(model, loader, device):
    model.eval(); preds, labels = [], []
    with torch.no_grad():
        for xb, yb in loader:
            preds.append(model(xb.to(device)).argmax(1).cpu()); labels.append(yb)
    return torch.cat(labels).numpy(), torch.cat(preds).numpy()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data_dir", default="data")
    p.add_argument("--epochs", type=int, default=20)
    p.add_argument("--batch_size", type=int, default=100)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()
    torch.manual_seed(args.seed); np.random.seed(args.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"

    root = download_uci_har(args.data_dir)
    X_train, y_train = load_split(root, "train")
    X_test, y_test = load_split(root, "test")
    print(f"train {X_train.shape}  test {X_test.shape}")

    # normalise each channel using TRAINING statistics only
    mean = X_train.mean(axis=(0, 1)); std = X_train.std(axis=(0, 1)) + 1e-8
    X_train = (X_train - mean) / std; X_test = (X_test - mean) / std

    train_dl = DataLoader(TensorDataset(torch.tensor(X_train), torch.tensor(y_train)), batch_size=args.batch_size, shuffle=True)
    test_dl = DataLoader(TensorDataset(torch.tensor(X_test), torch.tensor(y_test)), batch_size=256)

    model = DeepConvLSTM(n_channels=X_train.shape[2], n_classes=len(ACTIVITIES)).to(device)
    print(f"parameters: {sum(p.numel() for p in model.parameters()):,}")
    opt = torch.optim.RMSprop(model.parameters(), lr=args.lr, alpha=0.9)   # RMSProp, decay 0.9
    loss_fn = nn.CrossEntropyLoss()

    for epoch in range(1, args.epochs + 1):
        model.train(); total = 0.0
        for xb, yb in train_dl:
            xb, yb = xb.to(device), yb.to(device)
            opt.zero_grad(); loss = loss_fn(model(xb), yb); loss.backward(); opt.step()
            total += loss.item() * len(xb)
        y_true, y_pred = evaluate(model, test_dl, device)
        print(f"epoch {epoch:2d}  loss {total/len(train_dl.dataset):.4f}  "
              f"test acc {accuracy_score(y_true, y_pred):.3f}  weighted F1 {f1_score(y_true, y_pred, average='weighted'):.3f}")

    y_true, y_pred = evaluate(model, test_dl, device)
    print("\n" + classification_report(y_true, y_pred, target_names=ACTIVITIES, digits=3))
    print("Confusion matrix (rows = true, cols = predicted):\n", confusion_matrix(y_true, y_pred))
    torch.save(model.state_dict(), "deepconvlstm_har.pt")
    print("Saved model to deepconvlstm_har.pt")


if __name__ == "__main__":
    main()
