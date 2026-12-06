# Procs, Lambdas and Blocks

- **Great question!** Python has **some** of these concepts but they work differently than Ruby. Here's the breakdown:

## 🔥 Lambda: Ruby vs Python

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Lambda**

</div>

<div markdown>

**Python Lambda**

</div>

<div markdown>

```ruby
# Ruby - full function capabilities
square = lambda { |x| x * x }
square.call(5)  # => 25

# Multi-line lambda
process_user = lambda do |user|
  user[:name] = user[:name].upcase
  user[:active] = true
  user
end

result = process_user.call(user_data)
```

</div>

<div markdown>

```python title="Python - SINGLE EXPRESSION ONLY"
square = lambda x: x * x
square(5)  # => 25

# NO multi-line lambdas in Python - this won't work:
# process_user = lambda user: 
#     user["name"] = user["name"].upper()  # ❌ SyntaxError
#     return user

# Must use regular function instead:
def process_user(user):
  user["name"] = user["name"].upper()
  user["active"] = True
  return user
```

</div>

<div markdown>


</div>

<div markdown>

**Key Difference:** Python lambdas are **severely limited** - only single expressions, no statements.

</div>

<div markdown>


</div>

<div markdown>

- {{embed [Stabby Lambda](stabby-lambda.md)}}

</div>

</div>

## 📦 Proc Equivalent: Function Objects

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Proc**

</div>

<div markdown>

**Python Function Objects**

</div>

<div markdown>

```ruby
# Ruby
my_proc = Proc.new { |x| puts "Processing #{x}" }
my_proc.call("data")

# Procs can be stored and passed around
processors = [
Proc.new { |x| x.upcase },
Proc.new { |x| x.reverse }
]
```

</div>

<div markdown>

```python title="Python - functions are first-class objects"
def my_function(x):
  print(f"Processing {x}")

my_function("data")  # Direct call

# Functions can be stored and passed around
def uppercase_processor(x):
  return x.upper()

def reverse_processor(x):
  return x[::-1]

processors = [uppercase_processor, reverse_processor]

# Call them
for processor in processors:
  result = processor("hello")
  print(result)
```

</div>

</div>

## 🧱 Blocks vs Python Alternatives

### Ruby Blocks:

```ruby
# Ruby - blocks are everywhere
[1, 2, 3].each { |num| puts num * 2 }

users.select { |user| user[:active] }

# Custom methods with blocks
def process_data
  puts "Starting..."
  yield("some data") if block_given?
  puts "Finished!"
end

process_data { |data| puts "Got: #{data}" }
```

### Python Equivalents (Multiple Approaches):

#### 1. List Comprehensions (Most Common):

```python title="Python list comprehensions replace many Ruby blocks"
numbers = [1, 2, 3]
doubled = [num * 2 for num in numbers]  # Instead of Ruby's map

users = [{"name": "John", "active": True}, {"name": "Jane", "active": False}]
active_users = [user for user in users if user["active"]]  # Instead of Ruby's select
```

#### 2. Higher-Order Functions:

```python title="Python map/filter (functional style)"
numbers = [1, 2, 3]
doubled = list(map(lambda x: x * 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))

# More complex with regular functions
def is_active(user):
  return user["active"]

active_users = list(filter(is_active, users))
```

#### 3. For Loops with Functions:

```python title="Python for loops (imperative style)"
def process_user(user):
  print(f"Processing {user['name']}")

for user in users:
  process_user(user)
```

- {{embed [Multiline Blocks](multiline-blocks.md)}}

## ⚡ Yield: Completely Different!

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Yield (Calling Blocks)**

</div>

<div markdown>

**Python Yield (Generators)**

</div>

<div markdown>

```ruby
# Ruby yield calls the block passed to the method
def greet_users(users)
  users.each do |user|
    yield(user) if block_given?  # Call the block
  end
end

greet_users(["John", "Jane"]) { |name| puts "Hello #{name}!" }
```

</div>

<div markdown>

