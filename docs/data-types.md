# Data Types

## Basic Data Types

### Numbers

Python has several numeric types, similar to Ruby but with some key differences:

#### Integers (int)

```python title="Python integers (unlimited precision)"
small_int = 42
big_int = 123456789012345678901234567890
negative_int = -17
# Operations
result = 10 + 5      # 15
result = 10 - 5      # 5
result = 10 * 5      # 50
result = 10 / 5      # 2.0 (always returns float)
result = 10 // 5     # 2 (integer division)
result = 10 % 3      # 1 (modulo)
result = 10 ** 2     # 100 (exponentiation)
# Type checking
print(type(42))      # <class 'int'>
print(isinstance(42, int))  # True
```

#### Floats (float)

```python title="Python floats (double precision)"
pi = 3.14159
scientific = 1.23e-4  # 0.000123
negative_float = -2.5
# Operations
result = 10.5 + 2.3   # 12.8
result = 10.5 * 2     # 21.0
result = 10.5 / 2     # 5.25
# Special values
infinity = float('inf')
negative_infinity = float('-inf')
not_a_number = float('nan')
# Type checking
print(type(3.14))     # <class 'float'>
```

#### Complex Numbers (complex)

```python title="Python has built-in complex numbers"
z = 3 + 4j
w = complex(1, 2)    # 1 + 2j
# Operations
result = z + w        # (4+6j)
result = z * w        # (-5+10j)
result = abs(z)       # 5.0 (magnitude)
print(type(3 + 4j))   # <class 'complex'>
```

### Strings (str)

Python strings are immutable and support Unicode by default:

```python title="String creation"
single_quoted = 'Hello World'
double_quoted = "Hello World"
triple_quoted = """Multi-line
string"""
# Unicode support (default in Python 3)
unicode_string = "Hello 世界 🌟"
emoji = "Python 🐍"
# String operations
greeting = "Hello"
name = "Alice"
full_greeting = greeting + " " + name  # "Hello Alice"
repeated = "Ha" * 3                    # "HaHaHa"
# String methods
text = "  hello world  "
print(text.upper())        # "  HELLO WORLD  "
print(text.strip())        # "hello world"
print(text.replace("o", "0"))  # "  hell0 w0rld  "
print(text.split())        # ['hello', 'world']
# String formatting (f-strings - preferred)
age = 30
message = f"Hello {name}, you are {age} years old"
# String indexing and slicing
text = "Python"
print(text[0])        # 'P'
print(text[-1])       # 'n'
print(text[1:4])      # 'yth'
print(text[::2])      # 'Pto' (step by 2)
print(text[::-1])     # 'nohtyP' (reverse)
# Type checking
print(type("hello"))  # <class 'str'>
```

### Booleans (bool)

Python has explicit boolean type:

```python title="Boolean values"
true_value = True
false_value = False
# Truthiness (NOT like Ruby: there only false and nil are falsy; 0, "", [] and {} are truthy)
falsy_values = [False, None, 0, 0.0, "", [], (), {}]
truthy_values = [True, 1, 2.5, "hello", [1, 2], (1, 2), {"key": "value"}]
# Boolean operations
result = True and False   # False
result = True or False    # True
result = not True         # False
# Comparison operators
result = 5 == 5           # True
result = 5 != 3           # True
result = 5 > 3            # True
result = 5 >= 5           # True
result = 5 < 10           # True
result = 5 <= 5           # True
# Type checking
print(type(True))         # <class 'bool'>
print(bool(1))            # True
print(bool(0))            # False
print(bool(""))           # False
```

### None (NoneType)

Python's equivalent of Ruby's `nil`:

```python title="None value"
empty_value = None
uninitialized = None
# Checking for None
if value is None:
  print("Value is None")
# None vs other falsy values
print(None == False)      # False
print(None == 0)          # False
print(None == "")         # False
print(None is None)       # True
# Type checking
print(type(None))         # <class 'NoneType'>
```

---

## Collections

### Lists (list)

