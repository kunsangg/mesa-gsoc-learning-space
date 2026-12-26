# Traffic model with self-driving cars

How much do self-driving cars help when jams are caused by random braking?

15 cars drive on a circular road with 60 cells. Every step, each car speeds up, slows down to avoid the car ahead, and human drivers sometimes brake for no reason (30% chance). "Robot" cars never brake at random. The base rules follow the well-known Nagel-Schreckenberg traffic model.

## Run it

```
pip install mesa matplotlib
python model.py
python graph.py
```

`model.py` prints the average speeds. `graph.py` draws the graph from the results below, which are typed into the file.

## Results

Average of 20 runs of 300 steps each, with seeds 0 to 19, so you should get the same numbers:

| Robot cars (of 15) | Average speed |
|---|---|
| 0 | 1.69 |
| 3 | 1.84 |
| 6 | 2.02 |
| 9 | 2.26 |
| 12 | 2.58 |
| 15 | 2.99 |

![Average speed by number of self-driving cars](graph.png)

The last 3 robot cars raised the average speed about three times as much as the first 3 (+0.41 compared with +0.15).

## Limits

One road length, one number of cars and one braking chance were tested, so this may not hold for other traffic levels.

## Mesa features used

`Agent`, `Model`, `AgentSet.do`, and the model's random generator.

## AI use

Built with help from an AI assistant.

## What I learned

I didn't expect the last three robots to help about three times more than the first three. The hard part was actually reading what the code did and understanding the basic use of the terminal.

Next, I would like to try drivers on their phones who brake more.
