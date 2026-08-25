# Batch Reactor Kinetics Dashboard 🧪

This is just a small practice project I built while learning Python and the Reflex web framework. It's nothing special, I just wanted to store it somewhere safe on GitHub.

Since I study chemical engineering, I decided to make a tool related to my classes. This app is a simple interactive dashboard that models a basic batch reactor where Reactant A turns into Product B[cite: 2]. 

I really wanted to avoid "vibe coding" (just copy-pasting things without understanding them), so I wrote this step by step to actually learn how the math and the framework work together[cite: 1, 2].

## What it does:
* Solves ordinary differential equations (ODEs) for a chemical reaction using `scipy` and `numpy`[cite: 2].
* Has a web interface built entirely in Python using Reflex[cite: 2].
* Includes a slider to change the reaction rate constant ($k$) and updates the concentration graph instantly[cite: 2].

## How to run it locally:
If you actually want to run this for some reason, you just need Python installed:
1. Clone the repo.
2. Install the requirements (`pip install reflex numpy scipy`).
3. Run `reflex run` in your terminal.
