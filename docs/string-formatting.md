# String Formatting

## String Formatting Evolution

Python has evolved through **five different string formatting approaches**, each addressing limitations of the previous ones:

| Method               | Python Version | Status         | Key Features             |
| -------------------- | -------------- | -------------- | ------------------------ |
| **% operator**       | Python 1.x     | ❌ Legacy      | C-style printf syntax    |
| **str.format()**     | Python 2.6+    | ⚠️ Limited     | More flexible than %     |
| **F-strings**        | Python 3.6+    | ✅ Modern      | Most readable & powerful |
| **Template strings** | Python 2.4+    | 🔧 Specialized | Safe for user input      |
| **T-strings**        | Python 3.14+   | 🔧 Specialized | Returns Template, not str |

**Modern Recommendation**: Use **f-strings** for all new Python 3.6+ code.

---

## C-style % Formatting

### Basic Syntax

```python title="Simple substitution"
name = "Alice"
age = 30
message = "Hello %s, you are %d years old" % (name, age)
print(message)  # Hello Alice, you are 30 years old
# Single value (no tuple needed)
greeting = "Hello %s!" % name
print(greeting)  # Hello Alice!
```

### Format Specifiers

```python title="Common format specifiers"
text = "Hello"
number = 42
float_num = 3.14159
print("%s" % text)        # Hello (string)
print("%d" % number)      # 42 (decimal integer)
print("%f" % float_num)   # 3.141590 (float)
print("%.2f" % float_num) # 3.14 (float with 2 decimal places)
print("%x" % number)      # 2a (hexadecimal)
print("%o" % number)      # 52 (octal)
print("%r" % text)        # 'Hello' (repr)
```

### Advanced Formatting

```python title="Width and alignment"
name = "Bob"
score = 95.5
print("%-10s = %8.2f" % (name, score))    # Bob        =    95.50 (left-align)
print("%10s = %8.2f" % (name, score))     #        Bob =    95.50 (right-align)
print("%*s = %*.2f" % (10, name, 8, score))  # Dynamic width
# Zero padding
print("%05d" % 42)        # 00042
print("%08.2f" % 3.14)    # 00003.14
```

### Dictionary Formatting

```python title="Using dictionaries to avoid order issues"
data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
# Named placeholders
message = "Hello %(name)s, you are %(age)d years old from %(city)s" % data
print(message)  # Hello Alice, you are 30 years old from New York
# Reusing values
template = "%(name)s loves %(name)s's job"
print(template % data)  # Alice loves Alice's job
```

### Problems with % Formatting

**Problem 1: Order Sensitivity**

```python
name = "Alice"
age = 30
```

```python title="✅ Works"
message = "Hello %s, age %d" % (name, age)
```

```python title="❌ Fails at runtime - wrong order"
try:
  bad = "Hello %s, age %d" % (age, name)
except TypeError as e:
  print(f"Error: {e}")  # TypeError: %d format: a real number is required, not str
```

**Problem 2: Hard to Read with Modifications**

```python
pantry = [('apples', 5), ('bananas', 3), ('oranges', 2)]
# Simple case is okay
for i, (item, count) in enumerate(pantry):
  print("#%d: %-10s = %d" % (i, item, count))
# With modifications becomes unreadable
for i, (item, count) in enumerate(pantry):
  print("#%d: %-10s = %d" % (
      i + 1,           # Spreads across
      item.title(),    # multiple lines
      count * 2))      # Hard to follow
```

**Problem 3: Value Repetition**

```python
name = "Max"
# Must repeat the same value
template = "%s loves food. See %s cook."
formatted = template % (name, name)  # Repetitive and error-prone
```

**Problem 4: Verbosity**

```python title="Dictionary approach is verbose"
data = {'soup': 'lentil', 'main': 'chicken', 'dessert': 'cake'}
template = "Today's menu: %(soup)s soup, %(main)s main, %(dessert)s dessert"
formatted = template % data  # Key specified multiple times
```

---

## str.format() Method

### Basic Syntax

```python title="Simple substitution"
name = "Alice"
age = 30
message = "Hello {}, you are {} years old".format(name, age)
print(message)  # Hello Alice, you are 30 years old
# Named placeholders
message = "Hello {name}, you are {age} years old".format(name=name, age=age)
print(message)  # Hello Alice, you are 30 years old
```

