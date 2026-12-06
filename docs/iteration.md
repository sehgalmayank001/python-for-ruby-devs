# Iteration and Control Flow

## Prefer enumerate Over range

### The Problem with range + len()

When you need both the index and value while iterating, the naive approach uses `range(len())`:

```python
flavor_list = ['vanilla', 'chocolate', 'pecan', 'strawberry']
```

```python title="❌ Clumsy approach"
for i in range(len(flavor_list)):
  flavor = flavor_list[i]
  print(f'{i + 1}: {flavor}')
```

```text title="Output"
1: vanilla
2: chocolate
3: pecan
4: strawberry
```

**Problems with this approach:**

- Need to get length of list
- Need to index into array
- Multiple steps make it harder to read
- More verbose than necessary

### The enumerate() Solution

`enumerate()` wraps any iterator with a lazy iterator that yields pairs of (index, value):

```python title="✅ Clean approach with enumerate"
for i, flavor in enumerate(flavor_list):
  print(f'{i + 1}: {flavor}')
```

```text title="Output"
1: vanilla
2: chocolate
3: pecan
4: strawberry
```

### How enumerate() Works

```python title="Manual demonstration"
it = enumerate(flavor_list)
print(next(it))  # (0, 'vanilla')
print(next(it))  # (1, 'chocolate')
print(next(it))  # (2, 'pecan')
print(next(it))  # (3, 'strawberry')
```

### Custom Starting Index

You can specify a starting number for the index:

```python title="Start counting from 1"
for i, flavor in enumerate(flavor_list, 1):
  print(f'{i}: {flavor}')
```

```text title="Output"
1: vanilla
2: chocolate
3: pecan
4: strawberry
Start counting from 100
```

```python
for i, flavor in enumerate(flavor_list, 100):
  print(f'#{i}: {flavor}')
```

```text title="Output"
#100: vanilla
#101: chocolate
#102: pecan
#103: strawberry
```

### Advanced enumerate() Usage

```python title="With different data types"
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
# Enumerate multiple lists
for i, (name, age) in enumerate(zip(names, ages)):
  print(f'{i+1}. {name} is {age} years old')
# With dictionaries
user_data = {'name': 'Alice', 'age': 25, 'city': 'New York'}
for i, (key, value) in enumerate(user_data.items(), 1):
  print(f'{i}. {key}: {value}')
# With filtering
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i, num in enumerate(numbers):
  if num % 2 == 0:  # Only even numbers
      print(f'Even number at index {i}: {num}')
```

---

## Use zip to Process Iterators in Parallel

### The Problem with Multiple Lists

When you have related lists, iterating over them separately is inefficient:

```python
names = ['Cecilia', 'Lise', 'Marie']
counts = [len(n) for n in names]  # [7, 4, 5]
```

```python title="❌ Clumsy approach with range"
longest_name = None
max_count = 0
for i in range(len(names)):
  count = counts[i]
  if count > max_count:
      longest_name = names[i]
      max_count = count
print(longest_name)  # Cecilia
```

**Problems:**

- Indexing into arrays multiple times
- Hard to read and maintain
- Error-prone with index mismatches

### The zip() Solution

`zip()` creates a lazy iterator that yields tuples from multiple iterators:

```python title="✅ Clean approach with zip"
for name, count in zip(names, counts):
  if count > max_count:
      longest_name = name
      max_count = count
print(longest_name)  # Cecilia
```

### How zip() Works

```python title="Manual demonstration"
zipped = zip(names, counts)
print(next(zipped))  # ('Cecilia', 7)
print(next(zipped))  # ('Lise', 4)
print(next(zipped))  # ('Marie', 5)
```

### Multiple Iterators

```python title="Three or more iterators"
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
cities = ['New York', 'London', 'Paris']
for name, age, city in zip(names, ages, cities):
  print(f'{name} is {age} years old from {city}')
```

```text title="Output"
Alice is 25 years old from New York
Bob is 30 years old from London
Charlie is 35 years old from Paris
```

### zip() with Different Lengths

**Important**: `zip()` stops when the shortest iterator is exhausted:

```python
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30]  # Shorter list
# zip() truncates to shortest length
for name, age in zip(names, ages):
  print(f'{name}: {age}')
```

```text title="Output"
Alice: 25
Bob: 30
Charlie is ignored!
```

### zip_longest() for Unequal Lengths

Use `itertools.zip_longest()` when you want to handle unequal lengths:

```python
from itertools import zip_longest
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30]  # Shorter list
# zip_longest() fills missing values with None
for name, age in zip_longest(names, ages):
  print(f'{name}: {age}')
```

```text title="Output"
Alice: 25
Bob: 30
Charlie: None
Custom fill value
```