Python's equivalent of Ruby arrays - mutable, ordered sequences:

```python title="List creation"
empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
nested = [[1, 2], [3, 4]]
# List operations
numbers.append(6)         # [1, 2, 3, 4, 5, 6]
numbers.insert(0, 0)      # [0, 1, 2, 3, 4, 5, 6]
numbers.remove(3)         # [0, 1, 2, 4, 5, 6]
popped = numbers.pop()    # 6, list becomes [0, 1, 2, 4, 5]
popped = numbers.pop(0)   # 0, list becomes [1, 2, 4, 5]
# List slicing
numbers = [1, 2, 3, 4, 5]
print(numbers[1:3])       # [2, 3]
print(numbers[:3])        # [1, 2, 3]
print(numbers[2:])        # [3, 4, 5]
print(numbers[::2])       # [1, 3, 5] (step by 2)
print(numbers[::-1])      # [5, 4, 3, 2, 1] (reverse)
# List comprehensions (like Ruby's map/select)
squares = [x**2 for x in numbers]                    # [1, 4, 9, 16, 25]
evens = [x for x in numbers if x % 2 == 0]          # [2, 4]
squares_of_evens = [x**2 for x in numbers if x % 2 == 0]  # [4, 16]
# List methods
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort()            # [1, 1, 2, 3, 4, 5, 6, 9]
numbers.reverse()         # [9, 6, 5, 4, 3, 2, 1, 1]
count = numbers.count(1)  # 2
index = numbers.index(5)  # 2
# Type checking
print(type([1, 2, 3]))    # <class 'list'>
```

### Tuples (tuple)

Immutable sequences - like Ruby arrays but can't be modified:

```python title="Tuple creation"
empty_tuple = ()
single_item = (1,)        # Note the comma!
numbers = (1, 2, 3, 4, 5)
mixed = (1, "hello", 3.14)
# Tuple operations (read-only)
print(numbers[0])         # 1
print(numbers[1:3])       # (2, 3)
print(len(numbers))       # 5
# Tuple unpacking
x, y, z = (1, 2, 3)
print(x, y, z)            # 1 2 3
# Multiple assignment
a, b = 1, 2
print(a, b)               # 1 2
# Tuple methods
numbers = (1, 2, 2, 3, 2)
count = numbers.count(2)  # 3
index = numbers.index(3)  # 3
# Type checking
print(type((1, 2, 3)))    # <class 'tuple'>
```

### Dictionaries (dict)

Python's equivalent of Ruby hashes - key-value mappings:

```python title="Dictionary creation"
empty_dict = {}
person = {"name": "Alice", "age": 30, "city": "New York"}
mixed = {1: "one", "two": 2, True: "boolean"}
# Dictionary operations
person["email"] = "alice@example.com"    # Add/update
email = person["email"]                  # Access
email = person.get("email", "default")   # Safe access with default
del person["age"]                        # Delete key
# Dictionary methods
keys = list(person.keys())               # ['name', 'city', 'email']
values = list(person.values())           # ['Alice', 'New York', 'alice@example.com']
items = list(person.items())             # [('name', 'Alice'), ('city', 'New York'), ('email', 'alice@example.com')]
# Dictionary comprehensions
squares = {x: x**2 for x in range(5)}   # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
filtered = {k: v for k, v in person.items() if isinstance(v, str)}
# Merging dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
merged = {**dict1, **dict2}              # {'a': 1, 'b': 3, 'c': 4}
# Type checking
print(type({"key": "value"}))            # <class 'dict'>
```

### Sets (set)

Unordered collections of unique elements - like Ruby sets:

```python title="Set creation"
empty_set = set()
numbers = {1, 2, 3, 4, 5}
from_list = set([1, 2, 2, 3, 3, 4])     # {1, 2, 3, 4} (duplicates removed)
# Set operations
numbers.add(6)                           # {1, 2, 3, 4, 5, 6}
numbers.remove(1)                        # {2, 3, 4, 5, 6}
numbers.discard(10)                      # No error if not present
# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
union = set1 | set2                      # {1, 2, 3, 4, 5, 6}
intersection = set1 & set2               # {3, 4}
difference = set1 - set2                 # {1, 2}
symmetric_diff = set1 ^ set2             # {1, 2, 5, 6}
# Set comprehensions
evens = {x for x in range(10) if x % 2 == 0}  # {0, 2, 4, 6, 8}
# Type checking
print(type({1, 2, 3}))                   # <class 'set'>
```

---

## Type System Differences

### Dynamic vs Static Typing

**Python (Dynamic):**

```python title="Variables can change type"
x = 5
print(type(x))           # <class 'int'>
x = "hello"
print(type(x))           # <class 'str'>
x = [1, 2, 3]
print(type(x))           # <class 'list'>
```

**Ruby (Dynamic):**

```ruby
# Similar behavior
x = 5
puts x.class             # Integer
x = "hello"
puts x.class             # String
x = [1, 2, 3]
puts x.class             # Array
```

### Type Annotations (Python 3.5+)

Python supports optional type hints:

```python title="Function with type annotations"
def greet(name: str, age: int) -> str:
  return f"Hello {name}, you are {age} years old"


# Variable annotations
user_id: int = 123
user_name: str = "Alice"
scores: list[int] = [85, 92, 78]


# Complex type annotations
def process_user(user: dict[str, str | int]) -> str | None:
  return user.get("name")


# Type aliases
UserId = int
UserDict = dict[str, str | int]


def get_user(user_id: UserId) -> UserDict | None:
  # Implementation
  pass
```

### Type Checking

```python title="Runtime type checking"
x = 5
print(isinstance(x, int))        # True
print(isinstance(x, str))        # False
print(type(x) == int)            # True (less preferred)
# Multiple types
print(isinstance(x, (int, float)))  # True


# Duck typing (Python's preferred approach)
def process_data(data):
  # Works with any object that has a 'process' method
  return data.process()
```

---

## Type Checking and Annotations

### Using mypy for Static Type Checking

```python
# Install: uv add --dev mypy
# example.py
def greet(name: str, age: int) -> str:
  return f"Hello {name}, you are {age} years old"


# This would cause a type error with mypy
result = greet(123, "thirty")  # Wrong types!
# Run: uv run mypy example.py
```

### Type Annotations Best Practices

```python
from typing import Any


# Good: Specific types
def process_users(users: list[dict[str, str]]) -> list[str]:
  return [user["name"] for user in users]


# Good: Optional values
def find_user(user_id: int) -> dict[str, Any] | None:
  # Returns user dict or None
  pass


# Good: Union types
def process_data(data: str | bytes) -> str:
  if isinstance(data, bytes):
      return data.decode('utf-8')
  return data


# Avoid: Any (too permissive)
def bad_function(data: Any) -> Any:
  return data
```

---

## Common Patterns

### Data Structure Conversions

```python title="List to tuple"
numbers_list = [1, 2, 3, 4, 5]
numbers_tuple = tuple(numbers_list)
# Tuple to list
numbers_list = list(numbers_tuple)
# List to set (removes duplicates)
numbers_list = [1, 2, 2, 3, 3, 4]
unique_numbers = set(numbers_list)
# Set to list
numbers_list = list(unique_numbers)
# Dictionary from parallel lists
keys = ['name', 'age', 'city']
values = ['Alice', 30, 'New York']
person = dict(zip(keys, values))
# List of tuples to dictionary
pairs = [('name', 'Alice'), ('age', 30)]
person = dict(pairs)
```

### Data Validation

```python
def validate_user_data(data):
  """Validate user data with type checking."""
  if not isinstance(data, dict):
      raise TypeError("Data must be a dictionary")
  required_fields = ['name', 'age', 'email']
  for field in required_fields:
      if field not in data:
          raise ValueError(f"Missing required field: {field}")
  if not isinstance(data['name'], str):
      raise TypeError("Name must be a string")
  if not isinstance(data['age'], int) or data['age'] < 0:
      raise ValueError("Age must be a positive integer")
  return True
```

