# String Mutability

## Key Difference Overview

### The Fundamental Difference

| Aspect                    | Ruby                                  | Python               |
| ------------------------- | ------------------------------------- | -------------------- |
| **String Mutability**     | Mutable by default                    | Always immutable     |
| **In-place Modification** | ✅ Supported                          | ❌ Not possible      |
| **Object Identity**       | Can preserve                          | Always changes       |
| **Method Variants**       | Destructive (`!`) and non-destructive | Only non-destructive |

---

## String Mutability Comparison

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Strings are Mutable**

</div>

<div markdown>

**Python: Strings are Immutable**

</div>

<div markdown>

```ruby
# Ruby - strings can be modified in place
str = "hello"
puts str.object_id     # 70368527277400
# Modify the same string object
str[0] = "H"          # Modify in place
puts str              # "Hello"
puts str.object_id    # 70368527277400 (same object!)
# In-place methods (ending with !)
str.upcase!           # Modify original string
puts str              # "HELLO"
puts str.object_id    # 70368527277400 (still same object)
# Append in place
str << " WORLD"       # Modify original
puts str              # "HELLO WORLD"
puts str.object_id    # 70368527277400 (still same)
# Check if string is mutable
puts str.frozen?      # false (mutable by default)
```

</div>

<div markdown>

```python title="Python - strings cannot be modified in place"
string = "hello"
print(id(string))     # 140712234567856
# This would cause an error:
# string[0] = "H"     # TypeError: 'str' object does not support item assignment
# Must create new string objects
string = string.upper()  # Creates new string
print(string)            # "HELLO"
print(id(string))        # 140712234568912 (different object!)
# All operations return new strings
new_string = string + " WORLD"  # New object
print(new_string)               # "HELLO WORLD"
print(id(new_string))           # 140712234569968 (another new object)
# Strings are always immutable
print(hasattr(string, '__setitem__'))  # False (no item assignment)
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Character and Substring Modification

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Direct Character Assignment**

</div>

<div markdown>

**Python: String Reconstruction Required**

</div>

<div markdown>

```ruby
# Ruby - modify characters directly
str = "hello world"
str[0] = "H"          # Changes 'h' to 'H'
puts str              # "Hello world"
# Multiple character replacement
str[0..4] = "GOODBYE" # Replace "Hello" with "GOODBYE"
puts str              # "GOODBYE world"
# Range replacement
str[8..12] = "RUBY"   # Replace "world" with "RUBY"
puts str              # "GOODBYE RUBY"
# Insert characters
str.insert(7, " TO")  # Insert at position 7
puts str              # "GOODBYE TO RUBY"
# Delete characters
str[7..9] = ""        # Delete " TO"
puts str              # "GOODBYE RUBY"
```

</div>

<div markdown>

```python title="Python - must create new strings"
string = "hello world"
# string[0] = "H"     # ERROR!
# Character replacement - reconstruct string
string = "H" + string[1:]     # "Hello world"
# Multiple character replacement
string = "GOODBYE" + string[5:]  # "GOODBYE world"
# Substring replacement using slicing
string = string[:8] + "PYTHON"  # "GOODBYE PYTHON"
# Using replace method (more readable)
string = string.replace("GOODBYE", "HELLO")  # "HELLO PYTHON"


# Insert characters (reconstruct)
def insert_string(original, index, text):
  return original[:index] + text + original[index:]


string = insert_string(string, 5, " DEAR")  # "HELLO DEAR PYTHON"


# Remove characters
def remove_substring(original, start, end):
  return original[:start] + original[end:]


string = remove_substring(string, 5, 10)  # "HELLO PYTHON"
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## String Building Patterns

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Efficient In-place Building**

</div>

<div markdown>

**Python: Join-based Building**

</div>

<div markdown>

