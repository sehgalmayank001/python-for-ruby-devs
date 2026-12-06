# Stabby Lambda

**You're absolutely right!** Ruby has the **"stabby lambda"** syntax with `->`. I should have included that!

## 🗡️ Ruby Lambda Syntaxes

### Ruby has 3 lambda syntaxes:

```ruby
# 1. Traditional lambda
square1 = lambda { |x| x * x }

# 2. Stabby lambda (->)  ← You're thinking of this!
square2 = ->(x) { x * x }

# 3. Short stabby lambda (no parentheses)
square3 = -> x { x * x }

# All three are equivalent
square1.call(5)  # => 25
square2.call(5)  # => 25  
square3.call(5)  # => 25
```

### Ruby Stabby Lambda Examples:

```ruby
# Single parameter
double = ->(x) { x * 2 }

# Multiple parameters  
add = ->(x, y) { x + y }

# No parameters
greeting = -> { "Hello World!" }

# Multi-line stabby lambda
process_user = ->(user) do
  user[:name] = user[:name].upcase
  user[:active] = true
  user
end

# Used with arrays (very common)
numbers = [1, 2, 3, 4, 5]
evens = numbers.select(&->(n) { n.even? })
squares = numbers.map(&->(n) { n * n })
```

## 🐍 Python Lambda Comparison

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Stabby Lambda**

</div>

<div markdown>

**Python Lambda (Still Limited)**

</div>

<div markdown>

```ruby
# Ruby - flexible, multi-line possible
users.select(&->(user) { user[:active] && user[:role] == 'admin' })

validate_email = ->(email) do
  return false if email.nil?
  return false unless email.include?('@')
  true
end
```

</div>

<div markdown>

```python title="Python - still single expression only"
users = [user for user in users if user.get("active") and user.get("role") == "admin"]

# Can't do multi-line lambda in Python:
# validate_email = lambda email: 
#     return False if email is None     # ❌ SyntaxError
#     return False if '@' not in email  # ❌ SyntaxError  
#     True

# Must use function:
def validate_email(email):
  if email is None:
      return False
  if '@' not in email:
      return False
  return True
```

</div>

</div>

## ⚡ Ruby `->` vs Python `->` (Type Hints)

### Confusing Overlap!

**Ruby `->` = lambda creation:**

```ruby
square = ->(x) { x * x }    # Creates lambda
result = square.call(5)     # Calls lambda
```

**Python `->` = type hint (totally different!):**

```python
def square(x: int) -> int:  # -> means "returns int"
  return x * x

result = square(5)          # Regular function call
```

## 🎯 In Your FastAPI Context

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Pattern (with stabby lambda)**

</div>

<div markdown>

**FastAPI/Python Pattern**

</div>

<div markdown>

```ruby
# Ruby - using stabby lambdas for validation
validates :email, presence: true, format: { with: ->(user) { /@/ } }

# Ruby - using stabby lambdas for filtering
active_users = users.select(&->(user) { user.active? })
```

</div>

<div markdown>

```python
# Python - using Pydantic validators (replaces Ruby validation lambdas)
class UserCreateRequest(BaseModel):
  email: EmailStr  # Built-in email validation
  
  @field_validator('email')  # Function instead of stabby lambda
  @classmethod
  def validate_email(cls, v):
      if '@' not in v:
          raise ValueError('Must contain @')
      return v

# Python - using list comprehensions (replaces Ruby select with lambdas)
active_users = [user for user in users if user.get("active")]

# Or filter function
active_users = list(filter(lambda user: user.get("active"), users))
```

</div>

</div>

## 📋 Complete Ruby Lambda Syntax Summary

```ruby
# All these are equivalent lambdas:
l1 = lambda { |x| x * 2 }           # Traditional
l2 = ->(x) { x * 2 }                # Stabby lambda  
l3 = proc { |x| x * 2 }             # Proc (slightly different semantics)

# Calling them:
l1.call(5)    # => 10
l2[5]         # => 10 (alternative syntax)
l3.(5)        # => 10 (another alternative)

# In blocks:
[1,2,3].map(&l1)   # => [2, 4, 6]
[1,2,3].map(&l2)   # => [2, 4, 6] 
[1,2,3].map(&l3)   # => [2, 4, 6]
```

## 🚀 Why Ruby's `->` is Awesome (But Python Doesn't Need It)

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby's Flexibility**

</div>

<div markdown>

**Python's Alternative (More Explicit)**

</div>

<div markdown>

```ruby
# Ruby - stabby lambdas are concise and powerful
API_VALIDATORS = {
email: ->(val) { val.match?(/\A[\w+\-.]+@[a-z\d\-]+(\.[a-z\d\-]+)*\.[a-z]+\z/i) },
phone: ->(val) { val.match?(/\A\+?[\d\s\-\(\)]+\z/) },
age: ->(val) { val.is_a?(Integer) && val.between?(13, 120) }
}

# Use them dynamically
field_valid = API_VALIDATORS[:email].call(user_input)
```

</div>

<div markdown>

```python title="Python - using functions and dictionaries"
import re

def validate_email(val):
  pattern = r'^[\w+\-.]+@[a-z\d\-]+(\.[a-z\d\-]+)*\.[a-z]+$'
  return bool(re.fullmatch(pattern, val, re.IGNORECASE))

def validate_phone(val):
  pattern = r'^\+?[\d\s\-\(\)]+$'
  return bool(re.match(pattern, val))

def validate_age(val):
  return isinstance(val, int) and 13 <= val <= 120

API_VALIDATORS = {
  'email': validate_email,
  'phone': validate_phone, 
  'age': validate_age
}

# Use them
field_valid = API_VALIDATORS['email'](user_input)
```

</div>

</div>

## 💡 Key Takeaway

**You're absolutely right** - Ruby's `->` stabby lambda syntax is very common and I should have mentioned it!

**Ruby:** `->` creates lambdas (concise, powerful)  
**Python:** `->` indicates return types (documentation, type hints)

**Both languages achieve similar results, but Ruby's `->` is for creating functions, while Python's `->` is for describing functions.**

Thanks for the correction! 🎯
