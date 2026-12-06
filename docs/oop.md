# OOP

## Classes and Objects

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Classes and Objects**

</div>

<div markdown>

**Python Classes and Objects**

</div>

<div markdown>

```ruby
# Ruby class definition
class User
  def initialize(name, email)
    @name = name
    @email = email
  end

  def greet
    "Hello, I'm #{@name}"
  end

  def self.species
    "Homo sapiens"
  end
end
# Creating objects
user = User.new("Alice", "alice@example.com")
puts user.greet                # "Hello, I'm Alice"
puts User.species             # "Homo sapiens"
# Ruby object introspection
puts user.class               # User
puts user.is_a?(User)         # true
puts user.respond_to?(:greet) # true
puts user.methods.include?(:greet) # true
```

</div>

<div markdown>

```python title="Python class definition"
class User:
  def __init__(self, name, email):
      self.name = name
      self.email = email

  def greet(self):
      return f"Hello, I'm {self.name}"

  @classmethod
  def species(cls):
      return "Homo sapiens"

  @staticmethod
  def is_valid_email(email):
      return "@" in email


# Creating objects
user = User("Alice", "alice@example.com")
print(user.greet())           # "Hello, I'm Alice"
print(User.species())         # "Homo sapiens"
# Python object introspection
print(type(user))             # <class '__main__.User'>
print(isinstance(user, User)) # True
print(hasattr(user, 'greet')) # True
print('greet' in dir(user))   # True
```

</div>

</div>

### Key Differences: Classes

| Aspect | Ruby | Python |
|--------|------|--------|
| **Class definition** | `class Name` | `class Name:` |
| **Constructor** | `initialize` | `__init__` |
| **Class methods** | `def self.method` | `@classmethod` |
| **Static methods** | `def self.method` | `@staticmethod` |
| **Object creation** | `Class.new` | `Class()` |
| **Type checking** | `is_a?` | `isinstance` |

---

## Instance Variables

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Instance Variables**

</div>

<div markdown>

**Python Instance Variables**

</div>

<div markdown>

```ruby
class Person
  def initialize(name, age)
    @name = name        # Instance variable
    @age = age          # Instance variable
    @secret = "hidden"  # Private by default
  end

  # Getter methods
  def name
    @name
  end

  def age
    @age
  end

  # Setter methods
  def name=(new_name)
    @name = new_name
  end

  # Ruby shortcuts for getters/setters
  attr_reader :secret     # Creates getter only
  attr_writer :location   # Creates setter only
  attr_accessor :status   # Creates both getter and setter
end
# Usage
person = Person.new("Bob", 30)
puts person.name          # "Bob"
person.name = "Robert"    # Uses setter
puts person.name          # "Robert"
# Direct access to instance variables (reflection)
puts person.instance_variable_get(:@name)  # "Robert"
person.instance_variable_set(:@age, 31)
puts person.instance_variable_get(:@age)   # 31
# List all instance variables
puts person.instance_variables # [:@name, :@age, :@secret]
```

</div>

<div markdown>

```python
class Person:
  def __init__(self, name, age):
      self.name = name      # Public instance variable
      self.age = age        # Public instance variable
      self._secret = "hidden"   # Convention: "protected"
      self.__private = "very hidden"  # Name mangling: "private"

  # Property decorators (getters/setters)
  @property
  def name(self):
      return self._name

  @name.setter
  def name(self, value):
      if not isinstance(value, str):
          raise TypeError("Name must be a string")
      self._name = value

  # Computed property
  @property
  def display_name(self):
      return f"{self.name} ({self.age} years old)"
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
person = Person("Bob", 30)
print(person.name)        # "Bob"
person.name = "Robert"    # Uses setter
print(person.name)        # "Robert"
# Direct access to attributes
print(getattr(person, 'name'))     # "Robert"
setattr(person, 'age', 31)
print(getattr(person, 'age'))      # 31
# List all attributes
print(vars(person))       # {'_name': 'Robert', 'age': 31, '_secret': 'hidden', ...}
print(dir(person))        # All attributes and methods
```

</div>

</div>

### Key Differences: Instance Variables

| Aspect | Ruby | Python |
|--------|------|--------|
| **Declaration** | `@variable` | `self.variable` |
| **Privacy** | Private by default | Public by default |
| **Getters/Setters** | `attr_reader`, `attr_writer`, `attr_accessor` | `@property`, `@setter` |
| **Access via reflection** | `instance_variable_get/set` | `getattr/setattr` |
| **Naming conventions** | `@name` | `_protected`, `__private` |

---

## Class Variables

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Class Variables**

</div>

<div markdown>

**Python Class Variables**

</div>

<div markdown>