### Format Specifiers

```python title="Basic formatting"
number = 3.14159
text = "Hello"
print("{:.2f}".format(number))    # 3.14
print("{:>10}".format(text))      # "     Hello" (right-align)
print("{:<10}".format(text))      # "Hello     " (left-align)
print("{:^10}".format(text))      # "  Hello   " (center-align)
print("{:>10.2f}".format(number)) # "      3.14"
# Thousands separator
big_number = 1234567
print("{:,}".format(big_number))  # 1,234,567
```

### Positional and Keyword Arguments

```python title="Positional arguments"
name = "Alice"
age = 30
city = "New York"
# By position
message = "Hello {}, you are {} from {}".format(name, age, city)
# By index (can reorder)
message = "Hello {2}, you are {1} from {0}".format(city, age, name)
# Mixed positional and keyword
message = "Hello {}, you are {age} from {city}".format(name, age=age, city=city)
```

### Advanced Features

```python title="Dictionary unpacking"
data = {'name': 'Alice', 'age': 30, 'city': 'New York'}
message = "Hello {name}, you are {age} from {city}".format(**data)
# List indexing
items = ['apple', 'banana', 'orange']
message = "First: {0[0]}, Second: {0[1]}".format(items)
# Nested dictionary access
menu = {'soup': {'name': 'lentil', 'price': 5.99}}
message = "Soup: {menu[soup][name]}, Price: ${menu[soup][price]:.2f}".format(menu=menu)


# Attribute access
class Person:
  def __init__(self, name, age):
      self.name = name
      self.age = age


person = Person("Alice", 30)
message = "Hello {p.name}, you are {p.age}".format(p=person)
```

### Problems with str.format()

**Still Verbose with Modifications**

```python
pantry = [('apples', 5), ('bananas', 3)]
# Still hard to read with modifications
for i, (item, count) in enumerate(pantry):
  formatted = "#{}: {:<10s} = {}".format(
      i + 1,           # Still spread across
      item.title(),    # multiple lines
      count * 2)       # Still hard to follow
```

**Limited Expressiveness**

```python title="Can't do complex expressions inline"
name = "alice"
# Would be nice: f"Hello {name.title()}"
# But with str.format():
formatted = "Hello {}".format(name.title())  # Less readable
```

---

## F-Strings (Recommended)

### Basic Syntax

```python title="Simple substitution - clean and readable"
name = "Alice"
age = 30
message = f"Hello {name}, you are {age} years old"
print(message)  # Hello Alice, you are 30 years old
# Variables are referenced by name, not position
key = "my_var"
value = 1.234
formatted = f"{key} = {value}"  # my_var = 1.234
```

### Format Specifiers

```python title="All the same format options as str.format()"
number = 3.14159
text = "Hello"
print(f"{number:.2f}")        # 3.14
print(f"{text:>10}")          # "     Hello"
print(f"{text:<10}")          # "Hello     "
print(f"{text:^10}")          # "  Hello   "
print(f"{number:>10.2f}")     # "      3.14"
# Thousands separator
big_number = 1234567
print(f"{big_number:,}")      # 1,234,567
# Dynamic format specifiers
precision = 3
print(f"{number:.{precision}f}")  # 3.142
```

### Full Python Expressions

**Method Calls**

```python
name = "alice"
message = f"Hello {name.title()}"  # Hello Alice
user = {'name': 'John', 'email': 'john@example.com'}
formatted = f"User: {user['name'].upper()} ({user['email']})"
```

**Mathematical Operations**

```python
price = 19.99
tax_rate = 0.08
total = f"Total: ${price * (1 + tax_rate):.2f}"  # Total: $21.59
# Complex calculations
numbers = [1, 2, 3, 4, 5]
stats = f"Sum: {sum(numbers)}, Avg: {sum(numbers)/len(numbers):.1f}"
```

**Conditionals**

```python
score = 85
grade = f"Grade: {'Pass' if score >= 70 else 'Fail'}"  # Grade: Pass
# Ternary operator
age = 25
status = f"Status: {'Adult' if age >= 18 else 'Minor'}"
```

