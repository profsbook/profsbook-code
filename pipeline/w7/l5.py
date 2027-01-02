"""L5: AI Metal Detector Direction Finder With 4 Magnetometers + IMU (Free Python Code)."""
SAY = [("IMU", "I M U"), ("IMUs", "I M Us"), ("AI", "A I"), ("nT", "nanotesla"), ("49,500", "forty nine thousand five hundred"),
       ("1,425", "one thousand four hundred and twenty five"), ("1,416", "one thousand four hundred and sixteen"),
       ("51.9", "fifty one point nine"), ("85.4", "eighty five point four"), ("84.9", "eighty four point nine"),
       ("43.4", "forty three point four"), ("70.6", "seventy point six"), ("75.6", "seventy five point six"),
       ("51.4", "fifty one point four"), ("44.3", "forty four point three"), ("0.2", "zero point two"), ("0.5", "zero point five"),
       ("UXO", "U X O"), ("CNN", "C N N"), ("LSTM", "L S T M"), ("GitHub", "Git Hub"), ("TetraMag", "Tetra Mag"),
       ("metal_ai.py", "metal A I dot py")]
F = "metal_ai.py"
def code(*lines, hl=None): return {"type": "code", "file": F, "lines": list(lines), "hl": hl or [], "size": 30}
def tab(cols, rows, widths=None, hl=None, step=0.2): return {"type": "table", "cols": cols, "rows": rows, "widths": widths, "hl": hl or [], "step": step}

