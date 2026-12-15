import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    x = np.asarray(x, dtype=float)
    print(x)
    print(type(x))
    return 1 / (1 + np.exp(-x))

# What happens if we do not call np.asarray()?
# Answer:
# Good question. It depends on what $x$ is when it arrives.

# - **Scalar input** like `0` or `2.5`: it still works. `-x` is ordinary Python negation, and `np.exp` accepts plain numbers.
# - **List or nested list** like `[0, 2, -2]`: it breaks at `-x`. Python lists don't support unary minus, so you get `TypeError: bad operand type for unary -: 'list'`. The code never reaches `np.exp`.

# `np.asarray` turns the list into a NumPy array. That's what makes `-x`, `1 + ...` and `1 / ...` work **elementwise**, which is the vectorized behavior the requirements ask for. It also keeps the nested shape, so `[[-1, 0], [1, 2]]` becomes a $2 \times 2$ array and the output has the same shape.

# The `dtype=float` part matters less here, because `np.exp` returns floats even for integer arrays. It's still a good habit, since it makes sure everything downstream is floating point.

# You can check this yourself: comment out the `asarray` line and run. The scalar test should pass and the list tests should fail with that `TypeError`.