```ruby
# Ruby - efficient in-place building with <<
def build_html_efficient(items)
  html = "<ul>"
  items.each do |item|
    html << "<li>#{item}</li>"  # Appends to same string object
  end
  html << "</ul>"
  html
end

# Ruby - less efficient (creates new objects)
def build_html_inefficient(items)
  html = "<ul>"
  items.each do |item|
    html = html + "<li>#{item}</li>"  # Creates new string each time
  end
  html = html + "</ul>"
  html
end
# Performance test
items = (1..1000).map { |i| "Item #{i}" }
# Efficient version
start_time = Time.now
result1 = build_html_efficient(items)
time1 = Time.now - start_time
# Inefficient version
start_time = Time.now
result2 = build_html_inefficient(items)
time2 = Time.now - start_time
puts "Efficient: #{time1}s, Inefficient: #{time2}s"
```

</div>

<div markdown>

```python
import time


def build_html_efficient(items):
  """Python - efficient using join"""
  parts = ["<ul>"]
  for item in items:
      parts.append(f"<li>{item}</li>")
  parts.append("</ul>")
  return "".join(parts)


def build_html_inefficient(items):
  """Python - inefficient string concatenation"""
  html = "<ul>"
  for item in items:
      html += f"<li>{item}</li>"  # Creates new string each time!
  html += "</ul>"
  return html


def build_html_comprehension(items):
  """Python - efficient using comprehension"""
  li_tags = (f"<li>{item}</li>" for item in items)
  return "<ul>" + "".join(li_tags) + "</ul>"


def build_html_format(items):
  """Python - using format method"""
  li_tags = "".join(f"<li>{item}</li>" for item in items)
  return f"<ul>{li_tags}</ul>"


# Performance test
items = [f"Item {i}" for i in range(1, 1001)]
# Test efficient method
start_time = time.time()
result1 = build_html_efficient(items)
time1 = time.time() - start_time
# Test inefficient method
start_time = time.time()
result2 = build_html_inefficient(items)
time2 = time.time() - start_time
print(f"Efficient: {time1:.4f}s, Inefficient: {time2:.4f}s")
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Method Behavior Differences

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Destructive vs Non-destructive Methods**

</div>

<div markdown>

**Python: All Methods Return New Objects**

</div>

<div markdown>

```ruby
# Ruby method patterns
str = "  hello world  "
# Non-destructive methods (return new string)
new_str = str.upcase    # Returns "  HELLO WORLD  "
puts str                # "  hello world  " (unchanged)
new_str = str.strip     # Returns "hello world"
puts str                # "  hello world  " (unchanged)
# Destructive methods (modify original, indicated by !)
str.upcase!             # Modifies str in place
puts str                # "  HELLO WORLD  "
str.strip!              # Modifies str in place
puts str                # "HELLO WORLD"
str.downcase!           # Modifies str in place
puts str                # "hello world"
# Other destructive methods
str.gsub!("world", "ruby")   # In-place substitution
puts str                     # "hello ruby"
str.reverse!            # In-place reverse
puts str                # "ybur olleh"
# Check method availability
puts str.respond_to?(:upcase!)  # true
puts str.respond_to?(:strip!)   # true
```

</div>

<div markdown>

```python title="Python - all methods return new strings"
string = "  hello world  "
original_id = id(string)
# All methods return new strings, original unchanged
new_string = string.upper()     # Returns "  HELLO WORLD  "
print(f"Original: '{string}'")  # "  hello world  "
print(f"Same object: {id(string) == original_id}")  # True
new_string = string.strip()     # Returns "hello world"
print(f"Original: '{string}'")  # "  hello world  " (still unchanged)
# Must reassign to "modify"
string = string.upper()         # Reassign to new object
print(f"After upper(): '{string}'")  # "  HELLO WORLD  "
print(f"Same object: {id(string) == original_id}")  # False
string = string.strip()         # Reassign to new object
print(f"After strip(): '{string}'")  # "HELLO WORLD"
string = string.lower()         # Reassign to new object
print(f"After lower(): '{string}'")  # "hello world"
# Method chaining (each creates new object)
result = "  hello world  ".strip().upper().replace("WORLD", "PYTHON")
print(result)  # "HELLO PYTHON"
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Performance Implications

### String Building Benchmarks

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Performance Patterns**

</div>

<div markdown>

**Python Performance Patterns**

</div>

<div markdown>

