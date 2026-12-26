# Traffic model with self-driving cars

How much do self-driving cars help when jams are caused by random braking?

15 cars drive on a circular road with 60 cells. Every step, each car speeds up, slows down to avoid the car ahead, and human drivers sometimes brake for no reason (30% chance). "Robot" cars never brake at random. The base rules follow the well-known Nagel-Schreckenberg traffic model.

## Run it

```
pip install mesa matplotlib
python model.py
python graph.py
python grid.py
```

`model.py` prints the average speeds. `graph.py` draws the graph from the results below, which are typed into the file. `grid.py` tries different numbers of cars and robots and draws the second graph.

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

## Does it matter how full the road is?

AshNicolus from the Mesa community suggested trying different numbers of cars too. Same 60 cells, same seeds:

| Cars | No robots | All robots | Gain |
|---|---|---|---|
| 5 | 4.61 | 4.97 | +0.36 |
| 10 | 2.74 | 4.97 | +2.23 |
| 15 | 1.69 | 2.99 | +1.30 |
| 20 | 1.15 | 2.00 | +0.85 |
| 25 | 0.82 | 1.40 | +0.58 |
| 30 | 0.60 | 1.00 | +0.40 |

![Average speed by number of robots, one line per number of cars](grid.png)

Robots add the most speed with 10 cars. With fewer cars there is little to fix, and with more cars there is less free space to drive into. In percent, the gain is similar from 10 to 30 cars (about 67% to 81%).

## Limits

Only one road length and one braking chance were tested.

## Mesa features used

`Agent`, `Model`, `AgentSet.do`, and the model's random generator.

## AI use

Built with help from an AI assistant.

## What I learned

I didn't expect the last three robots to help about three times more than the first three. The hard part was actually reading what the code did and understanding the basic use of the terminal.

I expected robots to help the most on a packed road, because that's where the traffic is. What surprised me was that with 30 cars, even all robots only reach a speed of 1. After going through everything, it makes me want to work on [flying cars](../flying_cars) more, because they could use the space above the road.

Next, I would like to try drivers on their phones who brake more.
