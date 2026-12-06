# Meta-Programming

## Meta-Programming Philosophy

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby's Approach**

</div>

<div markdown>

**Python's Approach**

</div>

<div markdown>

```ruby
# Ruby: "Everything is an object, modify everything"
# Classes are open, modification is encouraged
# Monkey patching is common and accepted
class String
  def palindrome?
    self == self.reverse
  end
end
"racecar".palindrome?  # true
# Method missing is heavily used
class DynamicFinder
  def method_missing(method, *args)
    if method.to_s.start_with?('find_by_')
      field = method.to_s[8..-1]
      # Implementation here
    else
      super
    end
  end
end
```

</div>

<div markdown>

```python
# Python: "Explicit is better than implicit"
# Classes can be modified, but it's less common
# Prefer composition over modification
# Monkey patching possible but discouraged
def is_palindrome(self):
  return self == self[::-1]


# str.is_palindrome = is_palindrome  # TypeError: built-in types like str can't be patched
# "racecar".is_palindrome()  # only works on classes defined in Python, not built-ins
# Prefer explicit attribute access patterns
class DynamicFinder:
  def __getattr__(self, name):
      if name.startswith('find_by_'):
          field = name[8:]
          return lambda value: self._find_by(field, value)
      raise AttributeError(f"No attribute: {name}")
```

</div>

</div>

## Dynamic Method Invocation

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: send() and public_send()**

</div>

<div markdown>

**Python: getattr() and hasattr()**

</div>

<div markdown>

```ruby
class Calculator
  def add(a, b)
    a + b
  end
  
  private

  def secret_operation(a, b)
    a * b * 100
  end
end
calc = Calculator.new
# Public method calling
calc.send(:add, 5, 3)           # 8
calc.public_send(:add, 5, 3)    # 8
# Can call private methods with send
calc.send(:secret_operation, 2, 3)     # 600
# calc.public_send(:secret_operation, 2, 3)  # NoMethodError
# Check if method exists
calc.respond_to?(:add)              # true
calc.respond_to?(:secret_operation) # false (private)
calc.respond_to?(:secret_operation, true)  # true (include private)
```

</div>

<div markdown>

```python
class Calculator:
  def add(self, a, b):
      return a + b

  def _secret_operation(self, a, b):
      return a * b * 100


calc = Calculator()
# Dynamic method calling
result = getattr(calc, 'add')(5, 3)  # 8


# Safe method calling
def safe_call(obj, method_name, *args, **kwargs):
  if hasattr(obj, method_name):
      method = getattr(obj, method_name)
      if callable(method):
          return method(*args, **kwargs)
  raise AttributeError(f"No callable method: {method_name}")


result = safe_call(calc, 'add', 5, 3)  # 8
# Can call "private" methods (Python has no true privacy)
result = getattr(calc, '_secret_operation')(2, 3)  # 600
# Check if method exists
hasattr(calc, 'add')                # True
hasattr(calc, '_secret_operation')  # True
```

</div>

</div>

## Dynamic Method Creation

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: define_method and class_eval**

</div>

<div markdown>

**Python: setattr() and type()**

</div>

<div markdown>

```ruby
class User
  # Define getters and setters dynamically
  [:name, :email, :age].each do |attr|
    define_method(attr) do
      instance_variable_get("@#{attr}")
    end
    define_method("#{attr}=") do |value|
      instance_variable_set("@#{attr}", value)
    end
  end
  # Create query methods
  [:active, :admin, :verified].each do |state|
    define_method("#{state}?") do
      instance_variable_get("@#{state}") || false
    end
  end
end
# Using class_eval for more complex methods
User.class_eval do
  def full_info
    "#{name} (#{email}) - Age: #{age}"
  end
end
user = User.new
user.name = "Alice"
user.email = "alice@example.com"
user.age = 30
puts user.full_info  # "Alice (alice@example.com) - Age: 30"
```

</div>

<div markdown>

```python
class User:
  def __init__(self):
      pass


# Define getters and setters dynamically
def create_property(attr_name):
  def getter(self):
      return getattr(self, f"_{attr_name}", None)

  def setter(self, value):
      setattr(self, f"_{attr_name}", value)
  return property(getter, setter)


# Add properties dynamically
for attr in ['name', 'email', 'age']:
  setattr(User, attr, create_property(attr))


# Create query methods
def create_query_method(state):
  def query_method(self):
      return getattr(self, f"_{state}", False)
  return query_method


for state in ['active', 'admin', 'verified']:
  method_name = f"is_{state}"
  setattr(User, method_name, create_query_method(state))


# Add complex method
def full_info(self):
  return f"{self.name} ({self.email}) - Age: {self.age}"


setattr(User, 'full_info', full_info)
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
user = User()
user.name = "Alice"
user.email = "alice@example.com"
user.age = 30
print(user.full_info())  # "Alice (alice@example.com) - Age: 30"
```

