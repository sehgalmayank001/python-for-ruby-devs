# Type Conversion

## Basic Type Conversions

### Ruby vs Python Overview

| Ruby Method | Python Function | Example                       |
| ----------- | --------------- | ----------------------------- |
| `to_i`      | `int()`         | `int("123")` → `123`          |
| `to_f`      | `float()`       | `float("3.14")` → `3.14`      |
| `to_s`      | `str()`         | `str(123)` → `"123"`          |
| `to_a`      | `list()`        | `list((1,2,3))` → `[1,2,3]`   |
| `to_h`      | `dict()`        | `dict([('a',1)])` → `{'a':1}` |

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Examples**

</div>

<div markdown>

**Python Equivalents**

</div>

<div markdown>

```ruby
# Ruby type conversions
"123".to_i          # 123
"3.14".to_f         # 3.14
123.to_s            # "123"
(1..5).to_a         # [1, 2, 3, 4, 5]
[[:a, 1], [:b, 2]].to_h  # {a: 1, b: 2}
# Safe conversions (return defaults)
"abc".to_i          # 0
"3.14".to_i         # 3 (truncates)
nil.to_s            # ""
```

</div>

<div markdown>

```python title="Python type conversions"
int("123")          # 123
float("3.14")       # 3.14
str(123)            # "123"
list(range(1, 6))   # [1, 2, 3, 4, 5]
dict([('a', 1), ('b', 2)])  # {'a': 1, 'b': 2}
# Error handling required
try:
  int("abc")      # ValueError: invalid literal
except ValueError:
  result = 0
int(3.14)           # 3 (truncates)
str(None)           # "None"
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## String Conversions

### Converting TO String (like Ruby's to_s)

```python title="Basic string conversion"
str(123)            # "123"
str(3.14)           # "3.14"
str(True)           # "True"
str(False)          # "False"
str(None)           # "None"
str([1, 2, 3])      # "[1, 2, 3]"
str({'a': 1})       # "{'a': 1}"
# String representations
repr(123)           # "123"
repr("hello")       # "'hello'" (shows quotes)
repr([1, 2, 3])     # "[1, 2, 3]"
repr(None)          # "None"
# Formatting conversions
"{:.2f}".format(3.14159)  # "3.14"
f"{42:04d}"               # "0042"
```

### Converting FROM String

```python title="String to other types"
int("123")          # 123
float("3.14")       # 3.14
bool("True")        # True
bool("")            # False
# String to collections
list("hello")       # ['h', 'e', 'l', 'l', 'o']
tuple("abc")        # ('a', 'b', 'c')
set("hello")        # {'h', 'e', 'l', 'o'}
# String parsing
"1,2,3".split(",")  # ["1", "2", "3"]
[int(x) for x in "1,2,3".split(",")]  # [1, 2, 3]
```

---

## Numeric Conversions

### Integer Conversions (like Ruby's to_i)

```python title="Basic integer conversion"
int("123")          # 123
int(3.14)           # 3 (truncates)
int(True)           # 1
int(False)          # 0
# With base conversion
int("1010", 2)      # 10 (binary)
int("FF", 16)       # 255 (hexadecimal)
int("77", 8)        # 63 (octal)
# Error cases (Ruby returns 0, Python raises ValueError)
try:
  int("abc")
except ValueError:
  result = 0      # Handle like Ruby
try:
  int("123.45")   # ValueError in Python
except ValueError:
  result = int(float("123.45"))  # Convert via float first
