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

## What I noticed

When the magnets are on, the cars don't crash. They move at a uniform speed without any accidents. When the magnets are off, I see accidents at intervals between the cars.

## What's next

I want to generate 3D models with real physics, and I want the car to actually be able to function on highways in the future. For now it's just a prototype in a simulation.

## Limits

- The road is a loop with one lane, and nobody brakes suddenly.
- The magnet strengths were chosen to make the model work. They are not based on real magnets.
- A crash only slows a car to the speed of the car ahead.

## Run it

```
pip install mesa matplotlib
python model.py
python watch.py
```

`python watch.py save` saves the animation as a GIF.

## AI use

The idea and the observations are mine. I used an AI assistant to build the code, run the 30-run comparison and write the technical parts of this page.