</div>

</div>

### Python: Using `__init_subclass__` for Automatic Method Creation

```python
class ActiveRecordBase:
  """Base class that automatically creates methods based on class attributes"""

  def __init_subclass__(cls, **kwargs):
      super().__init_subclass__(**kwargs)
      # Auto-create finder methods for defined attributes
      if hasattr(cls, '_attributes'):
          for attr in cls._attributes:
              # Create find_by_attr method
              finder_name = f"find_by_{attr}"
              setattr(cls, finder_name, cls._create_finder(attr))
              # Create query method
              query_name = f"has_{attr}"
              setattr(cls, query_name, cls._create_query(attr))

  @classmethod
  def _create_finder(cls, attr):
      def finder(cls, value):
          return [obj for obj in cls._instances if getattr(obj, attr, None) == value]
      return classmethod(finder)

  @classmethod
  def _create_query(cls, attr):
      def query(self):
          return hasattr(self, attr) and getattr(self, attr) is not None
      return query

  def __init__(self):
      if not hasattr(self.__class__, '_instances'):
          self.__class__._instances = []
      self.__class__._instances.append(self)


class User(ActiveRecordBase):
  _attributes = ['name', 'email', 'role']

  def __init__(self, name=None, email=None, role=None):
      super().__init__()
      self.name = name
      self.email = email
      self.role = role


# Usage - methods are automatically created!
user1 = User("Alice", "alice@example.com", "admin")
user2 = User("Bob", "bob@example.com", "user")
# Auto-generated finder methods
admins = User.find_by_role("admin")  # [user1]
alices = User.find_by_name("Alice")  # [user1]
# Auto-generated query methods
print(user1.has_name())  # True
print(user1.has_role())  # True
```

## Class Modification at Runtime

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Open Classes and Modules**

</div>

<div markdown>

**Python: Class Modification and Mixins**

</div>

<div markdown>

```ruby
# Ruby: Classes are always open
class String
  def titleize
    self.split.map(&:capitalize).join(' ')
  end

  def to_slug
    self.downcase.gsub(/[^a-z0-9]+/, '-').gsub(/-+/, '-').delete_prefix('-').delete_suffix('-')
  end
end
"hello world".titleize  # "Hello World"
"Hello World!".to_slug  # "hello-world"
# Conditionally add methods
class Array
  unless method_defined?(:second)
    def second
      self[1]
    end
  end
  def third
    self[2]
  end if RUBY_VERSION >= "2.0"
end
[1, 2, 3, 4].second  # 2
[1, 2, 3, 4].third   # 3
# Module inclusion for shared behavior
module Trackable
  def self.included(base)
    base.extend(ClassMethods)
  end

  module ClassMethods
    def track_method(method_name)
      alias_method "#{method_name}_without_tracking", method_name
      define_method(method_name) do |*args|
        puts "Calling #{method_name} on #{self.class}"
        result = send("#{method_name}_without_tracking", *args)
        puts "Finished #{method_name}"
        result
      end
    end
  end
end

class User
  include Trackable
  def greet(name)
    "Hello, #{name}!"
  end
  track_method :greet
end
user = User.new
user.greet("Alice")  # Logs method call
```

</div>

<div markdown>

```python
# Python: Classes can be modified but it's discouraged
# Instead, use composition, inheritance, or decorators
# Monkey patching (discouraged)
def titleize(self):
  return ' '.join(word.capitalize() for word in self.split())


def to_slug(self):
  import re
  return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', self.lower())).strip('-')


# str.titleize = titleize  # TypeError: built-in types like str can't be patched
# str.to_slug = to_slug
# "hello world".titleize()
# "Hello World!".to_slug()
# Better approach: Helper functions or custom classes
class StringUtils:
  @staticmethod
  def titleize(text):
      return ' '.join(word.capitalize() for word in text.split())

  @staticmethod
  def to_slug(text):
      import re
      return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', text.lower())).strip('-')


# Or extend with inheritance
class EnhancedStr(str):
  def titleize(self):
      return ' '.join(word.capitalize() for word in self.split())

  def to_slug(self):
      import re
      return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', self.lower())).strip('-')


text = EnhancedStr("hello world")
print(text.titleize())  # "Hello World"


# Mixin pattern for shared behavior
class TrackableMixin:
  def __init_subclass__(cls, **kwargs):
      super().__init_subclass__(**kwargs)
      # Automatically wrap methods marked for tracking
      for attr_name in dir(cls):
          attr = getattr(cls, attr_name)
          if hasattr(attr, '_track_calls'):
              setattr(cls, attr_name, cls._wrap_with_tracking(attr, attr_name))

  @classmethod
  def _wrap_with_tracking(cls, method, method_name):
      def wrapper(self, *args, **kwargs):
          print(f"Calling {method_name} on {self.__class__.__name__}")
          result = method(self, *args, **kwargs)
          print(f"Finished {method_name}")
          return result
      return wrapper


def track_calls(func):
  """Decorator to mark methods for tracking"""
  func._track_calls = True
  return func


class User(TrackableMixin):
  @track_calls
  def greet(self, name):
      return f"Hello, {name}!"


user = User()
user.greet("Alice")  # Logs method call
```