```ruby
class Counter
  @@count = 0           # Class variable (shared across all instances)

  def initialize
    @@count += 1
  end

  def self.count
    @@count
  end

  def self.reset
    @@count = 0
  end

  def count
    @@count           # Instance method accessing class variable
  end
end
# Usage
puts Counter.count    # 0
c1 = Counter.new
puts Counter.count    # 1
puts c1.count         # 1
c2 = Counter.new
puts Counter.count    # 2
puts c1.count         # 2 (shared state)
Counter.reset
puts Counter.count    # 0
# Inheritance behavior
class SpecialCounter < Counter
  def initialize
    super
    @@count += 10     # Modifies the SAME class variable!
  end
end
sc = SpecialCounter.new
puts Counter.count    # 11 (shared with parent!)
```

</div>

<div markdown>

```python
class Counter:
  count = 0         # Class variable (shared across all instances)

  def __init__(self):
      Counter.count += 1
      # Or: self.__class__.count += 1

  @classmethod
  def get_count(cls):
      return cls.count

  @classmethod
  def reset(cls):
      cls.count = 0

  def instance_count(self):
      return self.__class__.count
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
print(Counter.count)        # 0
c1 = Counter()
print(Counter.count)        # 1
print(c1.instance_count())  # 1
c2 = Counter()
print(Counter.count)        # 2
print(c1.instance_count())  # 2 (shared state)
Counter.reset()
print(Counter.count)        # 0


# Inheritance behavior
class SpecialCounter(Counter):
  count = 0         # Separate class variable!

  def __init__(self):
      super().__init__()      # Increments parent's count
      SpecialCounter.count += 10  # Increments own count


sc = SpecialCounter()
print(Counter.count)        # 1 (parent count)
print(SpecialCounter.count) # 10 (child count - separate!)
```

</div>

</div>

### Key Differences: Class Variables

| Aspect | Ruby | Python |
|--------|------|--------|
| **Declaration** | `@@variable` | `variable = value` (in class body) |
| **Inheritance** | Shared with parent | Separate per class |
| **Access from instance** | Direct access | `self.__class__.variable` |
| **Access from class** | Direct access | `cls.variable` or `ClassName.variable` |

---

## Initializers and Constructors

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Initializers**

</div>

<div markdown>

**Python Initializers**

</div>

<div markdown>

```ruby
class User
  def initialize(name, email = nil, **options)
    @name = name
    @email = email
    @age = options[:age]
    @city = options[:city] || "Unknown"

    # Post-initialization setup
    setup_defaults
    validate!
  end

  private

  def setup_defaults
    @created_at = Time.now
    @status = :active
  end

  def validate!
    raise ArgumentError, "Name cannot be empty" if @name.nil? || @name.empty?
    raise ArgumentError, "Invalid email" if @email && !@email.include?("@")
  end
end
# Multiple ways to create objects
user1 = User.new("Alice")
user2 = User.new("Bob", "bob@example.com")
user3 = User.new("Charlie", "charlie@example.com", age: 30, city: "NYC")
# Alternative constructors using class methods
class User
  def self.from_hash(data)
    new(data[:name], data[:email], **data.slice(:age, :city))
  end

  def self.anonymous
    new("Anonymous")
  end
end
user4 = User.from_hash({name: "David", email: "david@example.com", age: 25})
user5 = User.anonymous
```

</div>

<div markdown>

```python
from datetime import datetime
from typing import Any


class User:
  def __init__(self, name: str, email: str | None = None, **options):
      self.name = name
      self.email = email
      self.age = options.get('age')
      self.city = options.get('city', 'Unknown')

      # Post-initialization setup
      self._setup_defaults()
      self._validate()

  def _setup_defaults(self):
      self.created_at = datetime.now()
      self.status = 'active'

  def _validate(self):
      if not self.name or not self.name.strip():
          raise ValueError("Name cannot be empty")
      if self.email and "@" not in self.email:
          raise ValueError("Invalid email")


# Creating objects
user1 = User("Alice")
user2 = User("Bob", "bob@example.com")
user3 = User("Charlie", "charlie@example.com", age=30, city="NYC")


# Alternative constructors using class methods
class User:
  def __init__(self, name: str, email: str | None = None, **options):
      # ... same as above
      pass

  @classmethod
  def from_dict(cls, data: dict[str, Any]):
      return cls(
          data['name'], 
          data.get('email'),
          age=data.get('age'),
          city=data.get('city')
      )

  @classmethod
  def anonymous(cls):
      return cls("Anonymous")


user4 = User.from_dict({"name": "David", "email": "david@example.com", "age": 25})
user5 = User.anonymous()
```

</div>

</div>

### Key Differences: Initializers

| Aspect | Ruby | Python |
|--------|------|--------|
| **Method name** | `initialize` | `__init__` |
| **Return value** | Return value ignored | Must return None |
| **Alternative constructors** | Class methods | `@classmethod` |
| **Keyword arguments** | `**options` | `**kwargs` |
| **Type hints** | Not built-in | Built-in support |

