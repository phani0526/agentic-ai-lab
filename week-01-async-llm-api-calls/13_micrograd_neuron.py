"""
Program 13: micrograd: one neuron, forward and backward
Week 1: AsyncIO and API calls  |  Priority: Should
SOURCE: COURSE · ext-AAI-2 slide 26 'Live — micrograd'

PROBLEM
Build a scalar autograd Value and train one neuron.

Tasks:
  1. Value class with +, *, tanh and backward() (topological order).
  2. Forward a neuron y = tanh(w·x + b); call backward; print every gradient.
  3. Train it with a few gradient steps on 4 points; print the loss going down.

CHECK AGAINST
- Gradients match a finite-difference check to 1e-4
- Loss decreases every few steps
"""

# Write your code here.
