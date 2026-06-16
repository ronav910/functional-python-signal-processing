# Functional Python & Signal Processing

Python implementations of higher-order function patterns and 1D convolution, built from scratch without using any functional libraries.

## What's here

**Higher-order functions** (`higher_order_functions.py`)

- `conditional_map(predicate, if_func, else_func, L)` — maps one of two functions over a list based on a predicate
- `compose_map(func_1, func_2, L)` — applies composed function pair over a list
- `compose(func_1, func_2)` — returns a new function `f ∘ g`
- `repeater(fun, num_repeats)` — returns a function that applies each function in a list a configurable number of times sequentially

**1D Convolution / Stencil**

- `stencil(data, f, width)` — sliding-window function application over a list (generalizes convolution)
- `create_box(box)` — generates a box filter as a closure; applying it via `stencil` performs discrete 1D convolution

## Usage

```python
from higher_order_functions import compose, repeater, stencil, create_box

# Function composition
double = lambda x: x * 2
inc    = lambda x: x + 1
f = compose(double, inc)  # double(inc(x))
print(f(3))  # 8

# Repeater
add1   = lambda x: x + 1
times2 = lambda x: x * 2
g = repeater([add1, times2], [3, 2])
print(g(1))  # ((1+1+1+1) * 2 * 2) = 16

# Stencil + box filter (moving average)
box_filter, width = create_box([1/3, 1/3, 1/3])
smoothed = stencil([1, 2, 9, 4, 5], box_filter, width)
print(smoothed)  # [4.0, 5.0, 6.0]
```

## Concepts demonstrated

- Closures and first-class functions
- Higher-order functions (functions as arguments and return values)
- Sliding-window / stencil computation
- Discrete 1D convolution implemented functionally

## Requirements

Python 3.10+, no external dependencies.