---

## Dynamic Class Modification

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Metaprogramming**

</div>

<div markdown>

**Python Dynamic Class Modification**

</div>

<div markdown>

```ruby
class User
  attr_accessor :name, :email
end
# class_eval - modify class definition at runtime
User.class_eval do
  def full_info
    "#{@name} (#{@email})"
  end

  # Add class methods
  def self.admin_users
    @@admin_users ||= []
  end

  # Add constants
  MAX_NAME_LENGTH = 100
end
# define_method - dynamically define methods
%w[active inactive pending].each do |status|
  User.define_method("#{status}?") do
    @status == status.to_sym
  end

  User.define_method("make_#{status}!") do
    @status = status.to_sym
  end
end
# Method missing for dynamic methods
class User
  def method_missing(method_name, *args, &block)
    if method_name.to_s.start_with?('find_by_')
      attribute = method_name.to_s.sub('find_by_', '')
      find_by_attribute(attribute, args.first)
    else
      super
    end
  end

  def respond_to_missing?(method_name, include_private = false)
    method_name.to_s.start_with?('find_by_') || super
  end

  private

  def find_by_attribute(attr, value)
    # Implementation for dynamic finder
  end
end
# Usage
user = User.new
user.name = "Alice"
user.email = "alice@example.com"
puts user.full_info      # "Alice (alice@example.com)"
user.make_active!        # Dynamically defined method
puts user.active?        # true
# Ghost methods via method_missing
user.find_by_name("Alice")    # Calls method_missing
user.find_by_email("alice@example.com")
```

</div>

<div markdown>

```python title="Python metaprogramming"
class User:
  def __init__(self, name=None, email=None):
      self.name = name
      self.email = email


# Add methods dynamically
def full_info(self):
  return f"{self.name} ({self.email})"


User.full_info = full_info


# Add class methods
@classmethod
def admin_users(cls):
  return getattr(cls, '_admin_users', [])


User.admin_users = admin_users
# Add class attributes
User.MAX_NAME_LENGTH = 100
# Dynamic method creation using setattr
for status in ['active', 'inactive', 'pending']:

  # Create status checker
  def make_status_checker(status_name):
      def checker(self):
          return getattr(self, 'status', None) == status_name
      checker.__name__ = f'is_{status_name}'
      return checker

  # Create status setter
  def make_status_setter(status_name):
      def setter(self):
          self.status = status_name
      setter.__name__ = f'make_{status_name}'
      return setter

  setattr(User, f'is_{status}', make_status_checker(status))
  setattr(User, f'make_{status}', make_status_setter(status))


# __getattr__ for dynamic methods (similar to method_missing)
# Python redefines the class, Ruby reopens it, so subclass to keep the methods added above
class User(User):
  def __init__(self, name=None, email=None):
      self.name = name
      self.email = email

  def __getattr__(self, name):
      if name.startswith('find_by_'):
          attribute = name.replace('find_by_', '')

          def finder(value):
              return self._find_by_attribute(attribute, value)
          return finder
      raise AttributeError(f"'{self.__class__.__name__}' object has no attribute '{name}'")

  def _find_by_attribute(self, attr, value):
      # Implementation for dynamic finder
      return f"Finding by {attr}: {value}"
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
user = User("Alice", "alice@example.com")
print(user.full_info())          # "Alice (alice@example.com)"
user.make_active()               # Dynamically created method
print(user.is_active())          # True
# Dynamic methods via __getattr__
finder = user.find_by_name       # Returns function
result = finder("Alice")         # Calls the function
```

</div>

</div>

### Key Differences: Dynamic Modification

| Aspect | Ruby | Python |
|--------|------|--------|
| **Class modification** | `class_eval`, `define_method` | `setattr`, direct assignment |
| **Method creation** | `define_method` | Function assignment |
| **Dynamic dispatch** | `method_missing` | `__getattr__` |
| **Introspection** | `respond_to?`, `respond_to_missing?` | `hasattr`, `__getattribute__` |
| **Flexibility** | Very high | High but more explicit |

---

## Instance Variable Manipulation

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Instance Variable Manipulation**

</div>

<div markdown>

**Python Instance Variable Manipulation**

</div>

<div markdown>

