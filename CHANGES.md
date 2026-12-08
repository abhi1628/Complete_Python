# Changes

## 2.0: restructure (December 2026)

The flat collection of notebooks was reorganised into numbered topic folders. All original code is kept; the notebooks were moved and renamed, their Colab links updated, empty trailing cells removed, and the bugs below fixed. New scripts, READMEs, tests and projects were added around them.

### Where the original files went

| Original | Now |
| --- | --- |
| `Day1_PT.ipynb` | `01_basics/day1_variables_input_loops.ipynb` |
| `Day_2_PT.ipynb` | `03_collections/day2_lists_and_patterns.ipynb` |
| `Day_3_PT.ipynb` | `02_strings/day3_strings_and_practice.ipynb` |
| `Day_4_PT.ipynb` | `03_collections/day4_list_and_string_methods.ipynb` |
| `Day_5_PT.ipynb` | `03_collections/day5_dictionaries.ipynb` |
| `Day_6_PT.ipynb` | `03_collections/day6_sets.ipynb` |
| `Day_7_PT.ipynb` | `05_functions/day7_functions_scope_closures.ipynb` |
| `Day_8_PT/Anonymous Functions.ipynb` | `05_functions/lambda_map_filter_reduce.ipynb` |
| `Day_8_PT/Strings in Python.ipynb` | `02_strings/string_methods_and_formatting.ipynb` |
| `Day_8_PT/Generators.ipynb` | `07_iterators_and_generators/generators.ipynb` |
| `Day_8_PT/Exception Handling.ipynb` | `09_exceptions/exception_handling.ipynb` |
| `Iterators_and_Iterables.ipynb` | `07_iterators_and_generators/iterators_and_iterables.ipynb` |
| `01_Class_Basics.ipynb` | `08_oop/nb01_class_basics.ipynb` |
| `02_Class_Attributes.ipynb` | `08_oop/nb02_class_attributes.ipynb` |
| `03_Callable_Class_Attribute.ipynb` | `08_oop/nb03_callable_class_attributes.ipynb` |
| `Access_Modifiers.ipynb` | `08_oop/nb04_access_modifiers.ipynb` |
| `Destructor,_Inheritance,_Abstraction_and_Methods.ipynb` | `08_oop/nb05_destructor_inheritance_abstraction.ipynb` |
| `Method_overloading,_Overriding,_Multiple_Inheritance_and_MRO.ipynb` | `08_oop/nb06_overloading_overriding_mro.ipynb` |
| `2_Imp_Concepts.ipynb` | `08_oop/nb07_duck_typing_monkey_patching.ipynb` |
| `LBYL_vs_EAFP.ipynb` | `09_exceptions/lbyl_vs_eafp.ipynb` |
| `Regular_Expression.ipynb` | `14_regex/regular_expressions.ipynb` |
| `Numpy.ipynb` | `17_numpy/numpy_basics.ipynb` |
| `Interview_Questions.ipynb` | `18_practice_problems/interview_questions.ipynb` |
| `Dynamic_XTEA_(Sunil_Sir).ipynb` | `projects/xtea_cipher/dynamic_xtea.ipynb` |
| `Features in Version 3.8 and 3.9/3.8 features/even_odd.py` | `19_version_features/py3_8/walrus_even_odd.py` |
| `.../3.8 features/raised_to_val.py` | `19_version_features/py3_8/positional_only.py` |
| `.../3.8 features/remove_zeros.py` | `19_version_features/py3_8/walrus_comprehension.py` |
| `.../3.9 features/merged.py` | `19_version_features/py3_9/dict_merge.py` |
| `.../3.9 features/rstr.py` | `19_version_features/py3_9/removeprefix_removesuffix.py` |
| `.../Features in 3.10/structural_pattern_match.py` | `19_version_features/py3_10/structural_pattern_matching.py` |
| `.../Features in 3.10/better_error_tracking.py` | `19_version_features/py3_10/better_error_tracking.py` |