### Default Values and None Handling

```python title="Safe dictionary access"
user = {"name": "Alice"}
age = user.get("age", 0)  # Default to 0 if key doesn't exist
email = user.get("email")  # Returns None if key doesn't exist


# None checking
def process_user(user):
  if user is None:
      return "No user provided"
  name = user.get("name")
  if name is None:
      return "User has no name"
  return f"Processing user: {name}"


# Default values in functions
def greet(name=None):
  if name is None:
      name = "World"
  return f"Hello, {name}!"
```

---

## Ruby vs Python Comparison

### Basic Types

| Ruby                   | Python        | Notes                                   |
| ---------------------- | ------------- | --------------------------------------- |
| `Integer`              | `int`         | Both have unlimited precision           |
| `Float`                | `float`       | Both use double precision               |
| `String`               | `str`         | Python 3 strings are Unicode by default |
| `Symbol`               | No equivalent | Use strings or enums in Python          |
| `TrueClass/FalseClass` | `bool`        | Python has explicit boolean type        |
| `NilClass`             | `NoneType`    | `nil` vs `None`                         |
| `Array`                | `list`        | Both are mutable, ordered sequences     |
| `Hash`                 | `dict`        | Key-value mappings                      |
| `Set`                  | `set`         | Unordered unique collections            |
| `Range`                | `range`       | Python range is a lazy sequence         |

### Type System

| Aspect               | Ruby          | Python                  |
| -------------------- | ------------- | ----------------------- |
| **Typing**           | Dynamic       | Dynamic                 |
| **Type annotations** | Limited (RBS) | Full support (mypy)     |
| **Duck typing**      | Yes           | Yes                     |
| **Type checking**    | Runtime       | Runtime + static (mypy) |

### Common Operations

**Numbers:**

```ruby
# Ruby
5 / 2        # 2 (integer division)
5.0 / 2      # 2.5 (float division)
5 ** 2       # 25 (exponentiation)
```

```python title="Python"
5 / 2        # 2.5 (always float division)
5 // 2       # 2 (integer division)
5 ** 2       # 25 (exponentiation)
```

**Strings:**

```ruby
# Ruby
"Hello #{name}"  # String interpolation
"hello".upcase   # "HELLO"
"hello".capitalize  # "Hello"
```

```python title="Python"
f"Hello {name}"  # f-string interpolation
"hello".upper()  # "HELLO"
"hello".capitalize()  # "Hello"
```

**Collections:**

```ruby
# Ruby
[1, 2, 3].map { |x| x * 2 }     # [2, 4, 6]
[1, 2, 3].select { |x| x > 1 }  # [2, 3]
{name: "Alice", age: 30}        # Hash
```

```python title="Python"
[x * 2 for x in [1, 2, 3]]      # [2, 4, 6]
[x for x in [1, 2, 3] if x > 1] # [2, 3]
{"name": "Alice", "age": 30}    # Dictionary
```

### Key Differences

1. **Symbols**: Ruby has symbols (`:name`), Python doesn't

2. **String interpolation**: Ruby uses `#{}`, Python uses f-strings

3. **Division**: Python `/` always returns float, Ruby depends on operand types

4. **Type annotations**: Python has built-in support, Ruby has limited RBS

5. **Collections**: Python has tuples (immutable), Ruby doesn't

6. **Boolean**: Python has explicit `True`/`False`, Ruby has `true`/`false`

---

## Best Practices

### 1. Use Type Annotations

```python title="✅ Good - with type annotations"
def process_user(user: dict[str, Any]) -> str | None:
  return user.get("name")
```

```python title="❌ Avoid - no type hints"
def process_user(user):
  return user.get("name")
```

### 2. Choose Appropriate Data Structures

```python title="✅ Good - use sets for unique collections"
unique_tags = set(["python", "ruby", "python"])  # {"python", "ruby"}
```

