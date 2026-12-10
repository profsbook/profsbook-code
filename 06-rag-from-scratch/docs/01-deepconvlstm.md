# 01 · DeepConvLSTM: Human Activity Recognition from Wearable Sensors

Code for the ProfsBook video **"DeepConvLSTM Explained: Deep Learning for Wearable Sensors (+ Free PyTorch Code)"**
▶️ Video: _link coming soon_

This folder rebuilds the DeepConvLSTM model in PyTorch and trains it to recognise six everyday activities
(walking, walking upstairs, walking downstairs, sitting, standing, lying) from smartphone accelerometer and gyroscope signals.

## The paper
F. J. Ordóñez and D. Roggen, **"Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition"**,
*Sensors*, 16(1):115, 2016. https://doi.org/10.3390/s16010115
Original code by the authors: https://github.com/sussexwearlab/DeepConvLSTM

The paper tested the model on the OPPORTUNITY and Skoda datasets. We use the **UCI HAR** dataset instead, because it is
small (about 60 MB) and downloads in one click, so you can train on a normal laptop CPU in a few minutes.

## The model
```
input window (128 time steps x 9 channels)
 -> Conv(64, kernel 5) -> ReLU      x4   (convolution along time only, no pooling)
 -> Dropout 0.5
 -> LSTM(128) -> LSTM(128)
 -> last time step -> Dropout 0.5 -> Linear -> 6 activity scores
```

## Run it
```bash
pip install -r requirements.txt
python deepconvlstm_har.py               # downloads UCI HAR into ./data the first time
python deepconvlstm_har.py --epochs 30   # train longer
```
Prefer the browser? Upload `deepconvlstm_har.py` to Google Colab or Kaggle and run `!python deepconvlstm_har.py`.

If the automatic download fails, download the dataset from the
[UCI page](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones),
unzip it, and make sure you have the folder `data/UCI HAR Dataset/`.

The script prints test accuracy and weighted F1 after every epoch, then a per-class report and a confusion matrix,
and saves the trained weights to `deepconvlstm_har.pt`.

## Notes on our choices
- **Optimiser:** RMSProp with decay 0.9 and batch size 100, as in the paper. The learning rate (1e-3) is our choice.
- **Normalisation:** each channel is standardised with the training set's mean and standard deviation.
- **Train/test split:** UCI HAR's official split uses different people for training and testing, so the score shows how well
  the model works on people it has never seen.
- Results will differ a little between runs and machines. Post yours in the video comments!

## Try this next
1. Remove the LSTM and use only the convolutions. How much does the score drop?
2. Train on accelerometer channels only (the first 3 or last 3). The paper found that combining sensors helps a lot.
3. Change the window length or the number of filters.

## Dataset credit
D. Anguita, A. Ghio, L. Oneto, X. Parra and J. L. Reyes-Ortiz, "A Public Domain Dataset for Human Activity Recognition
Using Smartphones", ESANN 2013. Licensed CC BY 4.0.