```ruby
class Person
  def initialize(name)
    @name = name
  end
end
person = Person.new("Alice")
# Direct access to instance variables
puts person.instance_variable_get(:@name)           # "Alice"
person.instance_variable_set(:@name, "Alicia")
puts person.instance_variable_get(:@name)           # "Alicia"
# Check if instance variable exists
puts person.instance_variable_defined?(:@name)      # true
puts person.instance_variable_defined?(:@age)       # false
# List all instance variables
puts person.instance_variables                      # [:@name]
# Add new instance variables dynamically
person.instance_variable_set(:@age, 30)
person.instance_variable_set(:@city, "New York")
puts person.instance_variables                      # [:@name, :@age, :@city]
# Remove instance variables
person.remove_instance_variable(:@city)
puts person.instance_variables                      # [:@name, :@age]
# Bulk operations
class Person
  def set_attributes(attrs)
    attrs.each do |key, value|
      instance_variable_set("@#{key}", value)
    end
  end

  def get_attributes
    instance_variables.each_with_object({}) do |var, hash|
      key = var.to_s.delete('@').to_sym
      hash[key] = instance_variable_get(var)
    end
  end
end
person.set_attributes(email: "alice@example.com", phone: "123-456-7890")
puts person.get_attributes  # {name: "Alicia", age: 30, email: "alice@example.com", phone: "123-456-7890"}
```

</div>

<div markdown>

```python
class Person:
  def __init__(self, name):
      self.name = name


person = Person("Alice")
# Direct access to instance variables
print(getattr(person, 'name'))                    # "Alice"
setattr(person, 'name', 'Alicia')
print(getattr(person, 'name'))                    # "Alicia"
# Check if attribute exists
print(hasattr(person, 'name'))                    # True
print(hasattr(person, 'age'))                     # False
# List all attributes
print(vars(person))                               # {'name': 'Alicia'}
print(dir(person))                                # All attributes including methods
# Add new attributes dynamically
setattr(person, 'age', 30)
setattr(person, 'city', 'New York')
print(vars(person))                               # {'name': 'Alicia', 'age': 30, 'city': 'New York'}
# Remove attributes
delattr(person, 'city')
print(vars(person))                               # {'name': 'Alicia', 'age': 30}


# Bulk operations
# Python redefines the class, Ruby reopens it, so add the methods by assignment
def set_attributes(self, **attrs):
    for key, value in attrs.items():
        setattr(self, key, value)


def get_attributes(self):
    return {key: value for key, value in vars(self).items() 
            if not key.startswith('_')}


Person.set_attributes = set_attributes
Person.get_attributes = get_attributes


person.set_attributes(email="alice@example.com", phone="123-456-7890")
print(person.get_attributes())  # {'name': 'Alicia', 'age': 30, 'email': 'alice@example.com', 'phone': '123-456-7890'}
# Using __dict__ directly
person.__dict__['new_field'] = 'new_value'
print(person.new_field)  # 'new_value'
```

</div>

</div>

### Key Differences: Instance Variable Manipulation

| Aspect | Ruby | Python |
|--------|------|--------|
| **Get attribute** | `instance_variable_get(:@name)` | `getattr(obj, 'name')` |
| **Set attribute** | `instance_variable_set(:@name, value)` | `setattr(obj, 'name', value)` |
| **Check existence** | `instance_variable_defined?(:@name)` | `hasattr(obj, 'name')` |
| **List attributes** | `instance_variables` | `vars(obj)` or `obj.__dict__` |
| **Remove attribute** | `remove_instance_variable(:@name)` | `delattr(obj, 'name')` |

---

## Modules vs Python Modules

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Modules**

</div>

<div markdown>

**Python Modules and Mixins**

</div>

<div markdown>

```ruby
# Ruby modules - mixins and namespacing
module Greetings
  def say_hello
    "Hello from #{self.class.name}"
  end

  def say_goodbye
    "Goodbye from #{self.class.name}"
  end

  # Module method (can be called on module itself)
  def self.welcome_message
    "Welcome to our application!"
  end

  # Constants in modules
  DEFAULT_GREETING = "Hello there!"
end

# Namespacing module
module Authentication
  class User
    def initialize(name)
      @name = name
    end

    def authenticate(password)
      # Authentication logic
    end
  end

  module Providers
    class OAuth
      def authenticate
        "OAuth authentication"
      end
    end

    class SAML
      def authenticate
        "SAML authentication"
      end
    end
  end
end

# Usage
class Person
  include Greetings  # Mixin - adds instance methods
end
person = Person.new
puts person.say_hello                    # "Hello from Person"
puts Greetings.welcome_message           # "Welcome to our application!"
puts Greetings::DEFAULT_GREETING         # "Hello there!"
# Namespaced classes
user = Authentication::User.new("Alice")
oauth = Authentication::Providers::OAuth.new
puts oauth.authenticate                  # "OAuth authentication"
```

</div>

<div markdown>