```ruby
require 'benchmark'
n = 10000
iterations = 5
# Test different string building approaches
Benchmark.bm(20) do |x|
  x.report("<< operator:") do
    iterations.times do
      str = ""
      n.times { |i| str << "item#{i}" }
    end
  end
  x.report("+ operator:") do
    iterations.times do
      str = ""
      n.times { |i| str = str + "item#{i}" }
    end
  end
  x.report("interpolation:") do
    iterations.times do
      str = ""
      n.times { |i| str << "item#{i}" }
    end
  end
  x.report("array join:") do
    iterations.times do
      arr = []
      n.times { |i| arr << "item#{i}" }
      str = arr.join
    end
  end
end
```

</div>

<div markdown>

```python
import timeit
import sys
from io import StringIO
n = 10000
iterations = 5


def test_concatenation():
  """Inefficient string concatenation"""
  string = ""
  for i in range(n):
      string += f"item{i}"
  return string


def test_join():
  """Efficient join method"""
  parts = []
  for i in range(n):
      parts.append(f"item{i}")
  return "".join(parts)


def test_comprehension():
  """List comprehension with join"""
  return "".join(f"item{i}" for i in range(n))


def test_stringio():
  """StringIO buffer approach"""
  buffer = StringIO()
  for i in range(n):
      buffer.write(f"item{i}")
  return buffer.getvalue()


# Benchmark tests
print("String Building Performance:")
print(f"Concatenation: {timeit.timeit(test_concatenation, number=iterations):.4f}s")
print(f"Join method:   {timeit.timeit(test_join, number=iterations):.4f}s")
print(f"Comprehension: {timeit.timeit(test_comprehension, number=iterations):.4f}s")
print(f"StringIO:      {timeit.timeit(test_stringio, number=iterations):.4f}s")
```

</div>

</div>

### Memory Usage Analysis

```ruby
# Ruby - memory usage with mutability
def analyze_memory_ruby
  str = "hello"
  puts "Initial: #{str.object_id}"
  str << " world"         # Same object
  puts "After <<: #{str.object_id}"
  str.upcase!            # Same object
  puts "After upcase!: #{str.object_id}"
  str = str + " again"   # New object (+ creates new)
  puts "After +: #{str.object_id}"
end
```

```python title="Python - memory usage with immutability"
def analyze_memory_python():
  import sys
  string = "hello"
  print(f"Initial: {id(string)}, size: {sys.getsizeof(string)}")
  string = string + " world"    # New object
  print(f"After +: {id(string)}, size: {sys.getsizeof(string)}")
  string = string.upper()       # New object
  print(f"After upper(): {id(string)}, size: {sys.getsizeof(string)}")
  # Multiple operations = multiple objects
  temp1 = string.lower()
  temp2 = temp1.strip()
  temp3 = temp2.replace("world", "python")
  print(f"Final: {id(temp3)}, size: {sys.getsizeof(temp3)}")
```

---

## Memory Usage Patterns

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Memory Characteristics**

</div>

<div markdown>

**Python Memory Characteristics**

</div>

<div markdown>

```ruby
# Ruby - object reuse with mutability
class StringMemoryTracker
  def initialize
    @objects = {}
  end

  def track(label, str)
    @objects[label] = str.object_id
    puts "#{label}: #{str} (ID: #{str.object_id})"
  end

  def same_object?(label1, label2)
    @objects[label1] == @objects[label2]
  end
end
# Usage example
tracker = StringMemoryTracker.new
str = "hello"
tracker.track("original", str)
str << " world"
tracker.track("after_append", str)
str.upcase!
tracker.track("after_upcase", str)
puts "Same object after append: #{tracker.same_object?('original', 'after_append')}"
puts "Same object after upcase: #{tracker.same_object?('original', 'after_upcase')}"
```

</div>

<div markdown>