```

### Float Conversions (like Ruby's to_f)

```python title="Basic float conversion"
float("3.14")       # 3.14
float("123")        # 123.0
float(123)          # 123.0
float(True)         # 1.0
float(False)        # 0.0
# Special values
float("inf")        # inf
float("-inf")       # -inf
float("nan")        # nan
# Scientific notation
float("1.23e-4")    # 0.000123
float("1e10")       # 10000000000.0
```

### Complex Numbers

```python title="Complex number conversion"
complex("1+2j")     # (1+2j)
complex(1, 2)       # (1+2j)
complex(3.14)       # (3.14+0j)
# From string with spaces (need to remove them)
complex("1 + 2j".replace(" ", ""))  # (1+2j)
```

---

## Collection Conversions

### List Conversions (like Ruby's to_a)

```python title="Various to list conversions"
list("hello")       # ['h', 'e', 'l', 'l', 'o']
list((1, 2, 3))     # [1, 2, 3] (tuple to list)
list({1, 2, 3})     # [1, 2, 3] (set to list, order may vary)
list(range(5))      # [0, 1, 2, 3, 4]
list({'a': 1, 'b': 2}.keys())    # ['a', 'b']
list({'a': 1, 'b': 2}.values())  # [1, 2]
list({'a': 1, 'b': 2}.items())   # [('a', 1), ('b', 2)]
# Generator to list
list(x**2 for x in range(5))  # [0, 1, 4, 9, 16]
```

### Tuple Conversions

```python title="Various to tuple conversions"
tuple([1, 2, 3])    # (1, 2, 3)
tuple("hello")      # ('h', 'e', 'l', 'l', 'o')
tuple({1, 2, 3})    # (1, 2, 3)
tuple(range(3))     # (0, 1, 2)
# Single item tuple (note the comma)
tuple([42])         # (42,)
(42,)              # Single item tuple literal
```

### Set Conversions

```python title="Various to set conversions"
set([1, 2, 2, 3])   # {1, 2, 3} (removes duplicates)
set("hello")        # {'h', 'e', 'l', 'o'}
set((1, 2, 3))      # {1, 2, 3}
set(range(5))       # {0, 1, 2, 3, 4}
# Remove duplicates from list
unique_list = list(set([1, 2, 2, 3, 3]))  # [1, 2, 3]
```

### Dictionary Conversions (like Ruby's to_h)

```python title="Various to dict conversions"
dict([('a', 1), ('b', 2)])           # {'a': 1, 'b': 2}
dict(zip(['a', 'b'], [1, 2]))        # {'a': 1, 'b': 2}
dict(a=1, b=2)                       # {'a': 1, 'b': 2}
dict([['key1', 'val1'], ['key2', 'val2']])  # {'key1': 'val1', 'key2': 'val2'}
# From other mappings
new_dict = dict(existing_dict)       # Copy dictionary
dict(enumerate(['a', 'b', 'c']))     # {0: 'a', 1: 'b', 2: 'c'}
# Dictionary comprehension
{x: x**2 for x in range(5)}          # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

---

## Safe Conversions

Ruby's `to_*` methods are safe and return sensible defaults. Python raises exceptions, so we need safe wrapper functions:

### Safe Integer Conversion

```python
def to_i(value, default=0):
  """Ruby-style safe integer conversion"""
  try:
      if value is None:
          return default
      if isinstance(value, str):
          value = value.strip()
          if not value:
              return default
          # Handle float strings like Ruby
          return int(float(value)) if "." in value else int(value)
      return int(value)
  except (ValueError, TypeError, OverflowError):
      return default
```

```python title="Usage examples"
to_i("123")         # 123
to_i("123.45")      # 123 (like Ruby)
to_i("abc")         # 0 (like Ruby)
to_i("")            # 0
to_i(None)          # 0
to_i("  42  ")      # 42
to_i([])            # 0
```

### Safe Float Conversion

```python
def to_f(value, default=0.0):
  """Ruby-style safe float conversion"""
  try:
      if value is None:
          return default
      if isinstance(value, str):
          value = value.strip()
          if not value:
              return default
      return float(value)
  except (ValueError, TypeError, OverflowError):
      return default
```

```python title="Usage examples"
to_f("3.14")        # 3.14
to_f("123")         # 123.0
to_f("abc")         # 0.0 (like Ruby)
to_f("")            # 0.0
to_f(None)          # 0.0
to_f("  2.5  ")     # 2.5
```

### Safe String Conversion

```python
def to_s(value):
  """Ruby-style safe string conversion"""
  if value is None:
      return ""
  try:
      return str(value)
  except Exception:
      return ""
```

```python title="Usage examples"
to_s(123)           # "123"
to_s(None)          # "" (like Ruby)
to_s([1, 2, 3])     # "[1, 2, 3]"
to_s(True)          # "True"
```

### Safe List Conversion

```python
def to_a(value):
  """Ruby-style safe array conversion"""
  if value is None:
      return []
  if isinstance(value, str):
      return list(value)  # Split into characters
  try:
      if hasattr(value, '__iter__'):
          return list(value)
      else:
          return [value]  # Wrap single value
  except TypeError:
      return [value]
```