```python
# Python modules - files and packages
# greetings.py (module file)
class GreetingsMixin:
  """Mixin class providing greeting functionality"""

  def say_hello(self):
      return f"Hello from {self.__class__.__name__}"

  def say_goodbye(self):
      return f"Goodbye from {self.__class__.__name__}"


# Module-level function
def welcome_message():
  return "Welcome to our application!"


# Module-level constant
DEFAULT_GREETING = "Hello there!"


# authentication/__init__.py (package)
# authentication/user.py
class User:
  def __init__(self, name):
      self.name = name

  def authenticate(self, password):
      # Authentication logic
      pass


# authentication/providers/__init__.py
# authentication/providers/oauth.py
class OAuth:
  def authenticate(self):
      return "OAuth authentication"


# authentication/providers/saml.py  
class SAML:
  def authenticate(self):
      return "SAML authentication"


# Usage in main application
from greetings import GreetingsMixin, welcome_message, DEFAULT_GREETING
from authentication.user import User
from authentication.providers.oauth import OAuth


class Person(GreetingsMixin):  # Mixin via inheritance
  pass


person = Person()
print(person.say_hello())              # "Hello from Person"
print(welcome_message())               # "Welcome to our application!"
print(DEFAULT_GREETING)                # "Hello there!"
# Namespaced classes
user = User("Alice")
oauth = OAuth()
print(oauth.authenticate())            # "OAuth authentication"


# Alternative: Composition over inheritance
class PersonWithGreetings:
  def __init__(self):
      self._greetings = GreetingsMixin()

  def say_hello(self):
      return self._greetings.say_hello()
```

</div>

</div>

### Key Differences: Modules

| Aspect | Ruby | Python |
|--------|------|--------|
| **Purpose** | Mixins + namespacing | Files + packages |
| **Definition** | `module Name` | File or directory |
| **Inclusion** | `include`, `extend` | `import`, inheritance |
| **Namespacing** | `Module::Class` | `module.Class` |
| **Constants** | `Module::CONSTANT` | `module.CONSTANT` |
| **Instance methods** | `include` module | Inherit from class |

---

## Include vs Extend vs Python Mixins

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Include vs Extend**

</div>

<div markdown>

**Python Mixins and Multiple Inheritance**

</div>

<div markdown>

```ruby
module Trackable
  def track_action(action)
    puts "Tracking: #{action} by #{self.class.name}"
  end

  def self.included(base)
    puts "#{self} was included in #{base}"
    base.extend(ClassMethods)
  end

  module ClassMethods
    def tracked_actions
      @tracked_actions ||= []
    end

    def track_class_action(action)
      tracked_actions << action
    end
  end
end

# Include - adds instance methods
class User
  include Trackable

  def initialize(name)
    @name = name
  end

  def login
    track_action("login")  # Instance method from module
  end
end

# Extend - adds class methods
class Admin
  extend Trackable  # Makes module methods available as class methods

  def self.perform_admin_action
    track_action("admin_action")  # Now a class method
  end
end
# Usage
user = User.new("Alice")
user.login                          # "Tracking: login by User"
User.track_class_action("signup")   # Class method added via included hook
Admin.perform_admin_action          # "Tracking: admin_action by Class"
# Prepend - inserts module before class in method lookup
module Loggable
  def save
    puts "Before save"
    super  # Calls original save method
    puts "After save"
  end
end

class Document
  prepend Loggable  # Loggable#save will be called before Document#save

  def save
    puts "Saving document"
  end
end
doc = Document.new
doc.save
# Output:
# Before save
# Saving document
# After save
```

</div>

<div markdown>

```python title="Python mixins using multiple inheritance"
class TrackableMixin:
  """Mixin providing tracking functionality"""

  def track_action(self, action):
      print(f"Tracking: {action} by {self.__class__.__name__}")

  @classmethod
  def tracked_actions(cls):
      if not hasattr(cls, '_tracked_actions'):
          cls._tracked_actions = []
      return cls._tracked_actions

  @classmethod
  def track_class_action(cls, action):
      cls.tracked_actions().append(action)


# Mixin via multiple inheritance
class User(TrackableMixin):
  def __init__(self, name):
      self.name = name

  def login(self):
      self.track_action("login")  # Instance method from mixin


# Class method access
class Admin(TrackableMixin):
  @classmethod
  def perform_admin_action(cls):
      cls.track_action(cls(), "admin_action")  # Need instance for instance method
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
user = User("Alice")
user.login()                        # "Tracking: login by User"
User.track_class_action("signup")   # Class method from mixin


# Alternative: Composition-based mixin
class TrackingManager:
  def __init__(self):
      self.actions = []

  def track(self, action, source):
      print(f"Tracking: {action} by {source}")
      self.actions.append((action, source))


class UserWithTracking:
  def __init__(self, name):
      self.name = name
      self._tracker = TrackingManager()

  def login(self):
      self._tracker.track("login", self.__class__.__name__)


# Method Resolution Order (MRO) - Python's version of method lookup
class A:
  def method(self):
      print("A")


class B(A):
  def method(self):
      print("B")
      super().method()


class C(A):
  def method(self):
      print("C")
      super().method()


class D(B, C):  # Diamond inheritance

  def method(self):
      print("D")
      super().method()


d = D()
d.method()
# Output (follows MRO: D -> B -> C -> A):
# D
# B
# C
# A
print(D.__mro__)  # Shows method resolution order
```