**List Comprehensions**

```python
numbers = [1, 2, 3, 4, 5]
squares = f"Squares: {[n**2 for n in numbers]}"  # Squares: [1, 4, 9, 16, 25]
# Filtering
evens = f"Even numbers: {[n for n in numbers if n % 2 == 0]}"  # Even numbers: [2, 4]
```

**Function Calls**

```python
import math
radius = 5
area = f"Circle area: {math.pi * radius**2:.2f}"  # Circle area: 78.54


# Custom functions
def get_status(score):
  return "Excellent" if score >= 90 else "Good" if score >= 70 else "Needs Improvement"


score = 85
message = f"Your performance is: {get_status(score)}"  # Your performance is: Good
```

### Debugging Features

**Repr and Str Conversion**

```python
variable = "test string"
print(f"{variable!r}")       # 'test string' (shows quotes)
print(f"{variable!s}")       # test string (regular string)
# Debug with repr
data = {'name': 'Alice', 'age': 30}
print(f"Data: {data!r}")     # Data: {'name': 'Alice', 'age': 30}
```

**Variable Debugging (Python 3.8+)**

```python
x = 10
y = 20
print(f"{x=}")              # x=10 (shows variable name and value)
print(f"{x=}, {y=}")        # x=10, y=20
print(f"{x + y=}")          # x + y=30
```

### Multiline F-strings

```python title="Using adjacent string concatenation"
name = "Alice"
age = 30
location = "New York"
message = (f"Hello {name}! "
        f"You are {age} years old "
        f"and live in {location}.")
# With line breaks
formatted = f"""
User Information:
Name: {name}
Age: {age}
Location: {location}
Status: {'Active' if age >= 18 else 'Minor'}
"""
```

### Escaping Braces

```python title="To include literal braces in f-strings"
name = "Alice"
message = f"Hello {name}, this is a {{curly brace}} example"
print(message)  # Hello Alice, this is a {curly brace} example
# For format strings
template = f"Value: {{value}}"
formatted = template.format(value=42)  # Value: 42
```

---

## Performance Comparison

F-strings are the fastest string formatting method:

```python
import timeit
# Test data
name = "Alice"
age = 30
score = 95.5


# Different formatting methods
def c_style():
  return "Hello %s, age %d, score %.1f" % (name, age, score)


def str_format():
  return "Hello {}, age {}, score {:.1f}".format(name, age, score)


def f_string():
  return f"Hello {name}, age {age}, score {score:.1f}"


# Timing (typical results on modern Python)
print("C-style:   ", timeit.timeit(c_style, number=1000000))
print("str.format:", timeit.timeit(str_format, number=1000000))
print("f-string:  ", timeit.timeit(f_string, number=1000000))
# F-strings are typically 20-30% faster than str.format()
# and 10-15% faster than % formatting
```

---

## Migration Guide

### From % Formatting to F-strings

```python title="Old: % formatting"
name = "Alice"
age = 30
message = "Hello %s, you are %d years old" % (name, age)
# New: f-string
message = f"Hello {name}, you are {age} years old"
# Old: with format specifiers
formatted = "%-10s = %.2f" % (key, value)
# New: f-string with format specifiers
formatted = f"{key:<10} = {value:.2f}"
# Old: dictionary formatting
data = {'name': 'Alice', 'age': 30}
message = "Hello %(name)s, you are %(age)d" % data
# New: f-string with dictionary unpacking
message = f"Hello {data['name']}, you are {data['age']}"
```

### From str.format() to F-strings

```python title="Old: str.format()"
message = "Hello {}, you are {} years old".format(name, age)
# New: f-string
message = f"Hello {name}, you are {age} years old"
# Old: named placeholders
message = "Hello {name}, you are {age}".format(name=name, age=age)
# New: f-string (variables by name)
message = f"Hello {name}, you are {age}"
# Old: complex formatting
formatted = "{:<10} = {:.2f}".format(key, value)
# New: f-string
formatted = f"{key:<10} = {value:.2f}"
```

### Common Conversion Patterns