```python title="Usage examples"
to_a([1, 2, 3])     # [1, 2, 3]
to_a((1, 2, 3))     # [1, 2, 3]
to_a("hello")       # ['h', 'e', 'l', 'l', 'o']
to_a(42)            # [42]
to_a(None)          # []
to_a(range(3))      # [0, 1, 2]
```

---

## Boolean Conversions

### Python's Truthiness

```python title="Falsy values in Python"
falsy_values = [
  False, None, 0, 0.0, 0j,    # Basic falsy
  "", [], (), {}, set(),       # Empty collections
  frozenset()                  # Empty frozen set
]
# Everything else is truthy
truthy_values = [
  True, 1, -1, 0.1, 1j,       # Non-zero numbers
  "hello", " ", "0", "false",  # Non-empty strings
  [1], [0], [None],           # Non-empty lists
  (1,), (0,),                 # Non-empty tuples
  {"key": None}, {0: "val"}    # Non-empty dicts
]
# Testing truthiness
bool(value)  # Converts to boolean
```

### Custom Boolean Conversion

```python
def to_bool(value, default=False):
  """Convert various values to boolean"""
  if value is None:
      return default
  if isinstance(value, bool):
      return value
  if isinstance(value, str):
      value = value.strip().lower()
      if value in ('true', '1', 'yes', 'on', 't', 'y'):
          return True
      elif value in ('false', '0', 'no', 'off', 'f', 'n', ''):
          return False
      else:
          return default
  if isinstance(value, (int, float)):
      return value != 0
  # For collections and other objects
  try:
      return bool(value)
  except Exception:
      return default
```

```python title="Usage examples"
to_bool("true")     # True
to_bool("false")    # False
to_bool("1")        # True
to_bool("0")        # False
to_bool("yes")      # True
to_bool("no")       # False
to_bool("")         # False
to_bool(None)       # False
to_bool(42)         # True
to_bool([])         # False
to_bool([1])        # True
```

---

## Advanced Conversions

### Custom Object Conversions

```python
class Person:
  def __init__(self, name, age):
      self.name = name
      self.age = age

  def __str__(self):          # Called by str() - like Ruby's to_s
      return f"{self.name} ({self.age})"

  def __repr__(self):         # Debug representation
      return f"Person('{self.name}', {self.age})"

  def __int__(self):          # Called by int() - like Ruby's to_i
      return self.age

  def __float__(self):        # Called by float() - like Ruby's to_f
      return float(self.age)

  def __bool__(self):         # Called by bool()
      return self.age > 0

  def to_dict(self):          # Custom conversion method
      return {'name': self.name, 'age': self.age}
```

```python title="Usage"
person = Person("Alice", 30)
str(person)         # "Alice (30)"
repr(person)        # "Person('Alice', 30)"
int(person)         # 30
float(person)       # 30.0
bool(person)        # True
person.to_dict()    # {'name': 'Alice', 'age': 30}
```

### JSON Conversions

```python
import json
# Python objects to JSON string
data = {"name": "Alice", "ages": [25, 30, 35]}
json_string = json.dumps(data)
# '{"name": "Alice", "ages": [25, 30, 35]}'
# JSON string to Python objects
parsed_data = json.loads(json_string)
# {'name': 'Alice', 'ages': [25, 30, 35]}
# Pretty JSON
pretty_json = json.dumps(data, indent=2, sort_keys=True)
```

### Bytes and String Conversions

```python title="String to bytes"
text = "Hello World"
bytes_data = text.encode('utf-8')      # b'Hello World'
bytes_data = bytes(text, 'utf-8')      # Alternative
# Bytes to string
decoded_text = bytes_data.decode('utf-8')  # "Hello World"
# Other byte conversions
byte_list = list(b'ABC')               # [65, 66, 67] (ASCII values)
bytes_from_list = bytes([65, 66, 67])  # b'ABC'
```

---

## Common Patterns

### Data Cleaning and Processing

```python title="Clean and convert user input"
def clean_input(value, target_type=str, default=None):
  """Clean and convert user input"""
  if value is None:
      return default
  # Clean string input
  if isinstance(value, str):
      value = value.strip()
      if not value and default is not None:
          return default
  # Convert to target type
  if target_type == int:
      return to_i(value, default or 0)
  elif target_type == float:
      return to_f(value, default or 0.0)
  elif target_type == bool:
      return to_bool(value, default or False)
  else:
      return to_s(value) if value else (default or "")
```

