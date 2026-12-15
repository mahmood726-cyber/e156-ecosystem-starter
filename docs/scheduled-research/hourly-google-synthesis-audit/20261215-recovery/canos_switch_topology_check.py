"""Arithmetic invariant for the textual benchmark description, not a grid simulation."""
def switch_count(tree_sizes, isolated):
    assert all(isinstance(n, int) and n >= 2 for n in tree_sizes)
    assert isinstance(isolated, int) and isolated >= 0
    return sum(n-1 for n in tree_sizes)+isolated

assert switch_count([], 3) == 3
assert switch_count([7], 4) == 10
assert switch_count([7], 4) != 11
assert switch_count([3,3], 11) == 15
assert switch_count([8], 4) == 11
assert switch_count([7], 5) == 11
assert 2**11 == 2048 and 2**10 == 1024
print('PASS: three network descriptions checked; only 617-bus description does not reconcile.')
print('Conditional enumeration size: 1024 vs 2048; actual switch list unknown.')