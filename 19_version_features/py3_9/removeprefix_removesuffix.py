# Requires: Python 3.9+
# PEP 616: str.removeprefix() and str.removesuffix().
# rstrip() removes a *set of characters*, not a suffix, which is a common bug.

file_str1 = "my_test_file.py"
print("rstrip:", file_str1.rstrip(".py"))  # 'my_test_file' (looks right by luck)

file_str2 = "make_happy.py"
print("rstrip:", file_str2.rstrip(".py"))  # 'make_ha': strips trailing '.', 'p', 'y' characters

print("removesuffix:", file_str2.removesuffix(".py"))  # 'make_happy'
print("removeprefix:", "test_login".removeprefix("test_"))
print("no match is a no-op:", "readme.md".removesuffix(".py"))