</div>

</div>

### Key Differences: Include/Extend vs Python

| Aspect | Ruby | Python |
|--------|------|--------|
| **Instance methods** | `include Module` | Multiple inheritance |
| **Class methods** | `extend Module` | Class decorators or metaclasses |
| **Method lookup** | include/prepend chain | MRO (Method Resolution Order) |
| **Hooks** | `included`, `extended` | `__init_subclass__` |
| **Super calls** | `super` | `super()` |
| **Multiple inclusion** | Last included wins | MRO determines order |

---

## Inheritance Patterns

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Inheritance**

</div>

<div markdown>

**Python Inheritance**

</div>

<div markdown>

```ruby
# Single inheritance with modules
class Animal
  def initialize(name)
    @name = name
  end

  def speak
    "Some generic animal sound"
  end

  def move
    "#{@name} is moving"
  end
end

module Flyable
  def fly
    "#{@name} is flying"
  end

  def altitude
    @altitude ||= 0
  end

  def altitude=(value)
    @altitude = value
  end
end

module Swimmable
  def swim
    "#{@name} is swimming"
  end
end

class Dog < Animal
  def speak
    "Woof!"
  end
end

class Duck < Animal
  include Flyable
  include Swimmable

  def speak
    "Quack!"
  end
end
# Usage
dog = Dog.new("Rex")
puts dog.speak      # "Woof!"
puts dog.move       # "Rex is moving"
duck = Duck.new("Donald")
puts duck.speak     # "Quack!"
puts duck.fly       # "Donald is flying"
puts duck.swim      # "Donald is swimming"
# Method lookup chain
puts Duck.ancestors
# => [Duck, Swimmable, Flyable, Animal, Object, Kernel, BasicObject]
```

</div>

<div markdown>

```python title="Multiple inheritance"
class Animal:
  def __init__(self, name):
      self.name = name

  def speak(self):
      return "Some generic animal sound"

  def move(self):
      return f"{self.name} is moving"


class FlyableMixin:
  def __init__(self, *args, **kwargs):
      super().__init__(*args, **kwargs)
      self.altitude = 0

  def fly(self):
      return f"{self.name} is flying"


class SwimmableMixin:
  def swim(self):
      return f"{self.name} is swimming"


class Dog(Animal):
  def speak(self):
      return "Woof!"


class Duck(FlyableMixin, SwimmableMixin, Animal):  # Multiple inheritance

  def speak(self):
      return "Quack!"
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
dog = Dog("Rex")
print(dog.speak())      # "Woof!"
print(dog.move())       # "Rex is moving"
duck = Duck("Donald")
print(duck.speak())     # "Quack!"
print(duck.fly())       # "Donald is flying"
print(duck.swim())      # "Donald is swimming"
# Method Resolution Order
print(Duck.__mro__)
# (<class '__main__.Duck'>, <class '__main__.FlyableMixin'>, 
#  <class '__main__.SwimmableMixin'>, <class '__main__.Animal'>, 
#  <class 'object'>)
# Abstract Base Classes (Python's interface-like feature)
from abc import ABC, abstractmethod


class Shape(ABC):
  @abstractmethod
  def area(self):
      pass

  @abstractmethod
  def perimeter(self):
      pass

  def description(self):  # Concrete method
      return f"This is a {self.__class__.__name__}"


class Rectangle(Shape):
  def __init__(self, width, height):
      self.width = width
      self.height = height

  def area(self):
      return self.width * self.height

  def perimeter(self):
      return 2 * (self.width + self.height)


# Cannot instantiate abstract class
# shape = Shape()  # TypeError
rect = Rectangle(10, 5)
print(rect.area())         # 50
print(rect.description())  # "This is a Rectangle"
```

</div>

</div>

### Key Differences: Inheritance

| Aspect | Ruby | Python |
|--------|------|--------|
| **Multiple inheritance** | Via modules only | Full multiple inheritance |
| **Mixins** | `include`/`extend` modules | Multiple inheritance |
| **Method lookup** | Ancestor chain | MRO algorithm |
| **Abstract classes** | Not built-in | `abc` module |
| **Interfaces** | Informal | Abstract Base Classes |
| **Super calls** | `super` | `super()` |

---

## Method Resolution and Super

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Method Resolution and Super**

</div>

<div markdown>

**Python Method Resolution and Super**

</div>

<div markdown>

