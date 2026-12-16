# Score utility
Python 3.10+; standard library only. Run from project root.
Run: python app.py
Existing checks: python checks.py
Regression: python regression_check.py (complete expected-value skeleton first)
Problem: in app.py 
Input: [[10, 20], [5, 5]]
Expected: [30, 10]
ENTRY [10, 20] total 0
ENTRY [5, 5] total 30
Actual: [30, 40]

in checks.py
PASS [[7, 3]] => [10] ; input unchanged
PASS [] => [] ; input unchanged
PASS [[], [4]] => [0, 4] ; input unchanged
PASS reversed-order structure and input preservation (totals need regression coverage)
Existing checks passed

but in regression checks.py
Traceback (most recent call last):
  File "/workspaces/Python/regression_check.py", line 15, in <module>
    check_paired_students()
    ~~~~~~~~~~~~~~~~~~~~~^^
  File "/workspaces/Python/regression_check.py", line 8, in check_paired_students
    assert actual == expected, f"actual={actual}, expected={expected}"
           ^^^^^^^^^^^^^^^^^^
AssertionError: actual=[30, 40], expected=[30, 10]

Limit:  non-integer input not tested