</div>

</div>

## Method Missing and Attribute Access

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: method_missing**

</div>

<div markdown>

**Python: `__getattr__` and setattr**

</div>

<div markdown>

```ruby
class DynamicConfig
  def initialize
    @config = {}
  end

  def method_missing(method, *args)
    method_str = method.to_s
    if method_str.end_with?('=')
      # Setter: config.database_url = "..."
      key = method_str.chomp('=')
      @config[key] = args.first
    elsif method_str.end_with?('?')
      # Query: config.debug?
      key = method_str.chomp('?')
      !!@config[key]
    else
      # Getter: config.database_url
      @config[method_str]
    end
  end

  def respond_to_missing?(method, include_private = false)
    true  # Accept any method
  end
end
config = DynamicConfig.new
config.database_url = "postgres://localhost/mydb"
config.debug = true
puts config.database_url  # "postgres://localhost/mydb"
puts config.debug?        # true
puts config.unknown       # nil
```

</div>

<div markdown>

```python
class DynamicConfig:
  def __init__(self):
      self._config = {}

  def __getattr__(self, name):
      # Called when attribute doesn't exist
      if name.startswith('_'):
          raise AttributeError(f"'{name}' not found")
      if name.startswith('is_') or name.startswith('has_'):
          # Query methods: config.is_debug, config.has_database
          key = name[3:] if name.startswith('is_') else name[4:]
          return lambda: bool(self._config.get(key))
      else:
          # Regular getters: config.database_url
          return self._config.get(name)

  def __setattr__(self, name, value):
      # Called for all attribute assignments
      if name.startswith('_'):
          # Private attributes go to instance dict
          super().__setattr__(name, value)
      else:
          # Public attributes go to config
          if not hasattr(self, '_config'):
              super().__setattr__('_config', {})
          self._config[name] = value

  def __dir__(self):
      # For introspection and tab completion
      return list(self._config.keys()) + ['_config']


config = DynamicConfig()
config.database_url = "postgres://localhost/mydb"
config.debug = True
print(config.database_url)  # "postgres://localhost/mydb"
print(config.is_debug())    # True
print(config.unknown)       # None


# Alternative: More explicit approach
class ExplicitDynamicConfig:
  def __init__(self):
      self._config = {}

  def set(self, key, value):
      self._config[key] = value
      return self

  def get(self, key, default=None):
      return self._config.get(key, default)

  def is_set(self, key):
      return key in self._config and bool(self._config[key])

  def __getattr__(self, name):
      if name in self._config:
          return self._config[name]
      raise AttributeError(f"Config key '{name}' not found")


config = ExplicitDynamicConfig()
config.set('database_url', 'postgres://localhost/mydb')
config.set('debug', True)
print(config.get('database_url'))  # "postgres://localhost/mydb"
print(config.is_set('debug'))      # True
print(config.database_url)         # "postgres://localhost/mydb"
```

</div>

</div>

## Decorators vs Ruby Hooks

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Method Hooks and Callbacks**

</div>

<div markdown>

**Python: Decorators and Metaclasses**

</div>

<div markdown>

```ruby
class User
  def self.method_added(method_name)
    puts "Method #{method_name} was added to #{self}"
  end

  def self.before_method(method_name, &block)
    alias_method "#{method_name}_without_before", method_name
    define_method(method_name) do |*args|
      instance_eval(&block)
      send("#{method_name}_without_before", *args)
    end
  end

  def self.after_method(method_name, &block)
    alias_method "#{method_name}_without_after", method_name
    define_method(method_name) do |*args|
      result = send("#{method_name}_without_after", *args)
      instance_eval(&block)
      result
    end
  end

  def greet(name)
    "Hello, #{name}!"
  end
  before_method :greet do
    puts "About to greet someone"
  end
  after_method :greet do
    puts "Just greeted someone"
  end
end
user = User.new
user.greet("Alice")
# Output:
# About to greet someone
# Just greeted someone
```

</div>

<div markdown>

```python
import functools
from typing import Callable, Any


# Basic decorators
def before(before_func):
  def decorator(func):
      @functools.wraps(func)
      def wrapper(*args, **kwargs):
          before_func(*args, **kwargs)
          return func(*args, **kwargs)
      return wrapper
  return decorator


def after(after_func):
  def decorator(func):
      @functools.wraps(func)
      def wrapper(*args, **kwargs):
          result = func(*args, **kwargs)
          after_func(*args, **kwargs)
          return result
      return wrapper
  return decorator


def log_before(*args, **kwargs):
  print("About to greet someone")


def log_after(*args, **kwargs):
  print("Just greeted someone")


class User:
  @before(log_before)
  @after(log_after)
  def greet(self, name):
      return f"Hello, {name}!"


user = User()
user.greet("Alice")
```