```python
for name, age in zip_longest(names, ages, fillvalue='Unknown'):
  print(f'{name}: {age}')
```

```text title="Output"
Alice: 25
Bob: 30
Charlie: Unknown
```

### Practical zip() Examples

```python title="Building dictionaries"
keys = ['name', 'age', 'city']
values = ['Alice', 25, 'New York']
user_dict = dict(zip(keys, values))
print(user_dict)  # {'name': 'Alice', 'age': 25, 'city': 'New York'}
# Transposing data
rows = [
  ['Alice', 25, 'New York'],
  ['Bob', 30, 'London'],
  ['Charlie', 35, 'Paris']
]
# Transpose: rows become columns
columns = list(zip(*rows))
print(columns)
# [('Alice', 'Bob', 'Charlie'), (25, 30, 35), ('New York', 'London', 'Paris')]
# Comparing corresponding elements
scores1 = [85, 92, 78, 96]
scores2 = [82, 90, 80, 95]
improvements = []
for s1, s2 in zip(scores1, scores2):
  improvement = s1 - s2
  improvements.append(improvement)
print(improvements)  # [3, 2, -2, 1]
```

---

## Avoid else Blocks After Loops

### The Confusing Loop else

Python has a unique feature: `else` blocks after loops that run when the loop completes normally (without `break`):

```python title="Basic loop else"
for i in range(3):
  print('Loop', i)
else:
  print('Else block!')
```

```text title="Output"
Loop 0
Loop 1
Loop 2
Else block!
```

### When else Doesn't Run

The `else` block is skipped if the loop encounters a `break`:

```python
for i in range(3):
  print('Loop', i)
  if i == 1:
      break
else:
  print('Else block!')
```

```text title="Output"
Loop 0
Loop 1
(Else block is skipped!)
```

### Empty Sequences

The `else` block runs even for empty sequences:

```python
for x in []:
  print('Never runs')
else:
  print('For Else block!')
```

```text title="Output"
For Else block!
```

### The Coprime Example

Here's the classic example that demonstrates loop else:

```python
def coprime_with_else(a, b):
  """Check if numbers are coprime using loop else."""
  for i in range(2, min(a, b) + 1):
      print('Testing', i)
      if a % i == 0 and b % i == 0:
          print('Not coprime')
          break
  else:
      print('Coprime')
```

```python title="Usage"
coprime_with_else(4, 9)
```

```text title="Output"
Testing 2
Testing 3
Testing 4
Coprime
```

### Better Alternatives

**Option 1: Early Return**

```python
def coprime_early_return(a, b):
  """Check if numbers are coprime with early return."""
  for i in range(2, min(a, b) + 1):
      if a % i == 0 and b % i == 0:
          return False
  return True
```

```python title="Usage"
print(coprime_early_return(4, 9))   # True
print(coprime_early_return(3, 6))   # False
```

**Option 2: Result Variable**

```python
def coprime_result_var(a, b):
  """Check if numbers are coprime with result variable."""
  is_coprime = True
  for i in range(2, min(a, b) + 1):
      if a % i == 0 and b % i == 0:
          is_coprime = False
          break
  return is_coprime
```

```python title="Usage"
print(coprime_result_var(4, 9))   # True
print(coprime_result_var(3, 6))   # False
```

### Why Avoid Loop else

1. **Counterintuitive**: Most developers expect `else` to mean "if loop didn't run"

2. **Confusing**: The behavior is opposite of what the name suggests

3. **Rarely needed**: Better alternatives exist for most use cases

4. **Hard to maintain**: Code becomes harder to understand and debug

---

## Assignment Expressions (Walrus Operator)

### Introduction to :=

The walrus operator (`:=`) assigns and evaluates in a single expression:

```python title="Normal assignment"
a = 5
print(a)  # 5
# Assignment expression
print(a := 5)  # 5 (assigns 5 to a AND returns 5)
```

### Basic Usage

**Before (repetitive):**

```python
fresh_fruit = {'apple': 10, 'banana': 8, 'lemon': 5}
# Repetitive pattern
count = fresh_fruit.get('lemon', 0)
if count:
  make_lemonade(count)
else:
  out_of_stock()
```

**After (with walrus):**

```python title="Cleaner with walrus operator"
if count := fresh_fruit.get('lemon', 0):
  make_lemonade(count)
else:
  out_of_stock()
```

### Comparison with Assignment

```python title="Before: separate assignment and comparison"
count = fresh_fruit.get('apple', 0)
if count >= 4:
  make_cider(count)
else:
  out_of_stock()
# After: assignment and comparison in one line
if (count := fresh_fruit.get('apple', 0)) >= 4:
  make_cider(count)
else:
  out_of_stock()
```

**Note**: Parentheses are required when the assignment expression is part of a larger expression.

### Complex Examples

