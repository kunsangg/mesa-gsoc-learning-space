# Flying cars with magnetic bumpers

Can magnets stop flying cars from crashing into each other?

![Ten flying cars with magnets on and off](flying_cars.gif)

The same 10 cars on two roads. Cars turn red when they crash.

## The idea

Each car floats about 1 m above a magnetic road. It also has a magnet at the front and back that pushes other cars away. Some cars have stronger engines, so without magnets the fast ones run into the slow ones.

## The physics

- **Floating:** gravity pulls the car down, and the road's magnet pushes it up.
- **Driving:** the engine pushes forward, and air resistance grows with speed.
- **Bumpers:** cars push each other apart, much harder when they are close (force ∝ 1 / gap⁴).

## Results

30 runs of 2 minutes each, with and without magnets between the cars:

| | Cars that crashed (of 10) | Average speed |
|---|---|---|
| Magnets on | 0 | 72 km/h |
| Magnets off | 8.0 (6 to 9) | 61 km/h |

## Flying over each other

![Ten flying cars passing over each other in 3D](highway.gif)

A fast car goes up when it gets close to a slower one, flies over it and comes back down. Cars turn pink as they rise. Heights are drawn about 3.5 times bigger than real.

Going up is expensive. The road's magnet gets weaker with height⁴, so floating twice as high needs a magnet 16 times stronger, and 3 m needs 81 times. At 2 m a car still hits the roof of the car below, so they pass at 3 m.

30 runs of 2 minutes each, speeds averaged after the first 40 seconds:

| | Crashed | Car with the weakest engine | Car with the strongest engine | Average of all cars |
|---|---|---|---|---|
| Stuck in line | 0 | 71 km/h | 72 km/h | 72 km/h |
| Allowed to pass | 0 | 63 km/h | 80 km/h | 72 km/h |

Passing lets fast cars go faster, but the average stays the same. In a line, the magnets make fast cars push slow ones forward, and slow cars hold fast ones back.

## Crossing a landslide

![Cars launched over a landslide by magnets](launch.gif)

A landslide 20 m tall and 60 m long blocks the road, and 20 cars have to get past it. Cars turn pink while they fly without any magnet.

**First try: hold the cars up.** Each car sees the landslide 150 m ahead, keeps a safe distance, follows the car in front and flies 10 m above the top. It works, but floating at 30 m needs a magnet 810,000 times stronger than normal.

**Second try: launch them.** Magnets in the road speed up one car at a time to 112 km/h, a ramp turns that speed upwards, and the car lands on a second ramp. The push is only about half the car's weight, because the magnets work close to the car.

30 runs each:

| | Hold at 30 m | Launch |
|---|---|---|
| Crashed (of 20) | 0 | 0 |
| Highest point | 30 m | 28 m |
| Time for all 20 cars | about 67 s | about 123 s |
| Magnets | 810,000 times stronger | push of half the car's weight |

Without waiting their turn, up to 11 of the 20 cars crashed. At 94 km/h the launch is too slow and the car hits the rocks.

## What I noticed

When the magnets are on, the cars don't crash. They move at a uniform speed without any accidents. When the magnets are off, I see accidents at intervals between the cars.

In the 3D view, I see a perfect overtake by the cars. When I let them climb only 2 m, they crashed.

## What's next

The cars are simple boxes for now. I want to generate 3D models with real physics, and I want the car to actually be able to function on highways in the future. For now it's just a prototype in a simulation.

## Limits

- The road is a loop with one lane, plus the space above it for passing. Nobody brakes suddenly.
- Air resistance and engine power are the same at every height, and the extra power for climbing is not counted.
- The magnet strengths were chosen to make the model work. They are not based on real magnets.
- A crash only slows a car to the speed of the car ahead.
- The launch needs two ramps about 15 m tall, and passengers feel about 2.6 times their weight at the bottom of the ramp. The cars never tip over in the air.

## Run it

```
pip install mesa matplotlib
python model.py
python watch.py
python height.py
python passing.py
python highway.py
python watch3d.py
python landslide.py
python watch_landslide.py
python launch.py
python watch_launch.py
```

`height.py` tests how much power it takes to go higher, `passing.py` shows one car flying over another, `highway.py` compares 10 cars with and without passing, and `watch3d.py` shows them in 3D. `landslide.py` holds the cars above a landslide, `launch.py` launches them over it, and the two `watch_` files show each one.

Add `save` after any of the `watch` files to save the animation as a GIF.

## Who did what

**Me:**

- Came up with flying cars that use magnets, and chose where the project goes: 3D, overtaking and the landslide.
- Set the landslide rules: detect it early, keep a safe distance, follow the car ahead and fly 10 m above the top.
- Chose to solve the height problem with a magnetic boost.
- Ran the experiments, and found that cars crash if they climb only 2 m.
- Wrote the observations.

**AI assistant:** I used it as a tool to turn my ideas into code, suggest ways to make them work, run the repeated tests and write the technical parts of this page.
