# Ruby vs Python: Named/Keyword Arguments

## Basic Named Arguments

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
# Ruby keyword arguments (Ruby 2.1+)
def create_user(name:, email:, age: nil, active: true)
  puts "Creating user: #{name}, #{email}, age: #{age}, active: #{active}"
end
# Call with named arguments
create_user(name: "Alice", email: "alice@example.com")
create_user(name: "Bob", email: "bob@example.com", age: 30, active: false)
# Order doesn't matter
create_user(email: "charlie@example.com", name: "Charlie", age: 25)
```

</div>

<div markdown>

```python title="Python keyword arguments"
def create_user(name, email, age=None, active=True):
  print(f"Creating user: {name}, {email}, age: {age}, active: {active}")


# Call with named arguments
create_user(name="Alice", email="alice@example.com")
create_user(name="Bob", email="bob@example.com", age=30, active=False)
# Order doesn't matter for keyword args
create_user(email="charlie@example.com", name="Charlie", age=25)
# Can mix positional and keyword arguments
create_user("David", email="david@example.com", age=28)
```

</div>

</div>

## Required vs Optional Arguments

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
# Required keyword arguments (no default value)
def process_payment(amount:, currency:, method: "credit_card")
  puts "Processing #{amount} #{currency} via #{method}"
end
# This works
process_payment(amount: 100, currency: "USD")
# This raises ArgumentError - missing required keywords
# process_payment(amount: 100)  # Error: missing keyword: :currency
```

</div>

<div markdown>

```python title="In Python, parameters without defaults are required"
def process_payment(amount, currency, method="credit_card"):
  print(f"Processing {amount} {currency} via {method}")


# This works
process_payment(amount=100, currency="USD")
process_payment(100, "USD")  # Positional also works
# This raises TypeError - missing required arguments
# process_payment(amount=100)  # Error: missing 1 required positional argument: 'currency'
```

</div>

</div>

## Keyword-Only Arguments

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
# All keyword arguments are keyword-only by default
def configure_server(host:, port:, ssl: false)
  puts "Server: #{host}:#{port}, SSL: #{ssl}"
end
# Must use keywords
configure_server(host: "localhost", port: 3000)
# This won't work - can't pass positionally
# configure_server("localhost", 3000)  # Error
```

</div>

<div markdown>

```python title="Use * to make arguments keyword-only"
def configure_server(*, host, port, ssl=False):
  print(f"Server: {host}:{port}, SSL: {ssl}")


# Must use keywords after *
configure_server(host="localhost", port=3000)


# This won't work - can't pass positionally
# configure_server("localhost", 3000)  # Error
# Alternative: mixed positional and keyword-only
def configure_database(name, *, host, port=5432, ssl=False):
  print(f"DB: {name} at {host}:{port}, SSL: {ssl}")


configure_database("mydb", host="localhost", port=3306)
```

</div>

</div>

## Positional-Only Arguments (Python 3.8+)

### Python Only Feature

```python title="Use / to make arguments positional-only"
def calculate_tax(amount, rate, /, *, include_fees=True):
  #              ↑        ↑
  #    positional-only   keyword-only
  tax = amount * rate
  if include_fees:
      tax += 5.0
  return tax


# Valid calls
calculate_tax(100, 0.08, include_fees=True)
calculate_tax(100, 0.08, include_fees=False)
# Invalid calls
# calculate_tax(amount=100, rate=0.08)  # Error: positional-only
# calculate_tax(100, 0.08, True)       # Error: keyword-only
```

## Variable Arguments (\*args, \*\*kwargs)

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
# Ruby splat operators
def flexible_method(*args, **kwargs)
  puts "Positional args: #{args}"
  puts "Keyword args: #{kwargs}"
end
flexible_method(1, 2, 3, name: "Alice", age: 30)
# Positional args: [1, 2, 3]
# Keyword args: {name: "Alice", age: 30}
# Ruby double splat for keyword arguments
def send_email(to:, **options)
  puts "Sending to: #{to}"
  puts "Options: #{options}"
end
send_email(to: "alice@example.com", subject: "Hello", priority: "high")
```

</div>

<div markdown>

```python title="Python *args and **kwargs"
def flexible_method(*args, **kwargs):
  print(f"Positional args: {args}")
  print(f"Keyword args: {kwargs}")


flexible_method(1, 2, 3, name="Alice", age=30)


# Positional args: (1, 2, 3)
# Keyword args: {'name': 'Alice', 'age': 30}
# Python **kwargs for keyword arguments
def send_email(to, **options):
  print(f"Sending to: {to}")
  print(f"Options: {options}")


send_email(to="alice@example.com", subject="Hello", priority="high")
# Can also call with positional argument
send_email("bob@example.com", subject="Hi", cc="manager@example.com")
```

</div>

</div>

## Argument Unpacking

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
# Ruby argument unpacking
def create_post(title:, content:, tags: [])
  puts "Post: #{title}"
  puts "Content: #{content[0..50]}..."
  puts "Tags: #{tags.join(', ')}"
end
# Unpack hash as keyword arguments
post_data = {
title: "Python vs Ruby",
content: "Both languages are great...",
tags: ["programming", "comparison"]
}
create_post(**post_data)  # Double splat unpacks hash as keywords
```

</div>

<div markdown>

```python title="Python argument unpacking"
def create_post(title, content, tags=None):
  if tags is None:
      tags = []
  print(f"Post: {title}")
  print(f"Content: {content[:50]}...")
  print(f"Tags: {', '.join(tags)}")