```ruby
class GrandParent
  def greet
    "Hello from GrandParent"
  end

  def introduce
    "GrandParent: #{greet}"
  end
end

class Parent < GrandParent
  def greet
    "Hello from Parent"
  end

  def introduce
    "Parent: #{super} + #{greet}"
  end
end

class Child < Parent
  def greet
    "Hello from Child"
  end

  def introduce
    "Child: #{super} + #{greet}"
  end

  def full_introduction
    # Different super behaviors
    super             # Calls Parent#full_introduction with same arguments
    # super()         # Calls Parent#full_introduction with no arguments
    # super(arg)      # Calls Parent#full_introduction with specific arguments
  end
end

# Module method resolution
module A
  def test
    "A: #{super rescue 'end of chain'}"
  end
end

module B
  def test
    "B: #{super rescue 'end of chain'}"
  end
end

class TestClass
  include A
  include B  # B is closer to TestClass in ancestor chain

  def test
    "TestClass: #{super}"
  end
end
obj = TestClass.new
puts obj.test
# Output: "TestClass: B: A: end of chain"
puts TestClass.ancestors
# => [TestClass, B, A, Object, Kernel, BasicObject]
child = Child.new
puts child.introduce
# Output: "Child: Parent: GrandParent: Hello from Child + Hello from Child + Hello from Child"
```

</div>

<div markdown>

```python
class GrandParent:
  def greet(self):
      return "Hello from GrandParent"

  def introduce(self):
      return f"GrandParent: {self.greet()}"


class Parent(GrandParent):
  def greet(self):
      return "Hello from Parent"

  def introduce(self):
      return f"Parent: {super().introduce()} + {self.greet()}"


class Child(Parent):
  def greet(self):
      return "Hello from Child"

  def introduce(self):
      return f"Child: {super().introduce()} + {self.greet()}"


# Multiple inheritance method resolution
class A:
  def test(self):
      return "A"


class B:
  def test(self):
      return f"B: {super().test()}" if hasattr(super(), 'test') else "B: end of chain"


class C:
  def test(self):
      return f"C: {super().test()}" if hasattr(super(), 'test') else "C: end of chain"


class TestClass(B, C, A):  # MRO: TestClass -> B -> C -> A -> object

  def test(self):
      return f"TestClass: {super().test()}"


obj = TestClass()
print(obj.test())
# Output: "TestClass: B: C: A"
print(TestClass.__mro__)
# (<class '__main__.TestClass'>, <class '__main__.B'>, 
#  <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)
child = Child()
print(child.introduce())


# Output: "Child: Parent: GrandParent: Hello from Child + Hello from Child + Hello from Child"
# Cooperative multiple inheritance
class Base:
  def __init__(self, value):
      self.value = value
      print(f"Base.__init__({value})")


class MixinA:
  def __init__(self, *args, **kwargs):
      print("MixinA.__init__")
      super().__init__(*args, **kwargs)


class MixinB:
  def __init__(self, *args, **kwargs):
      print("MixinB.__init__")
      super().__init__(*args, **kwargs)


class Combined(MixinA, MixinB, Base):
  def __init__(self, value):
      print("Combined.__init__")
      super().__init__(value)
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
obj = Combined(42)
```

</div>

<div markdown>


</div>

<div markdown>

```text title="Output"
Combined.__init__
MixinA.__init__
MixinB.__init__
Base.__init__(42)
```

</div>

</div>

### Key Differences: Method Resolution

| Aspect | Ruby | Python |
|--------|------|--------|
| **Super behavior** | Automatic argument passing | Explicit `super()` call |
| **MRO algorithm** | Simple linearization | C3 linearization |
| **Multiple inheritance** | Module inclusion order | Left-to-right + depth-first |
| **Super without args** | `super` | `super()` |
| **Method lookup** | Ancestor chain | `__mro__` tuple |
| **Debugging** | `ancestors` method | `__mro__` attribute |

---

## Best Practices

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby OOP Best Practices**

</div>

<div markdown>

**Python OOP Best Practices**

</div>

<div markdown>

```ruby
# 1. Use modules for mixins, classes for objects
module NameComparable
  include Comparable

  def <=>(other)
    name <=> other.name
  end
end

class User
  include NameComparable
  attr_reader :name

  def initialize(name)
    @name = name
  end
end

# 2. Prefer composition over inheritance
class Car
  def initialize
    @engine = Engine.new
    @transmission = Transmission.new
  end

  def start
    @engine.start
  end
end

# 3. Use private methods for internal logic
class BankAccount
  def initialize(balance)
    @balance = balance
  end

  def withdraw(amount)
    return false unless can_withdraw?(amount)
    @balance -= amount
    log_transaction(:withdrawal, amount)
    true
  end

  private

  def can_withdraw?(amount)
    amount > 0 && amount <= @balance
  end

  def log_transaction(type, amount)
    # Logging logic
  end
end

# 4. Use class methods for alternative constructors
class User
  def self.from_email(email)
    name = email.split('@').first
    new(name, email)
  end

  def self.guest
    new("Guest", nil)
  end
end

# 5. Implement proper equality and hash methods
class Person
  attr_reader :name, :email

  def initialize(name, email)
    @name = name
    @email = email
  end

  def ==(other)
    other.is_a?(Person) && name == other.name && email == other.email
  end

  def eql?(other)
    self == other
  end

  def hash
    [name, email].hash
  end
end
```