**Multiple Conditions:**

```python title="Before: nested if statements"
count = fresh_fruit.get('banana', 0)
if count >= 2:
  pieces = slice_bananas(count)
  to_enjoy = make_smoothies(pieces)
else:
  count = fresh_fruit.get('apple', 0)
  if count >= 4:
      to_enjoy = make_cider(count)
  else:
      count = fresh_fruit.get('lemon', 0)
      if count:
          to_enjoy = make_lemonade(count)
      else:
          to_enjoy = 'Nothing'
# After: clean with walrus operator
if (count := fresh_fruit.get('banana', 0)) >= 2:
  pieces = slice_bananas(count)
  to_enjoy = make_smoothies(pieces)
elif (count := fresh_fruit.get('apple', 0)) >= 4:
  to_enjoy = make_cider(count)
elif count := fresh_fruit.get('lemon', 0):
  to_enjoy = make_lemonade(count)
else:
  to_enjoy = 'Nothing'
```

**Loop and a Half Pattern:**

```python title="Before: repetitive pick_fruit() calls"
bottles = []
fresh_fruit = pick_fruit()
while fresh_fruit:
  for fruit, count in fresh_fruit.items():
      batch = make_juice(fruit, count)
      bottles.extend(batch)
  fresh_fruit = pick_fruit()
# After: clean with walrus operator
bottles = []
while fresh_fruit := pick_fruit():
  for fruit, count in fresh_fruit.items():
      batch = make_juice(fruit, count)
      bottles.extend(batch)
```

### In Comprehensions

```python title="Before: separate assignment"
numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
  square = num ** 2
  if square > 10:
      squares.append(square)
# After: walrus in comprehension
squares = [square for num in numbers if (square := num ** 2) > 10]
```

### Common Patterns

**File Reading:**

```python title="Read file line by line"
with open('data.txt') as f:
  while line := f.readline():
      process_line(line)
```

**User Input:**

```python title="Get user input until empty"
responses = []
while response := input("Enter a value (or empty to quit): "):
  responses.append(response)
```

**API Calls:**

```python title="Process API responses"
while data := fetch_next_page():
  process_data(data)
```

---

## Ruby vs Python Comparison

### Iteration Patterns

| Ruby                                        | Python                               |
| ------------------------------------------- | ------------------------------------ |
| `array.each_with_index \|item, i\|`         | `for i, item in enumerate(array)`    |
| `array.each \|item\|`                       | `for item in array`                  |
| `array.zip(other_array)`                    | `zip(array, other_array)`            |
| `array.each.with_index(1) \|item, i\| { ... }` | `for i, item in enumerate(array, 1)` |

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Examples**

</div>

<div markdown>

**Python Equivalent**

</div>

<div markdown>

```ruby
# Ruby enumeration
flavors = ['vanilla', 'chocolate', 'pecan']
# With index
flavors.each_with_index do |flavor, i|
  puts "#{i + 1}: #{flavor}"
end
# Parallel iteration
names = ['Alice', 'Bob']
ages = [25, 30]
names.zip(ages).each do |name, age|
  puts "#{name} is #{age} years old"
end
# Ruby doesn't have loop else blocks
# Ruby assignment is already an expression: while (line = gets)
```

</div>

<div markdown>

```python title="Python enumeration"
flavors = ['vanilla', 'chocolate', 'pecan']
# With index
for i, flavor in enumerate(flavors, 1):
  print(f"{i}: {flavor}")
# Parallel iteration
names = ['Alice', 'Bob']
ages = [25, 30]
for name, age in zip(names, ages):
  print(f"{name} is {age} years old")
# Python has loop else (but avoid it)
# Python has assignment expressions (:=)
```

</div>

</div>

### Key Differences

| Feature                    | Ruby                | Python                     |
| -------------------------- | ------------------- | -------------------------- |
| **Index iteration**        | `each_with_index`   | `enumerate()`              |
| **Parallel iteration**     | `zip` method        | `zip()` function           |
| **Loop else**              | Not available       | Available (but avoid)      |
| **Assignment expressions** | Always (`=` is an expression) | Full support (Python 3.8+) |
| **Lazy evaluation**        | Enumerators         | Generators                 |

---

## Best Practices

### 1. Use enumerate() for Index + Value

```python title="✅ Good - enumerate"
for i, item in enumerate(items):
  print(f"Item {i}: {item}")
```

```python title="❌ Avoid - range + len"
for i in range(len(items)):
  print(f"Item {i}: {items[i]}")
```

### 2. Use zip() for Parallel Iteration

```python title="✅ Good - zip"
for name, age in zip(names, ages):
  print(f"{name} is {age}")
```

```python title="❌ Avoid - range + indexing"
for i in range(len(names)):
  print(f"{names[i]} is {ages[i]}")
```

