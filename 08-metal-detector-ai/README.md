# 08 · AI direction finder for a magnetometer metal detector

Free code for the ProfsBook video "Build an AI Metal Detector Direction Finder With 4 Magnetometers + IMU".
Video: link coming soon

A viewer is building a metal detector with 4 high-end magnetometers and asked how to use AI to tell
whether he is walking the right way. This folder simulates exactly that setup and trains a model to answer:

1. **Am I getting closer or further away?**
2. **Should I turn left, go straight, or turn right?**

## What it simulates
- A buried iron object as a magnetic dipole, 0.1 to 0.4 m deep, random orientation.
- A detector head 0.15 m above the ground with **4 three-axis magnetometers** on a 0.20 m square.
- Earth's field, 2 nT sensor noise, and an **IMU heading** with slow gyro drift.
- 400 training walks and 150 new test walks at 0.3 to 0.7 m/s, sampled at 50 Hz.
- 1-second sliding windows (50% overlap), only within 1.5 m of the object.

## Results (from `expected_output.txt`)
| Setup | Closer / further | Turn left / ahead / right |
|---|---|---|
| 1 magnetometer | 51.9% | 43.4% |
| 4 magnetometers | 85.4% | 70.6% |
| 4 magnetometers + IMU | 84.9% | 75.6% |
| Guessing the most common answer | 51.4% | 44.3% |

Why one magnetometer fails: a buried object can make the total field go **up or down**, depending on how
it is magnetised, so a rising reading does not always mean "closer". Differences between sensors (the
gradient) show where the field changes fastest, which points towards the object. The IMU adds how you
turned during the window, which helps most with "which way to turn".

## Run it
```
pip install numpy scikit-learn
python metal_ai.py
```

## Moving to real sensors
- Calibrate each magnetometer (hard and soft iron) and align their axes. Small tilt or pointing errors
  create fake gradients (Myers et al., 2025).
- Record the head's tilt as well as heading. The IMU's accelerometer gives pitch and roll.
- Log position if you can. Position-indexed data lets you build a map of the response (Fletcher et al., 2025).
- Label real sweeps over a test object you buried yourself at known spots, then retrain.
- Start with simple features and a random forest like here. Move to a CNN or LSTM on raw windows once you
  have a few thousand labelled windows (Wu et al., 2021; Gastaldo et al., 2026).

## Papers
- Myers, Lathrop & Lekic (2025). Enabling small anomaly detection using finite-difference magnetic gradiometry. *Geophysics* 90(4). https://doi.org/10.1190/geo2024-0005.1
- Fletcher et al. (2025). Evaluation of a low-power computer vision-based positioning system for a handheld landmine detector using AprilTag markers. *Instruments* 9(4), 27. https://doi.org/10.3390/instruments9040027
- Gastaldo et al. (2026). A two-dimensional (2-D) sensor network architecture with artificial intelligence models for the detection of magnetic anomalies. *Sensors* 26(3), 764. https://doi.org/10.3390/s26030764
- Wu, Huang, Li & Deng (2021). Vector magnetic anomaly detection via an attention mechanism deep-learning model. *Applied Sciences* 11(23), 11533. https://doi.org/10.3390/app112311533

All data here is simulated. Real results will differ.