</div>

<div markdown>


</div>

<div markdown>

```text title="Output"
About to greet someone
Just greeted someone
More sophisticated: Metaclass for automatic decoration
```

</div>

<div markdown>


</div>

<div markdown>

```python
class TrackedMethodsMeta(type):
  def __new__(mcs, name, bases, namespace, **kwargs):
      # Automatically wrap methods marked for tracking
      for attr_name, attr_value in namespace.items():
          if callable(attr_value) and hasattr(attr_value, '_track'):
              namespace[attr_name] = mcs._wrap_method(attr_value, attr_name)
      return super().__new__(mcs, name, bases, namespace)

  @staticmethod
  def _wrap_method(method, method_name):
      @functools.wraps(method)
      def wrapper(*args, **kwargs):
          print(f"Calling {method_name}")
          result = method(*args, **kwargs)
          print(f"Finished {method_name}")
          return result
      return wrapper


def track_method(func):
  """Decorator to mark methods for automatic tracking"""
  func._track = True
  return func


class User(metaclass=TrackedMethodsMeta):
  @track_method
  def greet(self, name):
      return f"Hello, {name}!"

  @track_method
  def farewell(self, name):
      return f"Goodbye, {name}!"


user = User()
user.greet("Alice")     # Logs method call
user.farewell("Bob")    # Logs method call


# Class decorator approach (more Pythonic)
def add_method_tracking(cls):
  """Class decorator to add method tracking to all marked methods"""
  for attr_name in dir(cls):
      attr = getattr(cls, attr_name)
      if callable(attr) and hasattr(attr, '_track'):
          wrapped = TrackedMethodsMeta._wrap_method(attr, attr_name)
          setattr(cls, attr_name, wrapped)
  return cls


@add_method_tracking
class TrackedUser:
  @track_method
  def greet(self, name):
      return f"Hello, {name}!"
```

</div>

</div>

## Metaclasses vs Singleton Classes

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: Singleton Classes and class << self**

</div>

<div markdown>

**Python: Metaclasses and Dynamic Class Creation**

</div>

<div markdown>

```ruby
class User
  # Class methods defined in singleton class
  class << self
    def find_by_email(email)
      # Implementation
      puts "Finding user by email: #{email}"
    end

    def create_admin(name, email)
      user = new
      user.name = name
      user.email = email
      user.role = 'admin'
      user
    end
  end
  attr_accessor :name, :email, :role
  # Add methods to singleton class of instances
  def make_admin
    class << self
      def admin?
        true
      end

      def can_delete_users?
        true
      end
    end
    self.role = 'admin'
  end
end
# Class methods
User.find_by_email("alice@example.com")
admin = User.create_admin("Alice", "alice@example.com")
# Instance-specific methods
user = User.new
user.name = "Bob"
user.make_admin
puts user.admin?           # true
puts user.can_delete_users? # true
# Another user won't have these methods
other_user = User.new
# other_user.admin?  # NoMethodError
```

</div>

<div markdown>

```python title="Metaclass approach"
class UserMeta(type):
  """Metaclass that adds automatic finder methods"""

  def __new__(mcs, name, bases, namespace, **kwargs):
      # Add class methods automatically
      cls = super().__new__(mcs, name, bases, namespace)
      # Auto-generate finder methods for attributes
      if '_findable_attributes' in namespace:
          for attr in namespace['_findable_attributes']:
              finder_name = f"find_by_{attr}"
              setattr(cls, finder_name, mcs._create_finder(attr))
      return cls

  @staticmethod
  def _create_finder(attr):
      def finder(cls, value):
          print(f"Finding {cls.__name__} by {attr}: {value}")
          # Implementation would go here
          return f"Found by {attr}={value}"
      return classmethod(finder)

  def create_admin(cls, name, email):
      """Class method added to all User classes"""
      instance = cls()
      instance.name = name
      instance.email = email
      instance.role = 'admin'
      return instance


class User(metaclass=UserMeta):
  _findable_attributes = ['email', 'name', 'role']

  def __init__(self):
      self.name = None
      self.email = None
      self.role = 'user'

  def make_admin(self):
      """Add instance-specific methods dynamically"""
      self.role = 'admin'
      # Add methods to this specific instance
      self.admin = lambda: True
      self.can_delete_users = lambda: True
      # Or more sophisticated approach
      self.__class__ = type(
          f"{self.__class__.__name__}Admin",
          (self.__class__,),
          {
              'admin': lambda self: True,
              'can_delete_users': lambda self: True,
          }
      )


# Auto-generated class methods
User.find_by_email("alice@example.com")  # "Finding User by email: alice@example.com"
User.find_by_name("Alice")               # "Finding User by name: Alice"
# Class method from metaclass
admin = User.create_admin("Alice", "alice@example.com")
print(admin.name, admin.role)  # Alice admin
# Instance-specific methods
user = User()
user.name = "Bob"
user.make_admin()
print(user.admin())            # True
print(user.can_delete_users()) # True


# Alternative: More Pythonic approach with composition
class AdminMixin:
  def admin(self):
      return True

  def can_delete_users(self):
      return True


class User:
  def __init__(self):
      self.name = None
      self.email = None
      self.role = 'user'

  def make_admin(self):
      self.role = 'admin'
      # Mix in admin methods
      for attr in dir(AdminMixin):
          if not attr.startswith('_'):
              method = getattr(AdminMixin, attr)
              setattr(self, attr, method.__get__(self, self.__class__))


user = User()
user.make_admin()
print(user.admin())  # True
```