```python title="Python - new objects for each operation"
class StringMemoryTracker:
  def __init__(self):
      self.objects = {}

  def track(self, label, string):
      self.objects[label] = id(string)
      print(f"{label}: {string} (ID: {id(string)})")

  def same_object(self, label1, label2):
      return self.objects[label1] == self.objects[label2]
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage example"
tracker = StringMemoryTracker()
string = "hello"
tracker.track("original", string)
string = string + " world"
tracker.track("after_concat", string)
string = string.upper()
tracker.track("after_upper", string)
print(f"Same object after concat: {tracker.same_object('original', 'after_concat')}")
print(f"Same object after upper: {tracker.same_object('original', 'after_upper')}")
# String interning in Python
a = "hello"
b = "hello"
print(f"String interning: {a is b}")  # True for small strings
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Best Practices

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby String Best Practices**

</div>

<div markdown>

**Python String Best Practices**

</div>

<div markdown>

```ruby
# 1. Use in-place modification for performance
def process_text_efficient(text)
  text = text.dup  # Create copy if you don't want to modify original
  text.strip!           # Modify in place
  text.downcase!        # Modify in place
  text.gsub!(/\s+/, ' ') # Normalize whitespace in place
  text
end

# 2. Use << for string building
def build_csv_efficient(data)
  csv = ""
  data.each_with_index do |row, index|
    csv << row.join(',')
    csv << "\n" unless index == data.length - 1
  end
  csv
end

# 3. Use string interpolation over concatenation
def format_user_efficient(user)
  "#{user.name} (#{user.email}) - #{user.role}"  # Efficient
end

def format_user_inefficient(user)
  user.name + " (" + user.email + ") - " + user.role  # Less efficient
end
# 4. Consider frozen strings for immutability when needed
CONSTANT_MESSAGE = "This cannot be changed".freeze
def safe_operation(message)
  # message.upcase!  # Would raise FrozenError if message is frozen
  message.upcase     # Safe - returns new string
end

# 5. Use destructive methods judiciously
def clean_input!(input)
  input.strip!      # Modify caller's string
  input.downcase!   # Modify caller's string
  input.gsub!(/[^a-z0-9]/, '')  # Remove non-alphanumeric
  input
end
# Make intent clear with method naming (! indicates mutation)
```

</div>

<div markdown>

```python title="1. Use join() for string building"
def build_csv_efficient(data):
  """Efficient CSV building"""
  return '\n'.join(','.join(row) for row in data)


def build_html_efficient(items):
  """Efficient HTML building"""
  li_elements = (f"<li>{item}</li>" for item in items)
  return f"<ul>{''.join(li_elements)}</ul>"


# 2. Use f-strings for formatting (Python 3.6+)
def format_user_modern(user):
  return f"{user.name} ({user.email}) - {user.role}"


def format_user_legacy(user):
  return "{} ({}) - {}".format(user.name, user.email, user.role)


# 3. Chain operations efficiently
def process_text_efficient(text):
  """Chain operations in single expression"""
  return ' '.join(text.strip().lower().split())


def process_text_step_by_step(text):
  """Step by step processing"""
  text = text.strip()
  text = text.lower()
  words = text.split()
  return ' '.join(words)


# 4. Use string methods appropriately
def clean_filename(filename):
  """Clean filename for filesystem safety"""
  import re
  # Chain operations efficiently
  cleaned = filename.strip().lower()
  cleaned = re.sub(r'[^\w\s-]', '', cleaned)
  cleaned = re.sub(r'[-\s]+', '-', cleaned)
  return cleaned.strip('-')


# 5. Use StringIO for complex string building
from io import StringIO


def build_report(data):
  """Build complex report using StringIO"""
  output = StringIO()
  output.write("Report Header\n")
  output.write("=" * 50 + "\n\n")
  for section, items in data.items():
      output.write(f"Section: {section}\n")
      output.write("-" * 20 + "\n")
      for item in items:
          output.write(f"  • {item}\n")
      output.write("\n")
  return output.getvalue()


# 6. Handle encoding properly
def safe_string_operations(text, encoding='utf-8'):
  """Handle string operations with encoding awareness"""
  if isinstance(text, bytes):
      text = text.decode(encoding)
  # Process as string
  processed = text.strip().title()
  return processed
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## When Mutability Matters

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: When Mutability is Advantageous**

</div>

<div markdown>

**Python: When Immutability is Advantageous**

</div>

<div markdown>

