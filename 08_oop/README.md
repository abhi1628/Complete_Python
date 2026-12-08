# 08 Object-Oriented Programming

Classes from the basics through dataclasses, special methods, properties, ABCs and protocols.

## Key points

- A class is a template; calling it creates an instance. `__init__` initialises the instance, `self` is the instance itself.
- Attribute lookup checks the instance, then the class, then the base classes in MRO order. Assigning through an instance creates an instance attribute and never changes the class attribute.
- Instance methods receive `self`, `@classmethod`s receive the class (use them as alternative constructors), `@staticmethod`s receive neither.
- Python has no real private members. `_name` means "internal"; `__name` is name-mangled to `_Class__name` to avoid clashes in subclasses.
- Use `@property` to add validation or computed values while keeping attribute syntax.
- Special methods (`__repr__`, `__eq__`, `__len__`, `__add__`, `__iter__`, `__call__`, ...) let objects work with built-in syntax. If you define `__eq__`, define `__hash__` too or instances become unhashable.
- `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you; `frozen=True`, `order=True`, `slots=True` and `kw_only=True` add more.
- `abc.ABC` with `@abstractmethod` refuses to instantiate incomplete subclasses. `typing.Protocol` describes an interface structurally, which is duck typing that a type checker can verify.
- `super()` follows the MRO (C3 linearisation), which makes cooperative multiple inheritance work.

## Programs

| File | Covers |
| --- | --- |
| [nb01_class_basics.ipynb](nb01_class_basics.ipynb) | Original notebook: objects, classes, instances, `__dict__` |
| [nb02_class_attributes.ipynb](nb02_class_attributes.ipynb) | Original notebook: `getattr`, `setattr`, `delattr`, class namespace |
| [nb03_callable_class_attributes.ipynb](nb03_callable_class_attributes.ipynb) | Original notebook: functions in classes, bound methods, `self`, `__init__` |
| [nb04_access_modifiers.ipynb](nb04_access_modifiers.ipynb) | Original notebook: public, protected and private naming |
| [nb05_destructor_inheritance_abstraction.ipynb](nb05_destructor_inheritance_abstraction.ipynb) | Original notebook: `__del__`, inheritance, `super()`, ABCs, `__repr__`/`__str__`, class and static methods |
| [nb06_overloading_overriding_mro.ipynb](nb06_overloading_overriding_mro.ipynb) | Original notebook: why Python has no overloading, overriding, multiple inheritance, MRO |
| [nb07_duck_typing_monkey_patching.ipynb](nb07_duck_typing_monkey_patching.ipynb) | Original notebook: duck typing, monkey patching |
| [01_classes_and_instances.py](01_classes_and_instances.py) | Instance vs class attributes, methods as functions, attribute helpers |
| [02_inheritance_and_mro.py](02_inheritance_and_mro.py) | `super()`, overriding, diamond inheritance and the MRO |
| [03_properties_and_encapsulation.py](03_properties_and_encapsulation.py) | Getters and setters with `@property`, read-only attributes, name mangling |
| [04_dunder_methods.py](04_dunder_methods.py) | A `Vector` with operators and a container class with `len`, indexing and `in` |
| [05_dataclasses.py](05_dataclasses.py) | `field(default_factory=...)`, frozen and ordered classes, `__post_init__`, `replace` |
| [06_abcs_and_protocols.py](06_abcs_and_protocols.py) | Abstract base classes and `Protocol` (the duck-typing example, typed) |
| [07_class_and_static_methods.py](07_class_and_static_methods.py) | Alternative constructors, utility methods, subclass-aware factories |
| [08_slots_and_descriptors.py](08_slots_and_descriptors.py) | `__slots__` and a reusable validating descriptor |
| [09_enums.py](09_enums.py) | `Enum`, `IntEnum`, `StrEnum`, `Flag` |