</div>

</div>

## Property and Attribute Control

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: attr_accessor, attr_reader, attr_writer**

</div>

<div markdown>

**Python: Property Decorators and Descriptors**

</div>

<div markdown>

```ruby
class User
  # Basic attributes
  attr_accessor :name, :email
  attr_reader :id
  attr_writer :password
  # Custom getter with validation
  def age
    @age
  end

  def age=(value)
    raise ArgumentError, "Age must be positive" if value < 0
    @age = value
  end

  # Virtual attributes
  def full_name
    "#{first_name} #{last_name}"
  end

  def full_name=(name)
    parts = name.split(' ', 2)
    self.first_name = parts.first
    self.last_name = parts.last || ''
  end
  
  private

  attr_accessor :first_name, :last_name
end
user = User.new
user.name = "Alice"
user.full_name = "Alice Johnson"
puts user.full_name  # "Alice Johnson"
```

</div>

<div markdown>

```python
class User:
  def __init__(self):
      self._name = None
      self._email = None
      self._id = None
      self._age = None
      self._first_name = None
      self._last_name = None

  # Basic property with getter/setter
  @property
  def name(self):
      return self._name

  @name.setter
  def name(self, value):
      self._name = value

  # Read-only property
  @property
  def id(self):
      return self._id

  # Write-only property (using custom setter)
  def set_password(self, password):
      # Hash and store password
      import hashlib, os
      salt = os.urandom(16)
      self._password_hash = salt + hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)

  # Property with validation
  @property
  def age(self):
      return self._age

  @age.setter
  def age(self, value):
      if value < 0:
          raise ValueError("Age must be positive")
      self._age = value

  # Virtual property (computed)
  @property
  def full_name(self):
      if self._first_name and self._last_name:
          return f"{self._first_name} {self._last_name}"
      return None

  @full_name.setter
  def full_name(self, name):
      parts = name.split(' ', 1)
      self._first_name = parts[0]
      self._last_name = parts[1] if len(parts) > 1 else ''


# Advanced: Custom descriptor for reusable validation
class ValidatedAttribute:
  def __init__(self, validator=None, default=None):
      self.validator = validator
      self.default = default
      self.private_name = None

  def __set_name__(self, owner, name):
      self.private_name = f'_{name}'

  def __get__(self, obj, objtype=None):
      if obj is None:
          return self
      return getattr(obj, self.private_name, self.default)

  def __set__(self, obj, value):
      if self.validator:
          self.validator(value)
      setattr(obj, self.private_name, value)


# Validators
def positive_number(value):
  if value < 0:
      raise ValueError("Must be positive")


def non_empty_string(value):
  if not value or not value.strip():
      raise ValueError("Cannot be empty")


class Product:
  name = ValidatedAttribute(non_empty_string)
  price = ValidatedAttribute(positive_number, default=0.0)

  def __init__(self, name=None, price=None):
      if name:
          self.name = name
      if price is not None:
          self.price = price


product = Product()
product.name = "Widget"
product.price = 19.99
print(product.name, product.price)  # Widget 19.99
# product.price = -1  # ValueError: Must be positive
```

</div>

</div>

## DSL Creation Patterns

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: DSL with method_missing and blocks**

</div>

<div markdown>

**Python: DSL with Context Managers and Metaclasses**

</div>

<div markdown>

```ruby
class RouteBuilder
  def initialize
    @routes = []
  end

  def get(path, &block)
    @routes << { method: 'GET', path: path, handler: block }
  end

  def post(path, &block)
    @routes << { method: 'POST', path: path, handler: block }
  end

  def method_missing(method, path, &block)
    @routes << { method: method.upcase, path: path, handler: block }
  end

  def routes
    @routes
  end
end

def build_routes(&block)
  builder = RouteBuilder.new
  builder.instance_eval(&block)
  builder.routes
end
# DSL Usage
routes = build_routes do
  get '/users' do
    "List users"
  end
  post '/users' do
    "Create user"
  end
  put '/users/:id' do
    "Update user"
  end
  delete '/users/:id' do  # method_missing handles this
    "Delete user"
  end
end
routes.each do |route|
  puts "#{route[:method]} #{route[:path]}"
end
```

