# Requires: Python 3.14+
# PEP 750: t-strings. A t"..." literal creates a string.templatelib.Template
# instead of a str, so code can process the static text and the interpolated
# values separately (escaping, SQL parameters, structured logging).
import html
from string.templatelib import Interpolation, Template

user_input = "<script>alert('hi')</script>"
template = t"<p>Hello {user_input}!</p>"

print(type(template).__name__)
print(template.strings, template.values)

interp = template.interpolations[0]
print(interp.value, "|", interp.expression, "|", interp.conversion, "|", repr(interp.format_spec))


def render_html(tmpl: Template) -> str:
    """Escape every interpolated value, keep the static markup as written."""
    parts = []
    for item in tmpl:
        if isinstance(item, Interpolation):
            parts.append(html.escape(str(item.value)))
        else:
            parts.append(item)
    return "".join(parts)


def to_sql(tmpl: Template) -> tuple[str, list]:
    """Turn a template into a parameterised query: values never touch the SQL text."""
    query, params = [], []
    for item in tmpl:
        if isinstance(item, Interpolation):
            query.append("?")
            params.append(item.value)
        else:
            query.append(item)
    return "".join(query), params


print(render_html(template))
name = "Robert'); DROP TABLE students;--"
print(to_sql(t"SELECT * FROM students WHERE name = {name} AND year = {2026}"))

# Unlike an f-string, the result is not a str until you decide how to render it
try:
    "prefix " + template  # type: ignore[operator]
except TypeError as exc:
    print("TypeError:", exc)
