# Example: the debug playbook on a real bug

A recorded run of Greybeard's bug routine (law 3 and the Bug line in `SKILL.md`) on a small bug. The test output below is real, copied from running `python -m unittest -v` in `debug-demo/`. The fixed code is what is in this folder.

**Task:** `slugify("Hello,   World!!")` should return `hello-world`.

## 1. Route
Bug fix, so the Debug playbook applies. The feature routine would be overkill.

## 2. Reproduce (red)
Wrote the failing test first, through the public function:

```
test_runs_collapse_to_one_hyphen (test_slugify.SlugifyTest.test_runs_collapse_to_one_hyphen) ... FAIL
test_simple (test_slugify.SlugifyTest.test_simple) ... ok

======================================================================
FAIL: test_runs_collapse_to_one_hyphen (test_slugify.SlugifyTest.test_runs_collapse_to_one_hyphen)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "test_slugify.py", line 11, in test_runs_collapse_to_one_hyphen
    self.assertEqual(slugify("Hello,   World!!"), "hello-world")
AssertionError: 'hello----world' != 'hello-world'
- hello----world
?      ---
+ hello-world


----------------------------------------------------------------------
Ran 2 tests in 0.001s

FAILED (failures=1)
```

It fails for the right reason: four hyphens where one was expected.

## 3. Root cause
The pattern `[^a-z0-9]` matches one character at a time, so every punctuation or space character becomes its own hyphen. It needs `+` to match a whole run. Trimming the ends was already handled by `.strip("-")`, so nothing else needed to change.

## 4. Fix (green)
One character, in `debug-demo/slugify.py`:

```diff
-    return re.sub(r"[^a-z0-9]", "-", text.lower()).strip("-")
+    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
```

```
test_runs_collapse_to_one_hyphen (test_slugify.SlugifyTest.test_runs_collapse_to_one_hyphen) ... ok
test_simple (test_slugify.SlugifyTest.test_simple) ... ok

----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

## 5. Blast radius
`grep -rn "re.sub"` finds this one call and nothing else in the folder, so the same pattern is not repeated elsewhere. The existing `test_simple` still passes.

## What this shows and what it does not
It shows the playbook's order: reproduce, find the cause, smallest fix, regression test, check for the same pattern. It is a single small example, not a benchmark of the skill.