</div>

<div markdown>

```python
from typing import Callable
import functools


class RouteBuilder:
  def __init__(self):
      self.routes: list[dict] = []

  def get(self, path: str):
      return self._route_decorator('GET', path)

  def post(self, path: str):
      return self._route_decorator('POST', path)

  def put(self, path: str):
      return self._route_decorator('PUT', path)

  def delete(self, path: str):
      return self._route_decorator('DELETE', path)

  def _route_decorator(self, method: str, path: str):
      def decorator(func: Callable):
          self.routes.append({
              'method': method,
              'path': path,
              'handler': func
          })
          return func
      return decorator

  def __getattr__(self, method_name: str):
      # Handle any HTTP method dynamically
      return lambda path: self._route_decorator(method_name.upper(), path)


# Context manager approach
class RouteDSL:
  def __init__(self):
      self.builder = RouteBuilder()

  def __enter__(self):
      return self.builder

  def __exit__(self, exc_type, exc_val, exc_tb):
      pass


# Usage with context manager
with RouteDSL() as routes:
  @routes.get('/users')
  def list_users():
      return "List users"

  @routes.post('/users')
  def create_user():
      return "Create user"

  @routes.put('/users/:id')
  def update_user():
      return "Update user"

  @routes.patch('/users/:id')  # Dynamic method
  def patch_user():
      return "Patch user"
for route in routes.routes:
  print(f"{route['method']} {route['path']}")


# Alternative: More Pythonic fluent interface
class FluentRouteBuilder:
  def __init__(self):
      self.routes = []
      self._current_method = None
      self._current_path = None

  def get(self, path):
      self._current_method = 'GET'
      self._current_path = path
      return self

  def post(self, path):
      self._current_method = 'POST'
      self._current_path = path
      return self

  def to(self, handler):
      self.routes.append({
          'method': self._current_method,
          'path': self._current_path,
          'handler': handler
      })
      return self

  def __call__(self, handler):
      return self.to(handler)


# Fluent usage
builder = FluentRouteBuilder()
(builder
.get('/users')
.to(lambda: "List users")
.post('/users')
.to(lambda: "Create user"))


# Or as decorator
@builder.get('/profile')
def get_profile():
  return "Get profile"


for route in builder.routes:
  print(f"{route['method']} {route['path']}")
```

</div>

</div>

## Code Generation and Eval

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: eval, class_eval, instance_eval**

</div>

<div markdown>

**Python: exec, eval, and type()**

</div>

<div markdown>

```ruby
# String evaluation
code = "puts 'Hello from eval'"
eval(code)  # Hello from eval
# Dynamic class creation
User = Class.new do
  attr_accessor :name, :email
  def initialize(name, email)
    @name = name
    @email = email
  end

  def greet
    "Hello, I'm #{@name}"
  end
end
# Class evaluation
User.class_eval do
  def farewell
    "Goodbye from #{@name}"
  end
end
# Instance evaluation
user = User.new("Alice", "alice@example.com")
user.instance_eval do
  def custom_method
    "Custom method for #{@name}"
  end
end
puts user.greet           # Hello, I'm Alice
puts user.farewell        # Goodbye from Alice
puts user.custom_method   # Custom method for Alice
# Code generation with ERB
require 'erb'
template = ERB.new(<<~'TEMPLATE')
class <%= class_name %>
  <% attributes.each do |attr| %>
  attr_accessor :<%= attr %>
  <% end %>
  def initialize(<%= attributes.map { |a| "#{a}=nil" }.join(', ') %>)
    <% attributes.each do |attr| %>
    @<%= attr %> = <%= attr %>
    <% end %>
  end
end
TEMPLATE
class_name = "Product"
attributes = ["name", "price", "description"]
generated_code = template.result(binding)
eval(generated_code)
product = Product.new("Widget", 19.99, "A useful widget")
puts product.name  # Widget
```

</div>

<div markdown>