```python
# Python yield creates generators (totally different concept!)
def count_up_to(max):
  count = 1
  while count <= max:
      yield count  # Pause and return value
      count += 1
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
counter = count_up_to(3)  # Returns generator object
print(next(counter))  # 1
print(next(counter))  # 2
print(next(counter))  # 3

# Or iterate
for num in count_up_to(5):
  print(num)  # Prints 1, 2, 3, 4, 5
```

</div>

<div markdown>


</div>

<div markdown>

**Ruby `yield` = call a block**  
**Python `yield` = pause function and return value**

</div>

</div>

## 🔄 Ruby Block Pattern → Python Equivalent

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Pattern**

</div>

<div markdown>

**Python Pattern (Context Manager)**

</div>

<div markdown>

```ruby
# Ruby: method accepts block
def with_database
  db = connect_to_db
  begin
    yield(db)  # Call block with db
  ensure
    db.close
  end
end

with_database { |db| db.query("SELECT * FROM users") }
```

</div>

<div markdown>

```python title="Python: context manager (similar concept)"
from contextlib import contextmanager

@contextmanager
def with_database():
  db = connect_to_db()
  try:
      yield db  # Different yield! This pauses and provides db
  finally:
      db.close()
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
with with_database() as db:
  db.query("SELECT * FROM users")

# Or in your FastAPI code:
async def get_db():
  async with async_session_maker() as session:
      try:
          yield session  # Generator pattern
      finally:
          await session.close()
```

</div>

</div>

## 🎯 In Your FastAPI Codebase

Looking at your actual code patterns:

### Instead of Ruby Blocks:

```python
# Your FastAPI dependency injection (replaces many Ruby block patterns)
@router.get("/users")
async def get_users(
  db: Annotated[AsyncSession, Depends(get_db)],          # Dependency injection
  current_user: Annotated[User, Depends(get_current_user)]  # Another dependency
):
  # Function body has access to db and current_user
  users = await db.execute(select(User))
  return users.scalars().all()
```

### List Processing:

```python title="Your Pydantic validation (replaces Ruby block validation)"
class UserCreateRequest(BaseModel):
  email: EmailStr
  full_name: str = Field(..., min_length=1, max_length=255)
  
  @field_validator('full_name')  # Function instead of block
  @classmethod
  def validate_name(cls, v):
      return sanitize_text_input(v, max_length=255)
```

### Async Generators (Your WebSocket code probably uses these):

```python title="Your chat/WebSocket streaming"
async def stream_ai_response(message: str):
  async for chunk in ai_client.stream_completion(message):
      yield chunk  # Generator yield (not Ruby yield!)
  
# Usage in WebSocket
async for response_chunk in stream_ai_response(user_message):
  await websocket.send_text(response_chunk)
```

## 📊 Summary Comparison

| **Ruby Concept** | **Python Equivalent** | **Key Difference** |
|---|---|---|
| `lambda { }` | `lambda:` | Python: single expression only |
| `Proc.new { }` | `def function():` | Python: use regular functions |
| `each { }` | `for` loop | Python: `for x in items:` |
| `select { }` | `filter()` or comprehension | Python: `[x for x in items if condition]` |
| `map { }` | `map()` or comprehension | Python: `[func(x) for x in items]` |
| `yield(block)` | Context managers | Python: `with` statement |
| Block passing | Dependency injection | FastAPI: `Depends()` |

## 💡 Bottom Line

**Python philosophy:** "There should be one obvious way to do it"
**Ruby philosophy:** "There's more than one way to do it"

Python **doesn't have Ruby's flexible block syntax**, but achieves similar results through:

- ✅ **List comprehensions** (most common)
- ✅ **Context managers** (for resource handling)
- ✅ **Dependency injection** (FastAPI pattern)
✅ **Generators** (for streaming/lazy evaluation)

**In your FastAPI codebase, you'll rarely miss Ruby blocks** because FastAPI's patterns (dependency injection, Pydantic validation, async/await) solve the same problems differently.