```python title="❌ Avoid - using lists for unique items"
unique_tags = list(set(["python", "ruby", "python"]))  # Unnecessary conversion
```

```python title="✅ Good - use tuples for immutable sequences"
coordinates = (10, 20)
```

```python title="❌ Avoid - using lists for immutable data"
coordinates = [10, 20]  # Could be accidentally modified
```

### 3. Handle None Properly

```python title="✅ Good - explicit None checking"
def process_data(data):
  if data is None:
      return "No data"
  return f"Processing: {data}"
```

```python title="❌ Avoid - implicit None checking"
def process_data(data):
  if not data:  # This catches empty strings, 0, etc.
      return "No data"
  return f"Processing: {data}"
```

### 4. Use Comprehensions

```python title="✅ Good - list comprehension"
squares = [x**2 for x in range(10)]
```

```python title="❌ Avoid - manual loop"
squares = []
for x in range(10):
  squares.append(x**2)
```

```python title="✅ Good - dictionary comprehension"
user_ages = {user["name"]: user["age"] for user in users}
```

```python title="❌ Avoid - manual dictionary building"
user_ages = {}
for user in users:
  user_ages[user["name"]] = user["age"]
```

### 5. Leverage Built-in Functions

```python title="✅ Good - use built-ins"
total = sum([1, 2, 3, 4, 5])
maximum = max([1, 2, 3, 4, 5])
minimum = min([1, 2, 3, 4, 5])
length = len([1, 2, 3, 4, 5])
```

```python title="❌ Avoid - manual implementations"
total = 0
for num in [1, 2, 3, 4, 5]:
  total += num
```

### 6. Use Appropriate String Methods

```python title="✅ Good - string methods"
text = "  hello world  "
cleaned = text.strip().title()  # "Hello World"
```

```python title="❌ Avoid - manual string manipulation"
text = "  hello world  "
cleaned = text.lstrip().rstrip()
cleaned = cleaned[0].upper() + cleaned[1:].lower()
```

---

## Summary

### Key Takeaways

1. **Python has explicit types** but dynamic typing (like Ruby)

2. **Use type annotations** for better code documentation and IDE support

3. **Choose the right collection** for your use case (list, tuple, dict, set)

4. **Handle None explicitly** - it's Python's equivalent of Ruby's `nil`

5. **Use comprehensions** for cleaner, more Pythonic code

6. **Leverage built-in functions** and methods

### Migration from Ruby

| Ruby Concept        | Python Equivalent | Notes                      |
| ------------------- | ----------------- | -------------------------- |
| `Array`             | `list`            | Mutable, ordered sequences |
| `Hash`              | `dict`            | Key-value mappings         |
| `Symbol`            | `str` or `Enum`   | Use strings or enums       |
| `nil`               | `None`            | Explicit None type         |
| `true`/`false`      | `True`/`False`    | Capitalized in Python      |
| `#{}` interpolation | f-strings         | `f"Hello {name}"`          |
| `map`/`select`      | comprehensions    | `[x*2 for x in items]`     |

### When to Use Each Type

| Type      | When to Use                   | Example                        |
| --------- | ----------------------------- | ------------------------------ |
| **list**  | Mutable, ordered sequences    | `[1, 2, 3, 4, 5]`              |
| **tuple** | Immutable, ordered sequences  | `(1, 2, 3)`                    |
| **dict**  | Key-value mappings            | `{"name": "Alice", "age": 30}` |
| **set**   | Unique, unordered collections | `{1, 2, 3, 4}`                 |
| **str**   | Text data                     | `"Hello World"`                |
| **int**   | Whole numbers                 | `42`                           |
| **float** | Decimal numbers               | `3.14`                         |
| **bool**  | True/false values             | `True`, `False`                |
| **None**  | Absence of value              | `None`                         |

Understanding Python's data types is fundamental to writing effective Python code. The type system is similar to Ruby's but with some key differences that make Python code more explicit and self-documenting!