### 3. Avoid Loop else Blocks

```python title="✅ Good - early return"
def find_item(items, target):
  for item in items:
      if item == target:
          return True
  return False
```

```python title="❌ Avoid - loop else"
def find_item_with_else(items, target):
  for item in items:
      if item == target:
          return True
  else:
      return False
```

### 4. Use Assignment Expressions Sparingly

```python title="✅ Good - clear and concise"
if (count := get_count()) > 0:
  process_items(count)
```

```python title="❌ Avoid - overuse"
# Don't use walrus operator just to save one line
# if it makes code less readable
```

### 5. Handle Unequal Lengths with zip_longest()

```python title="✅ Good - explicit about handling unequal lengths"
from itertools import zip_longest
for name, age in zip_longest(names, ages, fillvalue='Unknown'):
  print(f"{name}: {age}")
# ⚠️ Be careful - zip() truncates silently
for name, age in zip(names, ages):  # May lose data
  print(f"{name}: {age}")
```

---

## Common Patterns

### 1. Building Indexed Lists

```python title="Create numbered list"
items = ['apple', 'banana', 'orange']
numbered_items = [f"{i+1}. {item}" for i, item in enumerate(items)]
print(numbered_items)
# ['1. apple', '2. banana', '3. orange']
```

### 2. Finding Maximum with Index

```python title="Find maximum value and its index"
numbers = [3, 7, 2, 9, 1]
max_index, max_value = max(enumerate(numbers), key=lambda x: x[1])
print(f"Maximum {max_value} at index {max_index}")
```

### 3. Dictionary from Parallel Lists

```python title="Create dictionary from parallel lists"
keys = ['name', 'age', 'city']
values = ['Alice', 25, 'New York']
user_dict = dict(zip(keys, values))
print(user_dict)
# {'name': 'Alice', 'age': 25, 'city': 'New York'}
```

### 4. Processing in Batches

```python title="Process items in batches"
def process_batches(items, batch_size=3):
  for i in range(0, len(items), batch_size):
      batch = items[i:i + batch_size]
      yield i // batch_size, batch
```

```python title="Usage"
items = ['a', 'b', 'c', 'd', 'e', 'f']
for batch_num, batch in process_batches(items, 2):
  print(f"Batch {batch_num}: {batch}")
```

### 5. Conditional Processing

```python title="Process items conditionally"
def process_conditionally(items):
  results = []
  for i, item in enumerate(items):
      if item > 0:
          result = process_item(item)
          results.append((i, result))
  return results


# With walrus operator
def process_conditionally_walrus(items):
  return [(i, result) for i, item in enumerate(items)
          if (result := process_item(item)) is not None]
```

### 6. File Processing with Line Numbers

```python title="Process file with line numbers"
def process_file_with_lines(filename):
  with open(filename) as f:
      for line_num, line in enumerate(f, 1):
          if line.strip():  # Skip empty lines
              process_line(line_num, line.strip())
```

### 7. API Response Processing

```python title="Process paginated API responses"
def fetch_all_pages():
  page = 1
  while data := fetch_page(page):
      for item in data['items']:
          yield item
      page += 1
```

```python title="Usage"
for item in fetch_all_pages():
  process_item(item)
```

---

## Summary

### Key Takeaways

1. ****Use **`**enumerate()**`** instead of `range(len())` for index + value iteration

2. ****Use **`**zip()**`** for parallel iteration over multiple sequences

3. **Avoid loop **`**else**`** blocks** - they're confusing and rarely needed

4. **Use assignment expressions (**`**:=**`**)** to reduce repetition and improve readability

5. **Handle unequal lengths** with `zip_longest()` when needed

### When to Use Each

| Pattern                    | When to Use        | Example                                     |
| -------------------------- | ------------------ | ------------------------------------------- |
| **enumerate()**            | Need index + value | `for i, item in enumerate(items)`           |
| **zip()**                  | Parallel iteration | `for name, age in zip(names, ages)`         |
| **zip_longest()**          | Unequal lengths    | `zip_longest(list1, list2, fillvalue=None)` |
| **Assignment expressions** | Reduce repetition  | `if (count := get_count()) > 0:`            |
| **Loop else**              | Avoid entirely     | Use early return or result variables        |

### Migration from Ruby

| Ruby Pattern            | Python Equivalent             |
| ----------------------- | ----------------------------- |
| `array.each_with_index` | `enumerate(array)`            |
| `array.zip(other)`      | `zip(array, other)`           |
| `array.each`            | `for item in array`           |
| `while (line = gets)`   | `:=` (assignment expressions) |

**Golden Rule**: Use the most readable and Pythonic approach. `enumerate()` and `zip()` make your code cleaner and more maintainable!