# Unpack dictionary as keyword arguments
post_data = {
  "title": "Python vs Ruby",
  "content": "Both languages are great...",
  "tags": ["programming", "comparison"]
}
create_post(**post_data)  # Double star unpacks dict as keywords
# Can also unpack lists/tuples as positional args
args = ["My Title", "My content here"]
create_post(*args, tags=["python"])  # Single star unpacks as positional
```

</div>

</div>

## Complex Function Signatures

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
# Ruby with all argument types
def complex_method(required_pos, optional_pos = "default", *args,
                required_kw:, optional_kw: "default", **kwargs)
  puts "Required positional: #{required_pos}"
  puts "Optional positional: #{optional_pos}"
  puts "Extra positional: #{args}"
  puts "Required keyword: #{required_kw}"
  puts "Optional keyword: #{optional_kw}"
  puts "Extra keywords: #{kwargs}"
end
complex_method("req", "opt", "extra1", "extra2",
            required_kw: "must_have",
            optional_kw: "changed",
            extra1: "value1", extra2: "value2")
```

</div>

<div markdown>

```python title="Python with all argument types"
def complex_method(required_pos, optional_pos="default", *args,
                required_kw, optional_kw="default", **kwargs):
  print(f"Required positional: {required_pos}")
  print(f"Optional positional: {optional_pos}")
  print(f"Extra positional: {args}")
  print(f"Required keyword: {required_kw}")
  print(f"Optional keyword: {optional_kw}")
  print(f"Extra keywords: {kwargs}")


complex_method("req", "opt", "extra1", "extra2",
            required_kw="must_have",
            optional_kw="changed",
            extra1="value1", extra2="value2")
```

</div>

</div>

## Common Patterns

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Patterns**

</div>

<div markdown>

**Python Patterns**

</div>

<div markdown>

```ruby
# Rails-style options hash (older Ruby style)
def create_user(name, options = {})
  age = options[:age] || 18
  active = options.fetch(:active, true)
  email = options[:email] || "#{name}@example.com"
  puts "User: #{name}, #{age}, #{email}, active: #{active}"
end
create_user("Alice", age: 25, email: "alice.smith@example.com")
# Modern Ruby keyword arguments
def create_user_modern(name:, age: 18, active: true, email: nil)
  email ||= "#{name.downcase}@example.com"
  puts "User: #{name}, #{age}, #{email}, active: #{active}"
end
create_user_modern(name: "Alice", age: 25, email: "alice.smith@example.com")
```

</div>

<div markdown>

```python title="Python with defaults and type hints"
def create_user(name: str, age: int = 18, active: bool = True,
             email: str | None = None) -> dict:
  if email is None:
      email = f"{name.lower()}@example.com"
  print(f"User: {name}, {age}, {email}, active: {active}")
  return {"name": name, "age": age, "email": email, "active": active}


create_user(name="Alice", age=25, email="alice.smith@example.com")


# Python with **kwargs for flexible options
def create_user_flexible(name: str, **options) -> dict:
  age = options.get("age", 18)
  active = options.get("active", True)
  email = options.get("email") or f"{name.lower()}@example.com"
  print(f"User: {name}, {age}, {email}, active: {active}")
  return {"name": name, "age": age, "email": email, "active": active}


create_user_flexible("Bob", age=30, department="Engineering", manager="Alice")
```

</div>

</div>

## Error Handling

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby**

</div>

<div markdown>

**Python**

</div>

<div markdown>

```ruby
def strict_method(name:, age:)
  puts "Name: #{name}, Age: #{age}"
end
# Missing required keyword argument
begin
  strict_method(name: "Alice")  # Missing age:
rescue ArgumentError => e
  puts "Error: #{e.message}"  # "missing keyword: :age"
end
```

</div>

<div markdown>

```python
def strict_method(*, name, age):  # keyword-only required args
  print(f"Name: {name}, Age: {age}")


# Missing required keyword argument
try:
  strict_method(name="Alice")  # Missing age
except TypeError as e:
  print(f"Error: {e}")  # "missing 1 required keyword-only argument: 'age'"
```

</div>

</div>

## Key Differences Summary

| Feature                      | Ruby                     | Python                      |
| ---------------------------- | ------------------------ | --------------------------- |
| **Keyword argument syntax**  | `name:, age: 18`         | `name, age=18`              |
| **Required keywords**        | `name:` (no default)     | `*, name` (after \*)        |
| **Mixed positional/keyword** | Less flexible            | Very flexible               |
| **Splat operators**          | `*args, **kwargs`        | `*args, **kwargs`           |
| **Keyword-only enforcement** | Automatic for `name:`    | Need `*` separator          |
| **Positional-only**          | Automatic for positional | Available with `/`          |
| **Order flexibility**        | Keywords always flexible | Mix of positional + keyword |

## Migration Tips for Ruby Developers

### Ruby → Python Mindset Shifts

1. **Syntax change**: `name:` becomes `name=`

2. **More flexible**: Can mix positional and keyword more freely

3. **Explicit keyword-only**: Need `*` to force keyword-only

4. **Type hints**: Python encourages type annotations

5. **Default mutables**: Be careful with `list`/`dict` defaults

### Common Gotcha: Mutable Defaults

```ruby
# Ruby - this is fine
def add_item(item, list: [])
  list << item
  list
end
add_item("a")  # ["a"]
add_item("b")  # ["b"] - new list each time
```

```python title="Python - this is DANGEROUS!"
def add_item(item, list=[]):  # DON'T DO THIS!
  list.append(item)
  return list


add_item("a")  # ["a"]
add_item("b")  # ["a", "b"] - same list reused!


# Correct Python approach
def add_item(item, list=None):
  if list is None:
      list = []
  list.append(item)
  return list
```

Python's named arguments are more flexible than Ruby's in some ways (mixing positional/keyword) but require more care with mutable defaults. The syntax is slightly different but the concepts are very similar!