```python
import textwrap
# String evaluation (discouraged for security)
code = "print('Hello from exec')"
exec(code)  # Hello from exec


# Dynamic class creation with type()
def __init__(self, name, email):
  self.name = name
  self.email = email


def greet(self):
  return f"Hello, I'm {self.name}"


User = type('User', (), {
  '__init__': __init__,
  'greet': greet,
})


# Add methods to existing class
def farewell(self):
  return f"Goodbye from {self.name}"


User.farewell = farewell
user = User("Alice", "alice@example.com")
print(user.greet())     # Hello, I'm Alice
print(user.farewell())  # Goodbye from Alice


# Code generation with templates
class ClassGenerator:
  @staticmethod
  def generate_class(class_name: str, attributes: list[str]) -> str:
      template = textwrap.dedent("""
      class {class_name}:
          def __init__(self, {init_params}):
              {init_body}
          {properties}
          def __repr__(self):
              return f"{class_name}({repr_params})"
      """)
      init_params = ', '.join(f"{attr}=None" for attr in attributes)
      init_body = '\n        '.join(f"self.{attr} = {attr}" for attr in attributes)
      properties = '\n    '.join(
          textwrap.dedent(f"""
          @property
          def {attr}(self):
              return self._{attr}
          @{attr}.setter
          def {attr}(self, value):
              self._{attr} = value
          """).strip().replace('\n', '\n    ')
          for attr in attributes
      )
      repr_params = ', '.join(f"{attr}={{self.{attr}!r}}" for attr in attributes)
      return template.format(
          class_name=class_name,
          init_params=init_params,
          init_body=init_body,
          properties=properties,
          repr_params=repr_params
      )
  @staticmethod
  def create_class(class_name: str, attributes: list[str]) -> type:
      code = ClassGenerator.generate_class(class_name, attributes)
      namespace = {}
      exec(code, namespace)
      return namespace[class_name]
# Generate and create class
ProductClass = ClassGenerator.create_class("Product", ["name", "price", "description"])
product = ProductClass("Widget", 19.99, "A useful widget")
print(product)  # Product(name='Widget', price=19.99, description='A useful widget')
# More Pythonic: Using dataclasses or attrs
from dataclasses import dataclass, field
def create_dataclass(class_name: str, attributes: list[str]):
  """More Pythonic approach using dataclasses"""
  annotations = {attr: str | None for attr in attributes}
  defaults = {attr: None for attr in attributes}
  return dataclass(
      type(class_name, (), {
          '__annotations__': annotations,
          **defaults
      })
  )
# Create class with dataclass
ProductDataClass = create_dataclass("ProductData", ["name", "price", "description"])
product_data = ProductDataClass(name="Widget", price="19.99")
print(product_data)  # ProductData(name='Widget', price='19.99', description=None)
```

</div>

</div>

## Real-World Examples

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby: ActiveRecord-style ORM**

</div>

<div markdown>

**Python: ActiveRecord-style ORM**

</div>

<div markdown>

```ruby
class ActiveRecord
  def self.inherited(subclass)
    subclass.instance_variable_set(:@table_name, subclass.name.downcase + 's')
    subclass.instance_variable_set(:@attributes, [])
  end

  def self.attribute(name, type = :string)
    @attributes << { name: name, type: type }
    # Create getter
    define_method(name) do
      instance_variable_get("@#{name}")
    end
    # Create setter
    define_method("#{name}=") do |value|
      instance_variable_set("@#{name}", value)
    end
    # Create query method for boolean attributes
    if type == :boolean
      define_method("#{name}?") do
        !!instance_variable_get("@#{name}")
      end
    end
  end

  def self.find_by(conditions)
    puts "Finding in #{@table_name} where #{conditions}"
    # Database query implementation
  end

  def self.method_missing(method, *args)
    if method.to_s.start_with?('find_by_')
      field = method.to_s[8..-1]
      attribute_names = @attributes.map { |a| a[:name].to_s }
      if attribute_names.include?(field)
        puts "Finding by #{field}: #{args.first}"
        # Implementation
      else
        super
      end
    else
      super
    end
  end
end

class User < ActiveRecord
  attribute :name, :string
  attribute :email, :string
  attribute :age, :integer
  attribute :active, :boolean
end
user = User.new
user.name = "Alice"
user.active = true
puts user.name       # Alice
puts user.active?    # true
User.find_by_name("Alice")    # Finding by name: Alice
User.find_by_email("alice@example.com")  # Finding by email: alice@example.com
```

</div>

<div markdown>