Cells that raise an error on purpose to show what goes wrong (for example `getattr` on a missing attribute, `set.add` with two arguments, `del` then `print`) were left as they are.

### Bugs fixed

**Basics and collections**

- Day 1, prime check: 0, 1 and negative numbers were reported as prime. It now also stops at the square root.
- Day 1, `while (a and b) > 0`: `a and b` evaluates to `b`, so only `b` was tested. Now `a > 0 and b > 0`.
- Day 2, HCF: `hcf` was undefined when no loop iteration ran (input 0).
- Day 2, star triangle: `range(4 - x)` ignored the number entered; now `range(a - x)`.
- Day 2, copying: `b = a` was labelled "shallow copy" and `a.copy()` / `a[:]` "deep copy". `b = a` is not a copy at all, and the other two are shallow copies.
- Day 3, Fibonacci: the first two terms were never printed. It now prints the requested number of terms.
- Day 3, sum of digits to a single digit: printed two answers for multiples of 9 and printed 9 for input 0. Rewritten as a loop that adds digits until one is left.
- Day 4, average of marks: divided by the number of subjects even when fewer marks were entered.
- Day 4, duplicates with `count`: looped over `range(len(a))`, so it counted index values instead of list values, and could add duplicates twice.
- Day 6: `union_update` does not exist (the method is `update`), and `set.pop()` removes an arbitrary element, not a random one. Comments corrected.

**Functions**

- Day 7, `global` example: called `sq(m)` before `m` existed, which raises `NameError` in a fresh session.
- Day 7, decorator: the wrapper called `func(a, b)` without returning the result, so the decorated function always returned `None`.
- Day 7, argument passing: the notes described Python as pass-by-value for immutables and pass-by-reference for mutables. Both cases are pass-by-object-reference; the notes now say so.

**OOP**

- `Pizza` example: a `@classmethod` named `__panpizza__` assigned the built-in `type` to an instance attribute and was never used. Replaced with working alternative-constructor class methods.
- Typo `'Sacin'` corrected to `'Sachin'`.

**Exceptions**

- `continue` inside `finally`: the saved output showed a `SyntaxError`, which was true only before Python 3.8. A comment now explains the history and the 3.14 `SyntaxWarning`.

**Regular expressions**

- Password checks used `re.match` with a pattern that matched only the first one to seven characters, so a password such as `a!!!!!!` was accepted. They now use `re.fullmatch`.
- The 8-character password check attached `elif` to the upper-case test, so a password could be accepted while other rules failed. It now collects every failed rule.
- The `\w+` password loop crashed with `AttributeError` on empty input.
- Aadhaar and PAN validation computed a match but printed "correct format" based on the length alone. They now use the match result; the three near-identical PAN cells were merged into one.

**Interview questions**

- Average: used integer division and crashed when the average was not in the list.
- Gapful numbers: did not require the 3 digits the definition needs.
- Perfect numbers: 0 was reported as perfect.
- Count digits: returned 0 digits for the number 0.
- Armstrong numbers: always used cubes, which is only right for 3-digit numbers (9474 was missed).

**Dynamic XTEA**

- The first XTEA implementation did not wrap the round sum at 32 bits, so it drifted from the standard algorithm.
- The adaptive-rounds function ignored its `key` argument and encrypted only the first 8 bytes of longer input.
- The bit-slicing example took a `key` argument it never used, and was called with the RSA key object from an earlier cell. The parameter was removed.
- ASX-EM decryption failed for most message lengths because zero padding was placed after the integrity hash (the saved output shows "Hash verification failed"). It now uses PKCS#7 padding. A tested version is in `projects/xtea_cipher/xtea_cipher.py`.

**Version-feature scripts**

- `even_odd.py` read from `input()`, so it could not run unattended; it now takes an optional argument.
- `remove_zeros.py` called `int()` on values that were already ints; the data is now a list of strings, which is what the walrus example is meant to show.
- `structural_pattern_match.py` assigned `avengers` twice in a row; the dead assignment was removed.