```ruby
# 1. Performance-critical string building
def generate_large_text(size)
  text = ""
  size.times do |i|
    text << "Line #{i}: This is some content for line #{i}\n"
  end
  text
end

# 2. In-place data cleaning
def sanitize_input!(user_input)
  user_input.strip!               # Remove whitespace
  user_input.downcase!            # Normalize case
  user_input.gsub!(/[^\w\s]/, '') # Remove special characters
  user_input.squeeze!(' ')        # Normalize multiple spaces
  user_input
end

# 3. Memory-constrained environments
def process_large_file(filename)
  content = File.read(filename)  # Large string
  # Process in place to avoid copying
  content.gsub!(/\r\n/, "\n")    # Normalize line endings
  content.gsub!(/\t/, "    ")    # Replace tabs with spaces
  content.strip!                 # Remove surrounding whitespace
  content
end

# 4. API design with clear mutation intent
class StringBuilder
  def initialize
    @buffer = ""
  end

  def append!(text)
    @buffer << text
    self  # Return self for chaining
  end

  def prepend!(text)
    @buffer.prepend(text)
    self
  end

  def clear!
    @buffer.clear
    self
  end

  def to_s
    @buffer
  end
end
# Usage
builder = StringBuilder.new
builder.append!("Hello")
     .append!(" ")
     .append!("World")
puts builder.to_s  # "Hello World"
```

</div>

<div markdown>

```python title="1. Thread safety"
import threading
import time
# Shared string data
SHARED_CONFIG = "production:database:localhost:5432"


def worker_thread(worker_id):
  """Worker thread that reads shared config"""
  # Safe to read - string is immutable
  config_parts = SHARED_CONFIG.split(":")
  print(f"Worker {worker_id}: {config_parts}")
  # Any "modification" creates new string
  local_config = SHARED_CONFIG.replace("localhost", f"worker-{worker_id}")
  print(f"Worker {worker_id} local: {local_config}")


# Start multiple threads - no synchronization needed
threads = []
for i in range(3):
  t = threading.Thread(target=worker_thread, args=(i,))
  threads.append(t)
  t.start()
for t in threads:
  t.join()


# 2. Functional programming patterns
def process_pipeline(text):
  """Functional pipeline processing"""
  return (text
          .strip()
          .lower()
          .replace(" ", "_")
          .replace("-", "_"))


# 3. Safe dictionary keys
def create_cache():
  """Strings as dictionary keys are safe"""
  cache = {}
  key = "user:123:profile"  # Immutable key
  cache[key] = {"name": "Alice", "email": "alice@example.com"}
  # Key cannot be accidentally modified
  return cache


# 4. Template and configuration safety
CONFIG_TEMPLATE = "database://{user}:{password}@{host}:{port}/{database}"


def generate_config(params):
  """Template remains unchanged"""
  # Template is immutable - safe to reuse
  return CONFIG_TEMPLATE.format(**params)


# Multiple uses of template
db_config = generate_config({
  'user': 'admin', 'password': 'secret',
  'host': 'localhost', 'port': 5432, 'database': 'myapp'
})
test_config = generate_config({
  'user': 'test', 'password': 'test',
  'host': 'testdb', 'port': 5432, 'database': 'test_myapp'
})


# 5. Debugging and logging
def audit_string_operations(original_text):
  """Track string transformations for debugging"""
  operations = []
  # Each operation creates new string - easy to track
  step1 = original_text.strip()
  operations.append(f"strip: '{original_text}' -> '{step1}'")
  step2 = step1.upper()
  operations.append(f"upper: '{step1}' -> '{step2}'")
  step3 = step2.replace(" ", "_")
  operations.append(f"replace: '{step2}' -> '{step3}'")
  return step3, operations


result, log = audit_string_operations("  hello world  ")
print("Final result:", result)
for operation in log:
  print("  ", operation)
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Common Pitfalls and Solutions

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Pitfalls**

</div>

<div markdown>

**Python Pitfalls**

</div>

<div markdown>

```ruby
# Pitfall 1: Unexpected mutation
def display_user_info(name)
  name.upcase!  # Modifies caller's string!
  puts "User: #{name}"
end
user_name = "alice"
display_user_info(user_name)
puts user_name  # "ALICE" - oops, was modified!
# Solution: Use non-destructive methods or duplicate
def display_user_info_safe(name)
  display_name = name.upcase  # Non-destructive
  puts "User: #{display_name}"