```python title="Usage"
age = clean_input("  25  ", int)        # 25
price = clean_input("19.99", float)     # 19.99
active = clean_input("true", bool)      # True
```

### CSV/Data Processing

```python title="Process CSV-like data"
def process_row(row, types):
  """Convert CSV row based on type specification"""
  result = []
  for i, (value, target_type) in enumerate(zip(row, types)):
      if target_type == int:
          result.append(to_i(value))
      elif target_type == float:
          result.append(to_f(value))
      elif target_type == bool:
          result.append(to_bool(value))
      else:
          result.append(to_s(value))
  return result
```

```python title="Usage"
csv_row = ["Alice", "30", "19.99", "true"]
types = [str, int, float, bool]
processed = process_row(csv_row, types)
# ["Alice", 30, 19.99, True]
```

### Form Data Processing

```python
def process_form_data(form_data):
  """Process web form data with type conversion"""
  processed = {}
  # Define expected types
  field_types = {
      'name': str,
      'age': int,
      'salary': float,
      'active': bool,
      'tags': list  # Special handling for lists
  }
  for field, value in form_data.items():
      expected_type = field_types.get(field, str)
      if expected_type == list:
          # Handle comma-separated values
          if isinstance(value, str):
              processed[field] = [x.strip() for x in value.split(',')]
          else:
              processed[field] = to_a(value)
      elif expected_type == int:
          processed[field] = to_i(value)
      elif expected_type == float:
          processed[field] = to_f(value)
      elif expected_type == bool:
          processed[field] = to_bool(value)
      else:
          processed[field] = to_s(value)
  return processed
```

```python title="Usage"
form = {
  'name': '  Alice  ',
  'age': '30',
  'salary': '50000.50',
  'active': 'true',
  'tags': 'python, ruby, javascript'
}
result = process_form_data(form)
# {'name': 'Alice', 'age': 30, 'salary': 50000.5,
#  'active': True, 'tags': ['python', 'ruby', 'javascript']}
```

---

## Ruby vs Python Comparison

### Conversion Methods Summary

| Operation  | Ruby            | Python             | Safe Python Version |
| ---------- | --------------- | ------------------ | ------------------- |
| To Integer | `"123".to_i`    | `int("123")`       | `to_i("123")`       |
| To Float   | `"3.14".to_f`   | `float("3.14")`    | `to_f("3.14")`      |
| To String  | `123.to_s`      | `str(123)`         | `to_s(123)`         |
| To Array   | `(1..3).to_a`   | `list(range(1,4))` | `to_a(range(1,4))`  |
| To Hash    | `:a,1.to_h` | `dict([('a',1)])`  | -                   |
| To Symbol  | `"name".to_sym` | No equivalent      | Use string          |

### Error Handling Differences

```ruby
# Ruby - safe by default
"abc".to_i          # 0 (no error)
"123.45".to_i       # 123 (truncates)
nil.to_s            # "" (empty string)
nil.to_a            # [] (empty array)
```

```python title="Python - explicit error handling"
try:
  int("abc")      # ValueError
except ValueError:
  result = 0
int(123.45)         # 123 (works)
str(None)           # "None" (not empty)
list(None)          # TypeError
# Safe versions
to_i("abc")         # 0 (like Ruby)
to_s(None)          # "" (like Ruby)
to_a(None)          # [] (like Ruby)
```

### Truthiness Comparison

```ruby
# Ruby falsy values
nil, false
# Ruby truthy values
0, "", [], {}       # All truthy in Ruby!
```

```python title="Python falsy values"
None, False, 0, 0.0, "", [], {}, set()
# Python truthy values
1, "hello", [1], {"a": 1}
```

---

## Best Practices

### 1. Use Safe Conversion Functions

```python title="Good - handle potential errors"
def safe_convert(value, target_type, default=None):
  """Safely convert value to target type"""
  try:
      if target_type == int:
          return int(float(str(value).strip())) if "." in str(value) else int(str(value).strip())
      elif target_type == float:
          return float(str(value).strip())
      elif target_type == bool:
          return to_bool(value)
      else:
          return target_type(value)
  except (ValueError, TypeError):
      return default


# Avoid - direct conversion without error handling
# result = int(user_input)  # May crash
```