```python
import inspect


class ActiveRecordMeta(type):
  """Metaclass for ActiveRecord functionality"""

  def __new__(mcs, name, bases, namespace, **kwargs):
      # Set up table name
      if name != 'ActiveRecord':
          table_name = kwargs.get('table_name', f"{name.lower()}s")
          namespace['_table_name'] = table_name
          namespace['_attributes'] = {}
      cls = super().__new__(mcs, name, bases, namespace)
      # Process attribute definitions
      if hasattr(cls, '_attribute_definitions'):
          for attr_name, attr_type in cls._attribute_definitions.items():
              mcs._create_attribute_methods(cls, attr_name, attr_type)
      return cls

  @staticmethod
  def _create_attribute_methods(cls, attr_name: str, attr_type: str):

      # Create getter
      def getter(self):
          return getattr(self, f'_{attr_name}', None)

      # Create setter
      def setter(self, value):
          setattr(self, f'_{attr_name}', value)
      # Create property
      setattr(cls, attr_name, property(getter, setter))
      # Create query method for boolean attributes
      if attr_type == 'boolean':
          def query_method(self):
              return bool(getattr(self, f'_{attr_name}', False))
          setattr(cls, f'is_{attr_name}', query_method)

  def __getattr__(cls, name):
      # Handle find_by_* methods
      if name.startswith('find_by_'):
          field = name[8:]
          if hasattr(cls, field):
              def finder(value):
                  print(f"Finding in {cls._table_name} where {field} = {value}")
                  # Database query implementation would go here
                  return f"Found by {field}={value}"
              return finder
      raise AttributeError(f"'{cls.__name__}' has no attribute '{name}'")


class ActiveRecord(metaclass=ActiveRecordMeta):
  """Base ActiveRecord class"""

  def __init__(self, **kwargs):
      for key, value in kwargs.items():
          if hasattr(self, key):
              setattr(self, key, value)

  @classmethod
  def find_by(cls, **conditions):
      condition_str = ', '.join(f"{k}={v}" for k, v in conditions.items())
      print(f"Finding in {cls._table_name} where {condition_str}")
      return f"Found with conditions: {conditions}"

  def save(self):
      print(f"Saving {self.__class__.__name__} to {self._table_name}")
      return True

  def __repr__(self):
      attrs = []
      for attr_name in dir(self):
          if not attr_name.startswith('_') and not callable(getattr(self, attr_name)):
              value = getattr(self, attr_name)
              if value is not None:
                  attrs.append(f"{attr_name}={value!r}")
      return f"{self.__class__.__name__}({', '.join(attrs)})"


# Define User model
class User(ActiveRecord, table_name='users'):
  _attribute_definitions = {
      'name': 'string',
      'email': 'string',
      'age': 'integer',
      'active': 'boolean'
  }
```

</div>

<div markdown>


</div>

<div markdown>

```python title="Usage"
user = User(name="Alice", email="alice@example.com", active=True)
print(user)  # User(active=True, email='alice@example.com', name='Alice')
print(user.is_active())  # True
# Dynamic finder methods
User.find_by_name("Alice")  # Finding in users where name = Alice
User.find_by_email("alice@example.com")  # Finding in users where email = alice@example.com
# Standard find_by
User.find_by(name="Alice", active=True)  # Finding in users where name=Alice, active=True
user.save()  # Saving User to users


# Alternative: More Pythonic approach with descriptors
class AttributeDescriptor:
  def __init__(self, attr_type='string'):
      self.attr_type = attr_type
      self.private_name = None

  def __set_name__(self, owner, name):
      self.private_name = f'_{name}'

  def __get__(self, obj, objtype=None):
      if obj is None:
          return self
      return getattr(obj, self.private_name, None)

  def __set__(self, obj, value):
      setattr(obj, self.private_name, value)


class PythonicActiveRecord:
  name = AttributeDescriptor('string')
  email = AttributeDescriptor('string')
  age = AttributeDescriptor('integer')
  active = AttributeDescriptor('boolean')

  def __init__(self, **kwargs):
      for key, value in kwargs.items():
          if hasattr(self, key):
              setattr(self, key, value)

  def is_active(self):
      return bool(self.active)


pythonic_user = PythonicActiveRecord(name="Bob", active=True)
print(pythonic_user.name)        # Bob
print(pythonic_user.is_active()) # True
```

</div>

</div>

## Key Takeaways: Ruby vs Python Meta-Programming

### Philosophy Differences

- **Ruby**: "Make the impossible possible" - maximum flexibility
- **Python**: "Make the common case easy" - practical meta-programming

### When to Use Each Approach

| Scenario                 | Ruby Approach            | Python Approach             |
| ------------------------ | ------------------------ | --------------------------- |
| **Dynamic method calls** | `send()`                 | `getattr()`                 |
| **Missing methods**      | `method_missing`         | `__getattr__`               |
| **Class modification**   | Open classes             | Inheritance/composition     |
| **Method hooks**         | `method_added`           | Decorators/metaclasses      |
| **DSL creation**         | Blocks + `instance_eval` | Context managers/decorators |
| **Code generation**      | ERB + `eval`             | Templates + `exec`/`type()` |

### Best Practices for Python Meta-Programming

1. **Prefer explicit over implicit** - Use descriptors over `__getattr__` when possible

2. **Use decorators for cross-cutting concerns** - logging, caching, validation

3. **Metaclasses are advanced** - Usually class decorators or `__init_subclass__` suffice

4. **Document dynamic behavior** - Meta-programming can be hard to understand

5. **Consider maintainability** - Simple code is often better than clever code

Meta-programming in Python is powerful but should be used judiciously. The goal is to reduce boilerplate and improve expressiveness while maintaining code clarity and debuggability.
