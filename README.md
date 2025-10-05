Example Usage:
``` bash
python generator.py "(a and b) implies c"
```

Output:
``` bash
Truth Table for: (a and b) implies c
=====================================
    a |     b |     c | result
------------------------------
    T |     T |     T | True
    T |     T |     F | False
    T |     F |     T | True
    T |     F |     F | True
    F |     T |     T | True
    F |     T |     F | True
    F |     F |     T | True
    F |     F |     F | True
```