### 2. Validate Before Converting

```python title="Good - validate first"
def convert_with_validation(value, target_type):
  """Convert with validation"""
  if value is None:
      raise ValueError("Value cannot be None")
  if target_type == int:
      if isinstance(value, str) and not value.strip().replace('-', '').replace('.', '').isdigit():
          raise ValueError(f"'{value}' is not a valid integer")
      return int(float(str(value).strip())) if "." in str(value) else int(str(value).strip())
  # Add more type validations as needed
  return target_type(value)
```

### 3. Use Type Hints

```python
from typing import Any


def convert_value(value: Any, target_type: type, default: Any = None) -> Any:
  """Convert value to target type with type hints"""
  try:
      return target_type(value)
  except (ValueError, TypeError):
      return default
```

### 4. Create Conversion Utilities

```python
class Converter:
  """Ruby-like conversion utility class"""

  @staticmethod
  def to_i(value, default=0):
      """Safe integer conversion"""
      try:
          if value is None:
              return default
          return int(float(str(value).strip())) if "." in str(value) else int(str(value).strip())
      except (ValueError, TypeError):
          return default

  @staticmethod
  def to_f(value, default=0.0):
      """Safe float conversion"""
      try:
          if value is None:
              return default
          return float(str(value).strip())
      except (ValueError, TypeError):
          return default

  @staticmethod
  def to_s(value):
      """Safe string conversion"""
      return "" if value is None else str(value)

  @staticmethod
  def to_a(value):
      """Safe list conversion"""
      if value is None:
          return []
      try:
          if hasattr(value, '__iter__') and not isinstance(value, str):
              return list(value)
          return [value]
      except TypeError:
          return [value]
```

```python title="Usage"
conv = Converter()
result = conv.to_i("123")    # 123
result = conv.to_f("abc")    # 0.0
```

### 5. Handle User Input Carefully

```python
def get_user_input(prompt, target_type=str, default=None, validator=None):
  """Get and convert user input safely"""
  while True:
      try:
          value = input(prompt).strip()
          if not value and default is not None:
              return default
          # Convert to target type
          if target_type == int:
              result = int(float(value)) if "." in value else int(value)
          elif target_type == float:
              result = float(value)
          elif target_type == bool:
              result = to_bool(value)
          else:
              result = str(value)
          # Apply validator if provided
          if validator and not validator(result):
              print("Invalid input. Please try again.")
              continue
          return result
      except (ValueError, TypeError):
          print(f"Please enter a valid {target_type.__name__}")
```

```python title="Usage"
age = get_user_input("Enter age: ", int, 0, lambda x: 0 <= x <= 120)
active = get_user_input("Active (y/n): ", bool)
```

---

## Summary

### Key Takeaways

1. **Python uses constructor functions** (`int()`, `str()`, etc.) instead of Ruby's `to_*` methods

2. **Python raises exceptions** for invalid conversions, Ruby returns defaults

3. **Create safe wrapper functions** for Ruby-like behavior

4. **Use try/except blocks** for error handling during conversion

5. **Type hints help** document expected types and catch errors early

### Quick Reference

```python title="Basic conversions"
int("123")          # Ruby: "123".to_i
float("3.14")       # Ruby: "3.14".to_f
str(123)            # Ruby: 123.to_s
list(iterable)      # Ruby: something.to_a
dict(pairs)         # Ruby: pairs.to_h
# Safe conversions (create these functions)
to_i("abc", 0)      # Ruby: "abc".to_i
to_f("xyz", 0.0)    # Ruby: "xyz".to_f
to_s(None)          # Ruby: nil.to_s
to_a(value)         # Ruby: value.to_a
# Error handling
try:
  result = int(value)
except ValueError:
  result = 0      # Default value
```

### Migration Tips

1. Replace `value.to_i` with `int(value)` (wrap in try/except)

2. Replace `value.to_f` with `float(value)` (wrap in try/except)

3. Replace `value.to_s` with `str(value)` (safe for most cases)

4. Replace `value.to_a` with `list(value)` (handle strings separately)

5. Create utility functions for Ruby-like safe behavior

The main difference is that **Ruby is safe by default** (returns sensible defaults) while **Python is explicit** (raises exceptions). Choose the approach that fits your application's error handling philosophy!
