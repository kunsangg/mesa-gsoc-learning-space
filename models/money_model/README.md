# Money model

A version of the classic Boltzmann wealth model, built as a first step with Mesa.

100 people start with $1 each. Every step, each person who has money gives $1 to a random person.

## Run it

```
pip install mesa
python model.py
```

It prints everyone's money after 100 steps, from poorest to richest.

## Result

In one run, 43 of the 100 people ended with $0 and the richest had $5.

## Mesa features used

`Agent`, `Model`, `AgentSet.shuffle_do`, and the model's random generator.

## AI use

Built with step-by-step help from Claude (AI), which wrote most of the code.

## What I learned

_To be written._
