"""AI direction finder for a magnetometer metal detector (simulation).

A detector head carries 4 three-axis magnetometers in a square, plus an IMU that
gives heading. A buried iron object is modelled as a magnetic dipole. We simulate
walks over the ground, cut the recordings into 1-second sliding windows, and
train a model to answer two questions:

  1. Am I getting closer to the object or further away?
  2. Which way should I turn: left, straight ahead, or right?

We compare three sensor setups: 1 magnetometer, 4 magnetometers, and
4 magnetometers + IMU heading.

Everything here is SIMULATED data. Real sensors add calibration errors, tilt,
soil noise and other metal (see README for tips).

Run:  python metal_ai.py
Needs: numpy, scikit-learn
"""
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

MU0_4PI = 1e-7            # mu0 / (4 pi), in SI units
FS = 50                   # samples per second
WIN = FS                  # 1-second windows
EARTH = np.array([20000.0, 5000.0, -45000.0])  # Earth's field in nT (x=north, y=east, z=up)
HEAD_H = 0.15             # detector head height above ground (m)
SPACING = 0.20            # square side of the 4-magnetometer array (m)
NOISE = 2.0               # sensor noise per axis (nT)
# sensor positions in the head frame (x = forward, y = left)
SENSORS = np.array([[+1, +1], [+1, -1], [-1, +1], [-1, -1]]) * SPACING / 2


def dipole_field(pos, src, m):
    """Field in nT at points pos (N,3) from a dipole m (A m^2) at src (3,)."""
    r = pos - src
    d = np.linalg.norm(r, axis=1, keepdims=True)
    rh = r / d
    B = MU0_4PI * (3 * (rh @ m)[:, None] * rh - m) / d ** 3
    return B * 1e9


def simulate_walk(rng, seconds=20):
    """One walk near a buried object. Returns sensor data, heading and labels."""
    depth = rng.uniform(0.1, 0.4)
    src = np.array([0.0, 0.0, -depth])
    m = rng.normal(0, 1, 3)
    m = m / np.linalg.norm(m) * rng.uniform(0.2, 1.0)   # A m^2: small iron object
    n = seconds * FS
    # start 1-2.5 m away, walk at 0.3-0.7 m/s with a slowly wandering heading
    start_r, start_a = rng.uniform(1.0, 2.5), rng.uniform(0, 2 * np.pi)
    p = np.array([start_r * np.cos(start_a), start_r * np.sin(start_a)])
    heading = np.arctan2(-p[1], -p[0]) + rng.normal(0, 1.2)
    turn = 0.0
    speed = rng.uniform(0.3, 0.7)
    pos, yaw = np.zeros((n, 2)), np.zeros(n)
    for i in range(n):
        turn = 0.97 * turn + rng.normal(0, 0.08)
        heading += turn / FS * 5
        p = p + speed / FS * np.array([np.cos(heading), np.sin(heading)])
        pos[i], yaw[i] = p, heading
    # field at each of the 4 sensors, in the head frame
    c, s = np.cos(yaw), np.sin(yaw)
    mags = np.zeros((n, 4, 3))
    for k, (fx, fy) in enumerate(SENSORS):
        world = np.c_[pos[:, 0] + c * fx - s * fy, pos[:, 1] + s * fx + c * fy, np.full(n, HEAD_H)]
        B = dipole_field(world, src, m) + EARTH
        # rotate world field into the head frame (yaw only)
        bx = c * B[:, 0] + s * B[:, 1]
        by = -s * B[:, 0] + c * B[:, 1]
        mags[:, k] = np.c_[bx, by, B[:, 2]] + rng.normal(0, NOISE, (n, 3))
    imu_yaw = yaw + np.cumsum(rng.normal(0, 0.002, n))   # gyro heading with slow drift
    dist = np.linalg.norm(pos, axis=1)
    bearing = np.arctan2(-pos[:, 1], -pos[:, 0]) - yaw    # direction to object, relative to heading
    bearing = (bearing + np.pi) % (2 * np.pi) - np.pi
    return mags, imu_yaw, dist, bearing


def windows(mags, imu_yaw, dist, bearing, setup):
    """Cut a walk into 1 s windows (50% overlap) and build features + labels."""
    X, y_close, y_turn = [], [], []
    for a in range(0, len(dist) - WIN, WIN // 2):
        b = a + WIN
        if dist[a:b].min() > 1.5:          # too far away: no useful signal
            continue
        w = mags[a:b] - mags[a:b].mean(axis=(0, 1))   # remove Earth's field (window mean)
        if setup == "1 magnetometer":
            sig = np.linalg.norm(mags[a:b, 0], axis=1)
            sig = sig - sig[0]
            f = [sig[-1], sig.max() - sig.min(), np.polyfit(np.arange(WIN), sig, 1)[0]]
        else:
            front = w[:, :2].mean(axis=1) - w[:, 2:].mean(axis=1)      # front minus back
            left = w[:, [0, 2]].mean(axis=1) - w[:, [1, 3]].mean(axis=1)  # left minus right
            tot = np.linalg.norm(mags[a:b], axis=2).mean(axis=1)
            tot = tot - tot[0]
            f = list(front.mean(axis=0)) + list(left.mean(axis=0)) + list(front[-1] - front[0]) \
                + list(left[-1] - left[0]) + [tot[-1], tot.max() - tot.min()]
            if setup == "4 magnetometers + IMU":
                dyaw = imu_yaw[b - 1] - imu_yaw[a]
                f += [dyaw, np.sin(dyaw), np.cos(dyaw)]
        X.append(f)
        y_close.append(int(dist[b - 1] < dist[a]))                 # 1 = getting closer
        bt = bearing[b - 1]
        y_turn.append(0 if bt > 0.5 else 2 if bt < -0.5 else 1)   # left / ahead / right
    return X, y_close, y_turn


def dataset(seed, walks, setup):
    rng = np.random.default_rng(seed)
    X, yc, yt = [], [], []
    for _ in range(walks):
        a, b, c = windows(*simulate_walk(rng), setup)
        X += a; yc += b; yt += c
    return np.array(X), np.array(yc), np.array(yt)


if __name__ == "__main__":
    results = {}
    for setup in ["1 magnetometer", "4 magnetometers", "4 magnetometers + IMU"]:
        Xtr, yc_tr, yt_tr = dataset(1, 400, setup)      # training walks
        Xte, yc_te, yt_te = dataset(2, 150, setup)      # new walks, never seen
        m1 = RandomForestClassifier(200, random_state=0).fit(Xtr, yc_tr)
        m2 = RandomForestClassifier(200, random_state=0).fit(Xtr, yt_tr)
        a1 = accuracy_score(yc_te, m1.predict(Xte))
        a2 = accuracy_score(yt_te, m2.predict(Xte))
        results[setup] = (a1, a2)
        print(f"{setup:24s} windows: train {len(Xtr)}, test {len(Xte)} | "
              f"closer/further: {a1:.1%} | turn left/ahead/right: {a2:.1%}")
    print("\nGuessing the most common answer:")
    print(f"  closer/further {max(np.mean(yc_te), 1 - np.mean(yc_te)):.1%} | "
          f"turn {np.bincount(yt_te).max() / len(yt_te):.1%}")