```python
# Template strings (when you need to store format separately)
# Old: str.format() is better for this case
template = "Hello {name}, you are {age} years old"
# ... later in code ...
message = template.format(name="Alice", age=30)
# New: f-strings for immediate formatting
name = "Alice"
age = 30
message = f"Hello {name}, you are {age} years old"
# For user input (use Template strings for safety)
from string import Template
user_template = Template("Hello $name, you are $age years old")
# This is safer than f-strings for user-provided templates
```

---

## Best Practices

### 1. Use F-strings for Modern Code

```python title="✅ Good - f-strings for all new code"
name = "Alice"
age = 30
message = f"Hello {name}, you are {age} years old"
```

```python title="❌ Avoid - legacy methods"
message = "Hello %s, you are %d years old" % (name, age)
message = "Hello {}, you are {} years old".format(name, age)
```

### 2. Keep Expressions Simple

```python title="✅ Good - simple expressions"
name = "alice"
message = f"Hello {name.title()}"
# ⚠️ Avoid - complex expressions in f-strings
message = f"Hello {name.title() if name else 'Guest' if name is not None else 'Unknown'}"
```

```python title="✅ Better - extract complex logic"
def get_display_name(name):
  if name is None:
      return 'Unknown'
  return name.title() if name else 'Guest'


message = f"Hello {get_display_name(name)}"
```

### 3. Use Appropriate Format Specifiers

```python title="✅ Good - appropriate formatting"
price = 19.99
print(f"Price: ${price:.2f}")      # Price: $19.99
percentage = 0.1234
print(f"Percentage: {percentage:.1%}")  # Percentage: 12.3%
number = 1234567
print(f"Number: {number:,}")       # Number: 1,234,567
```

### 4. Handle Edge Cases

```python title="✅ Good - handle None and empty values"
def format_user_info(user):
  name = user.get('name', 'Unknown')
  age = user.get('age', 0)
  return f"Name: {name}, Age: {age}"
```

```python title="✅ Good - safe attribute access"
def format_person(person):
  name = getattr(person, 'name', 'Unknown')
  age = getattr(person, 'age', 0)
  return f"Name: {name}, Age: {age}"
```

### 5. Use for Logging and Debugging

```python
import logging
```

```python title="✅ Good - lazy %s args for logging"
user_id = 123
action = "login"
logging.info("User %s performed %s", user_id, action)
```

```python title="✅ Good - debug information"
def process_data(data):
  print(f"Processing {len(data)} items")
  for i, item in enumerate(data):
      print(f"Item {i+1}: {item}")
```

---

## Ruby vs Python Comparison

### String Interpolation

| Ruby                    | Python                  |
| ----------------------- | ----------------------- |
| `"Hello #{name}"`       | `f"Hello {name}"`       |
| `"Value: #{value * 2}"` | `f"Value: {value * 2}"` |
| `"User: #{user.name}"`  | `f"User: {user.name}"`  |

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Examples**

</div>

<div markdown>

**Python Equivalent**

</div>

<div markdown>

```ruby
# Ruby string interpolation
name = "Alice"
age = 30
message = "Hello #{name}, you are #{age} years old"
# Ruby with expressions
scores = [85, 92, 78]
average = scores.sum.to_f / scores.length
message = "Average score: #{average.round(2)}"
# Ruby with method calls
user = {name: "John", email: "john@example.com"}
message = "User: #{user[:name].upcase} (#{user[:email]})"
```

</div>

<div markdown>

```python title="Python f-strings"
name = "Alice"
age = 30
message = f"Hello {name}, you are {age} years old"
# Python with expressions
scores = [85, 92, 78]
average = sum(scores) / len(scores)
message = f"Average score: {average:.2f}"
# Python with method calls
user = {'name': 'John', 'email': 'john@example.com'}
message = f"User: {user['name'].upper()} ({user['email']})"
```

</div>

</div>

### Key Differences

| Aspect           | Ruby                               | Python                                |
| ---------------- | ---------------------------------- | ------------------------------------- |
| **Syntax**       | `#{}`                              | `{}`                                  |
| **Prefix**       | None needed                        | `f` prefix required                   |
| **Expressions**  | Full Ruby expressions              | Full Python expressions               |
| **Method calls** | `#{user.name}`                     | `{user.name}`                         |
| **Conditionals** | `#{age >= 18 ? 'Adult' : 'Minor'}` | `{'Adult' if age >= 18 else 'Minor'}` |

