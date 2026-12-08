# Requires: Python 3.11+
# PEP 680: tomllib reads TOML (read-only; use a third-party package to write it).
import tomllib

CONFIG = """
[project]
name = "python-training"
version = "2.0.0"
requires-python = ">=3.11"

[database]
host = "localhost"
ports = [5432, 5433]
enabled = true

[[users]]
name = "tony"
roles = ["admin"]

[[users]]
name = "peter"
roles = []
"""

config = tomllib.loads(CONFIG)  # tomllib.load() takes a file opened in binary mode
print(config["project"]["name"], config["project"]["version"])
print(config["database"])
print([u["name"] for u in config["users"] if "admin" in u["roles"]])