</div>

<div markdown>

```python title="1. Use composition over inheritance"
from typing import Protocol


class Engine:
  def start(self):
      return "Engine started"


class Transmission:
  def shift(self, gear):
      return f"Shifted to gear {gear}"


class Car:
  def __init__(self):
      self._engine = Engine()
      self._transmission = Transmission()

  def start(self):
      return self._engine.start()


# 2. Use protocols for duck typing (Python 3.8+)
class Drawable(Protocol):
  def draw(self) -> str:
      ...


class Circle:
  def draw(self) -> str:
      return "Drawing circle"


class Square:
  def draw(self) -> str:
      return "Drawing square"


def render(shape: Drawable) -> str:
  return shape.draw()  # Works with any object that has draw()


# 3. Use properties for computed attributes and validation
class BankAccount:
  def __init__(self, balance: float):
      self._balance = balance
      self._transactions = []

  @property
  def balance(self) -> float:
      return self._balance

  @balance.setter
  def balance(self, value: float):
      if value < 0:
          raise ValueError("Balance cannot be negative")
      self._balance = value

  def withdraw(self, amount: float) -> bool:
      if not self._can_withdraw(amount):
          return False
      self._balance -= amount
      self._log_transaction("withdrawal", amount)
      return True

  def _can_withdraw(self, amount: float) -> bool:
      return amount > 0 and amount <= self._balance

  def _log_transaction(self, type_: str, amount: float):
      self._transactions.append((type_, amount))


# 4. Use class methods and static methods appropriately
class User:
  def __init__(self, name: str, email: str):
      self.name = name
      self.email = email

  @classmethod
  def from_email(cls, email: str):
      name = email.split('@')[0]
      return cls(name, email)

  @classmethod
  def guest(cls):
      return cls("Guest", "")

  @staticmethod
  def is_valid_email(email: str) -> bool:
      return "@" in email and "." in email


# 5. Implement proper equality and hash methods
class Person:
  def __init__(self, name: str, email: str):
      self.name = name
      self.email = email

  def __eq__(self, other):
      if not isinstance(other, Person):
          return NotImplemented
      return self.name == other.name and self.email == other.email

  def __hash__(self):
      return hash((self.name, self.email))

  def __repr__(self):
      return f"Person(name={self.name!r}, email={self.email!r})"


# 6. Use dataclasses for simple data containers (Python 3.7+)
from dataclasses import dataclass, field


@dataclass
class Product:
  name: str
  price: float
  tags: list[str] = field(default_factory=list)

  def __post_init__(self):
      if self.price < 0:
          raise ValueError("Price cannot be negative")


# 7. Use ABC for interfaces
from abc import ABC, abstractmethod


class PaymentProcessor(ABC):
  @abstractmethod
  def process_payment(self, amount: float) -> bool:
      pass

  @abstractmethod
  def refund_payment(self, transaction_id: str) -> bool:
      pass


class StripeProcessor(PaymentProcessor):
  def process_payment(self, amount: float) -> bool:
      # Stripe-specific implementation
      return True

  def refund_payment(self, transaction_id: str) -> bool:
      # Stripe-specific refund
      return True
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Summary

### Key Philosophical Differences

| Aspect | Ruby | Python |
|--------|------|--------|
| **Flexibility** | Extremely flexible, runtime modification | More structured, explicit |
| **Metaprogramming** | Built into the language core | Available but more explicit |
| **Multiple inheritance** | Via modules only | Full multiple inheritance |
| **Method lookup** | Simple ancestor chain | C3 linearization algorithm |
| **Privacy** | Enforced (`private`) | By convention (`_`, `__`) |
| **Duck typing** | Implicit and flexible | Explicit with protocols |

### When to Use Which Approach

**Choose Ruby's approach when:**

- You need maximum flexibility and runtime modification
- You're building DSLs or frameworks
- You prefer implicit behavior and magic methods
You want simple mixin patterns

**Choose Python's approach when:**

- You prefer explicit, readable code
- You need strong typing and tooling support
- You want predictable method resolution
- You're building large, maintainable applications

### Migration Tips

**Ruby to Python:**

- Replace modules with mixins or composition
- Use `@property` instead of `attr_accessor`
- Replace `method_missing` with `__getattr__`
Use multiple inheritance instead of `include`

**Python to Ruby:**

- Use modules instead of multiple inheritance
- Replace properties with `attr_accessor`
- Use `method_missing` for dynamic behavior
Leverage metaprogramming for flexibility

Both languages support powerful OOP paradigms, but Ruby emphasizes flexibility and metaprogramming while Python emphasizes explicitness and maintainability!