SCENES = [
dict(title="A viewer's question", lines=[
 ("A viewer left a great comment on my IMU video. He's building a very sensitive metal detector, and he's already ordered four high-end magnetometers.", {"type": "big", "text": [("4 magnetometers", "teal"), ("and one big question", "white")]}),
 ("His question was: can I use all this data to train an AI model that tells me if I'm going the right way or the wrong way?", {"type": "big", "text": [("Am I going", "white"), ("the right way?", "amber")]}),
 ("So in this video, I'll answer that properly. How metal shows up on a magnetometer, why four sensors are better than one, what an IMU adds, and how to train the AI.", {"type": "steps", "items": ["The physics", "4 sensors", "The IMU", "The AI"]}),
 ("And I'll share free Python code that simulates his exact setup, so you can see the real numbers. I also found four research papers on this, and they're all linked in the description.", {"type": "big", "text": [("Free Python code", "teal"), ("+ 4 research papers", "white")]}),
]),
dict(title="How metal shows up", lines=[
 ("A magnetometer measures the magnetic field around it. Even with no metal nearby, it sees Earth's field, which is around 50,000 nanotesla. In my simulation I use 49,500.", {"type": "number", "value": "49,500 nT", "label": "Earth's field in the simulation", "col": "teal"}),
 ("A buried piece of iron gets magnetised by Earth's field and becomes a tiny magnet. Physicists call that a magnetic dipole.", {"type": "big", "text": [("Buried iron", "white"), ("= a tiny magnet", "amber")]}),
 ("Its field falls off very fast, with the cube of the distance. Double the distance, and the field drops about eight times.", {"type": "big", "text": [("Twice as far", "white"), ("about 8 times weaker", "coral")]}),
 ("Here are real numbers from my simulation: a small iron object, a quarter of a metre deep. Directly above it, the total field changes by 1,425 nanotesla. Half a metre to the side, about 82. One metre away, 38. At one and a half metres, only 14.", tab(["distance to the side", "change in total field"], [["0 m", "+1,425 nT"], ["0.5 m", "-82 nT"], ["1.0 m", "-38 nT"], ["1.5 m", "-14 nT"]], [520, 560])),
 ("So the signal is tiny compared with Earth's field, and it's only useful within a metre or so. That's why the AI needs to be clever about it.", None),
]),
dict(title="The sign trap", lines=[
 ("Now look at that table again. Directly above, the field went up. But half a metre to the side, it went down.", {"type": "big", "text": [("Up above,", "teal"), ("down to the side", "coral")]}),
 ("And it gets worse. Take the same object, flip it upside down, and directly above it the field now drops by 1,416 nanotesla instead of rising.", tab(["same object", "directly above"], [["pointing one way", "+1,425 nT"], ["flipped", "-1,416 nT"]], [520, 460], [1])),
 ("So with one magnetometer, a rising reading doesn't always mean you're getting closer. It depends on how the object happens to be magnetised, and you can't know that in advance.", {"type": "big", "text": [("Rising reading", "white"), ("doesn't always mean closer", "coral")]}),
 ("This is the key reason one sensor isn't enough for direction finding.", None),
]),
dict(title="Why 4 magnetometers help", lines=[
 ("This is where your four magnetometers shine. Put them in a square on the detector head, two at the front and two at the back.", {"type": "bullets", "items": [("front left + front right", "teal"), ("back left + back right", "amber"), ("20 cm square", "white")]}),
 ("Subtract the back sensors from the front ones, and you get the gradient: how fast the field changes as you move forward. Subtract right from left, and you get the sideways gradient.", code("front = front sensors - back sensors", "left  = left sensors  - right sensors", "", "# Earth's field is almost the same at all 4,", "# so it cancels out in the difference", hl=[0, 1])),
 ("Earth's field is almost the same at all four sensors, so it mostly cancels out. What's left points towards the object, whichever way it's magnetised.", {"type": "big", "text": [("The gradient", "teal"), ("points to the object", "white")]}),
 ("Researchers at the University of Maryland built a system on the same idea, called TetraMag, with four three-axis fluxgate magnetometers on a tetrahedron, half a metre apart. It's in Myers and colleagues, Geophysics, 2025.", {"type": "big", "text": [("TetraMag: 4 magnetometers", "white"), ("Myers et al., Geophysics 2025", "teal")]}),
 ("One warning from that paper: tiny alignment errors matter. They found pointing errors under one degree can create fake signals as big as a landmine's.", {"type": "big", "text": [("Under 1 degree of error", "white"), ("can fake a signal", "coral")]}),
]),
dict(title="What the IMU adds", lines=[
 ("So where does an IMU come in? An IMU has an accelerometer and a gyroscope. It tells you how the detector is moving and which way it's facing.", {"type": "bullets", "items": [("gyroscope: heading and turns", "teal"), ("accelerometer: tilt", "amber"), ("together: how you moved", "white")]}),
 ("That matters because your magnetometers turn with you. When you turn, the readings change even if nothing underground changed. The IMU tells the model: that change was you turning.", {"type": "big", "text": [("Was it the metal,", "white"), ("or did I just turn?", "amber")]}),
 ("Position helps too. A team at the University of Manchester added a camera-based positioning system to a handheld landmine detector, with about 1.2 centimetre accuracy and under 100 milliwatts of power. Knowing where each reading was taken lets you build a map of the signal. That's Fletcher and colleagues, Instruments, 2025.", {"type": "big", "text": [("Where was each reading?", "white"), ("Fletcher et al., Instruments 2025", "teal")]}),
 ("So my answer to the viewer is: you didn't buy the wrong thing. Keep the four magnetometers, and add one IMU on the same head.", {"type": "big", "text": [("Keep the 4 magnetometers", "teal"), ("+ add 1 IMU", "amber")]}),
]),
dict(title="The AI plan", lines=[
 ("Now the AI part. I turned \"am I going the right way\" into two questions a model can answer.", {"type": "steps", "items": ["Closer or further?", "Turn left, ahead or right?"]}),
 ("Question one: over the last second, did I get closer to the object or further away? Question two: should I turn left, keep going straight, or turn right?", None),
 ("The steps are the same as in my sliding windows and DeepConvLSTM videos. Record walks, cut them into one-second windows, label each window, and train a model.", {"type": "steps", "items": ["Record walks", "1 s windows", "Label", "Train", "Test on new walks"]}),
 ("I simulated 400 walks for training and 150 completely new walks for testing, at 50 readings per second, walking at normal sweep speed.", tab(["setting", "value"], [["training walks", "400"], ["test walks (never seen)", "150"], ["sampling", "50 per second"], ["window", "1 second, 50% overlap"], ["sensor noise", "2 nT"]], [560, 500])),
]),
dict(title="Code: simulating a walk", lines=[
 ("Here's the code. The dipole field function is the physics: the standard formula for a small magnet's field, in nanotesla.", code("def dipole_field(pos, src, m):", "    r = pos - src", "    d = np.linalg.norm(r, axis=1, keepdims=True)", "    rh = r / d", "    B = MU0_4PI * (3 * (rh @ m)[:, None] * rh - m) / d**3", "    return B * 1e9", hl=[4])),
 ("Simulate walk places an object at a random depth between 10 and 40 centimetres, with a random orientation, and then walks a path towards it with a wandering heading, like a real person sweeping.", code("depth = rng.uniform(0.1, 0.4)", "m = random direction, 0.2 to 1.0 A m^2", "start 1 to 2.5 m away", "walk at 0.3 to 0.7 m/s", "heading wanders slowly", hl=[0, 1])),
 ("For each of the four sensors, it adds Earth's field and the object's field, rotates it into the detector's frame using the heading, and adds two nanotesla of noise. The IMU heading gets a slow drift, like a real gyroscope.", code("B = dipole_field(world, src, m) + EARTH", "rotate into the head frame (yaw)", "+ 2 nT noise per axis", "", "imu_yaw = yaw + slow gyro drift", hl=[0, 4])),
]),
dict(title="Code: windows and features", lines=[
 ("The windows function cuts each walk into one-second windows, and keeps only windows within one and a half metres of the object, where there's a real signal.", code("for a in range(0, len(dist) - WIN, WIN // 2):", "    if dist[a:b].min() > 1.5:", "        continue      # too far: no signal", hl=[1, 2])),
 ("For one magnetometer, the features are just how the total field changed. For four magnetometers, I add the front minus back and left minus right gradients, and how they changed during the window.", code("front = front sensors - back sensors", "left  = left sensors  - right sensors", "features = averages + changes of both", "", "+ IMU: how much you turned", hl=[0, 1, 4])),
 ("With the IMU, I add one more thing: how much you turned during that second. Then a random forest learns from all of it. I chose a random forest because it works well with a few thousand windows and trains in seconds.", {"type": "big", "text": [("Random forest", "teal"), ("fast and works with small data", "white")]}),
]),
dict(title="The results", lines=[
 ("Here are the results on the 150 walks the model never saw. First question: closer or further?", {"type": "big", "text": [("Closer or further?", "white"), ("150 unseen walks", "teal")]}),
 ("With one magnetometer: 51.9 percent. Just guessing the most common answer gets 51.4. So one sensor is basically a coin flip, exactly because of the sign trap.", {"type": "bars", "rows": [("1 magnetometer", 51.9, "coral"), ("4 magnetometers", 85.4, "teal"), ("4 + IMU", 84.9, "teal"), ("guessing", 51.4, "muted")], "max": 100, "fmt": "{:g}%", "title": "closer or further? (accuracy)"}),
 ("With four magnetometers, it jumps to 85.4 percent. Adding the IMU gives 84.9, about the same. For this question, the four sensors do the work.", None),
 ("Second question: turn left, go straight, or turn right? One magnetometer gets 43.4 percent, below the 44.3 you'd get by always guessing the most common answer.", {"type": "bars", "rows": [("1 magnetometer", 43.4, "coral"), ("4 magnetometers", 70.6, "teal"), ("4 + IMU", 75.6, "amber"), ("guessing", 44.3, "muted")], "max": 100, "fmt": "{:g}%", "title": "turn left, ahead or right? (accuracy)"}),
 ("Four magnetometers get 70.6 percent, and with the IMU, 75.6. So the IMU helps most where direction matters, because it knows how you were turning.", None),
 ("These are simulated results, so real ones will be different. But the pattern is the useful part: the gradient from several sensors is what makes direction finding possible.", {"type": "big", "text": [("The gradient", "teal"), ("makes direction possible", "white")]}),
]),
dict(title="What research does next", lines=[
 ("Researchers are already using deep learning on magnetometer data. Wu and colleagues trained a network with convolutions, LSTMs and a transformer on the three-axis signal of a single magnetometer.", {"type": "big", "text": [("Deep learning on 1 magnetometer", "white"), ("Wu et al., Applied Sciences 2021", "teal")]}),
 ("It detected moving iron targets in simulation with F-scores mostly above 0.9 when the signal was clearer than the noise. Near a Beijing subway station, it picked up the passing trains with only two false alarms in two hours.", tab(["test", "result"], [["simulation, SNR above 2.5 dB", "F-score mostly above 0.9"], ["subway station, 2 hours", "38 trains, 2 false alarms"]], [580, 520])),
 ("Another team built a grid of 25 fluxgate magnetometers over 12 by 12 metres. An autoencoder kept precision and recall above 87 percent, while the classic method they compared against stayed below 60 percent recall for most settings. That's Gastaldo and colleagues, Sensors, 2026.", tab(["method", "result"], [["AI autoencoder", "precision and recall above 87%"], ["classic method (LAMA)", "recall below 60% for most settings"]], [480, 680], [0])),
 ("They also trained a classifier to recognise which path a metal object took across the grid, which is very close to our \"which way\" question.", None),
]),
dict(title="Moving to real sensors", lines=[
 ("If you want to try this with real hardware, here's what I'd do.", {"type": "big", "text": [("With real sensors", "white"), ("5 steps", "teal")]}),
 ("First, calibrate every magnetometer, and make sure their axes line up. Remember, even a small misalignment creates fake gradients.", {"type": "steps", "items": ["Calibrate", "Align axes"]}),
 ("Second, log the IMU's tilt as well as heading. Third, bury a test object yourself at a spot you know, so every sweep has a correct label.", {"type": "steps", "items": ["Calibrate", "Align axes", "Log tilt", "Bury a test object"]}),
 ("Fourth, record lots of sweeps from different directions and heights. A few thousand one-second windows is a good start, and that's less than an hour of walking.", {"type": "steps", "items": ["Calibrate", "Align axes", "Log tilt", "Bury a test object", "Record many sweeps"]}),
 ("And fifth, start with simple features and a random forest like in my code. Move to a CNN or LSTM on the raw windows once you have more data.", {"type": "big", "text": [("Start simple,", "teal"), ("then go deep", "white")]}),
]),
dict(title="Try this yourself", lines=[
 ("Here are three things to try with the code.", {"type": "big", "text": [("Try this", "white"), ("with metal_ai.py", "teal")]}),
 ("First, raise the noise from 2 to 10 nanotesla and see how much accuracy drops. Second, change the spacing between the sensors from 20 centimetres to 10 or 40.", {"type": "bullets", "items": [("NOISE: 2 to 10 nT", "teal"), ("SPACING: 10 or 40 cm", "amber")], "step": 0.5}),
 ("Third, make the object deeper and find the depth where the AI stops working. That tells you how deep your detector can really guide you.", {"type": "bullets", "items": [("NOISE: 2 to 10 nT", "teal"), ("SPACING: 10 or 40 cm", "amber"), ("deeper objects", "coral")], "step": 0}),
]),
dict(title="Recap", lines=[
 ("So, to recap. One magnetometer can't tell you which way to go, because the field can go up or down. Four magnetometers give you the gradient, which points to the object. And an IMU tells the model how you moved, which helps most with which way to turn.", {"type": "steps", "items": ["1 sensor: coin flip", "4 sensors: gradient", "+ IMU: how you moved"]}),
 ("The free code and all four papers are in the description. And to the viewer who asked: thank you for the question, and good luck with the build. I'd love to hear how it goes.", None),
 ("If you're working on a sensor project and have a question, leave it in the comments. It might become the next video. Subscribe for more AI and sensors explained simply.", {"type": "end", "text": "AI & sensors explained simply + free code"}),
]),
]
CONTENT = dict(title="AI Metal Detector", say=SAY, scenes=SCENES)