end

def display_user_info_explicit(name)
  name = name.dup  # Explicit copy
  name.upcase!     # Safe to mutate copy
  puts "User: #{name}"
end
# Pitfall 2: Modifying frozen strings
GREETING = "Hello".freeze
def process_constant
  GREETING << " World"  # FrozenError!
end

# Solution: Check if frozen or use non-destructive methods
def process_constant_safe
  if GREETING.frozen?
    result = GREETING + " World"  # Non-destructive
  else
    GREETING << " World"  # Destructive if not frozen
  end
end
# Pitfall 3: Assuming all methods have destructive variants
str = "hello"
# str.upcase!    # Works
# str.reverse!   # Works
# str.length!    # NoMethodError - length! doesn't exist
# Solution: Check method existence or use non-destructive
if str.respond_to?(:upcase!)
  str.upcase!
else
  str = str.upcase
end
```

</div>

<div markdown>

```python title="Pitfall 1: Expecting mutability"
def modify_string(s):
  # s[0] = 'X'  # TypeError!
  return 'X' + s[1:]  # Must return new string


# Pitfall 2: Inefficient string concatenation
def build_string_wrong(items):
  result = ""
  for item in items:
      result += str(item)  # Creates new string each time
  return result


# Solution: Use join
def build_string_right(items):
  return "".join(str(item) for item in items)


# Pitfall 3: Not understanding string interning
a = "hello"
b = "hello"
print(a is b)        # True (interned)
c = "hello world"
d = "hello world"
print(c is d)        # True in a script, False in the REPL (implementation detail)
# Solution: Use == for value comparison, is only for identity
print(c == d)        # True (same value)


# Pitfall 4: Encoding issues
def process_text_unsafe(text):
  # Assuming text is always string
  return text.upper().strip()


# Solution: Handle different input types
def process_text_safe(text):
  if isinstance(text, bytes):
      text = text.decode('utf-8')
  elif not isinstance(text, str):
      text = str(text)
  return text.upper().strip()


# Pitfall 5: Memory issues with large string operations
def process_large_text_wrong(text):
  # Multiple intermediate strings created
  text = text.strip()
  text = text.lower()
  text = text.replace('\t', '    ')
  text = text.replace('\r\n', '\n')
  return text


# Solution: Chain operations (shorter, same memory) or use more efficient approaches
def process_large_text_right(text):
  # Single chain of operations
  return text.strip().lower().replace('\t', '    ').replace('\r\n', '\n')


# Or use StringIO for very large texts
from io import StringIO


def process_large_text_stringio(text):
  output = StringIO()
  for line in text.splitlines():
      processed_line = line.strip().lower().replace('\t', '    ')
      output.write(processed_line + '\n')
  return output.getvalue()
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Summary

### Key Takeaways

| Aspect                   | Ruby                           | Python                       |
| ------------------------ | ------------------------------ | ---------------------------- |
| **String Nature**        | Mutable by default             | Always immutable             |
| **Performance Strategy** | In-place modification          | Efficient construction       |
| **Memory Pattern**       | Object reuse                   | New object creation          |
| **Method Design**        | Destructive vs non-destructive | All non-destructive          |
| **Thread Safety**        | Requires careful handling      | Automatically safe           |
| **Best For**             | Performance-critical building  | Safe, predictable operations |

### When to Use Each Approach

**Choose Ruby's approach when:**

- Building large strings incrementally
- Memory usage is critical
- Performance of string operations is paramount
You need fine-grained control over object lifecycle

**Choose Python's approach when:**

- Thread safety is important
- Code predictability is paramount
- Functional programming patterns are preferred
- Debugging and reasoning about code is critical

### Migration Tips

**Ruby to Python:**

- Replace `string << "text"` with `string += "text"` or use `join()`
- Replace `string.method!` with `string = string.method()`
- Use list building + join for efficient string construction
Be aware that all string operations create new objects

**Python to Ruby:**

- Consider using destructive methods for performance
- Be careful about unintended mutations
- Use `freeze` when you want immutable strings
Take advantage of in-place string building with `<<`

Understanding these fundamental differences in string handling will help you write more efficient and appropriate code in each language!