---

## Common Patterns

### 1. Database Query Building

```python
def build_user_query(user_id, include_email=True):
  query = f"SELECT name, age"
  if include_email:
      query += f", email"
  query += " FROM users WHERE id = ?"  # placeholder - never interpolate values (SQL injection)
  return query, (user_id,)
```

```python title="Usage"
query, params = build_user_query(123, include_email=False)
print(query)  # SELECT name, age FROM users WHERE id = ?
# cursor.execute(query, params)
```

### 2. API Response Formatting

```python
def format_api_response(data, status="success"):
  return {
      "status": status,
      "message": f"Operation {status}",
      "data": data,
      "timestamp": f"{datetime.now():%Y-%m-%d %H:%M:%S}"
  }
```

```python title="Usage"
response = format_api_response({"user_id": 123})
print(response)
# {'status': 'success', 'message': 'Operation success',
#  'data': {'user_id': 123}, 'timestamp': '2024-01-15 14:30:25'}
```

### 3. File Path Construction

```python
def get_log_file_path(user_id, date):
  return f"logs/user_{user_id}/activity_{date:%Y-%m-%d}.log"
```

```python title="Usage"
path = get_log_file_path(123, datetime.now())
print(path)  # logs/user_123/activity_2024-01-15.log
```

### 4. Error Messages

```python
def validate_user(user_data):
  errors = []
  if not user_data.get('name'):
      errors.append("Name is required")
  age = user_data.get('age')
  if age is not None and (age < 0 or age > 120):
      errors.append(f"Age {age} is invalid (must be 0-120)")
  if errors:
      raise ValueError(f"Validation failed: {'; '.join(errors)}")
  return True
```

```python title="Usage"
try:
  validate_user({'age': 150})
except ValueError as e:
  print(e)  # Validation failed: Age 150 is invalid (must be 0-120)
```

### 5. Configuration Templates

```python
def generate_config_template(host, port, database):
  return f"""
[database]
host = {host}
port = {port}
database = {database}
connection_string = postgresql://{host}:{port}/{database}
[logging]
level = INFO
file = logs/app_{database}.log
"""
```

```python title="Usage"
config = generate_config_template("localhost", 5432, "myapp")
print(config)
```

### 6. HTML Generation

```python
from html import escape


def generate_user_card(user):
  user = {k: escape(str(v)) for k, v in user.items()}  # escape to prevent XSS
  return f"""
<div class="user-card">
  <h3>{user['name']}</h3>
  <p>Age: {user['age']}</p>
  <p>Email: <a href="mailto:{user['email']}">{user['email']}</a></p>
  <p>Status: <span class="status-{user['status'].lower()}">{user['status']}</span></p>
</div>
"""
```

```python title="Usage"
user = {'name': 'Alice', 'age': 30, 'email': 'alice@example.com', 'status': 'Active'}
html = generate_user_card(user)
```

---

## Summary

### Key Takeaways

1. **F-strings are the modern standard** for Python 3.6+ string formatting

2. **Most readable**: Variables referenced by name, expressions inline

3. **Most concise**: No repetition, minimal syntax overhead

4. **Most powerful**: Full Python expressions allowed in placeholders

5. **Fastest performance**: Best execution speed of all methods

6. **Best debugging support**: Built-in repr and variable debugging features

### When to Use Each Method

| Method               | When to Use                    | Example                   |
| -------------------- | ------------------------------ | ------------------------- |
| **F-strings**        | All new Python 3.6+ code       | `f"Hello {name}"`         |
| **str.format()**     | Template storage, Python < 3.6 | `"Hello {}".format(name)` |
| **% formatting**     | Legacy code maintenance only   | `"Hello %s" % name`       |
| **Template strings** | User-provided templates        | `Template("Hello $name")` |

### Migration Priority

1. **High Priority**: Convert all new code to f-strings

2. **Medium Priority**: Migrate existing str.format() usage

3. **Low Priority**: Update legacy % formatting (if maintaining old code)

**Golden Rule**: Use f-strings unless you have a specific reason not to. They make your code more readable, maintainable, and efficient!
