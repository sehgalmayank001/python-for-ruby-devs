# PEP 8 Style Guide

## Whitespace Guidelines

### 1. Indentation

- **Use spaces instead of tabs**
**Continuations should be indented by four extra spaces**

```python title="✅ Good - line continuation with extra 4 spaces"
def send_notification_email(user_email, subject, template_name,
                         context_data, priority_level):
  """Send notification email with given parameters."""
  pass
```

```python title="✅ Good - using parentheses for natural line breaking"
user_permissions = (
  Permission.READ | Permission.WRITE |
  Permission.DELETE | Permission.ADMIN
)
```

```python title="✅ Good - long conditional statements"
if (user.is_authenticated and user.has_permission('read') and

      user.subscription.is_active and not user.is_banned):

  allow_access = True
```

```python title="❌ Bad - line too long"
def send_notification_email(user_email, subject, template_name, context_data, priority_level, additional_headers):

  pass
```

### 2. Line Length

- **Lines should be 79 characters in length or less**
**Continuations should be indented by four extra spaces**

```python title="✅ Good - line continuation with extra 4 spaces"
def send_notification_email(user_email, subject, template_name,
                         context_data, priority_level):
  """Send notification email with given parameters."""
  pass
```

```python title="✅ Good - using parentheses for natural line breaking"
user_permissions = (
  Permission.READ | Permission.WRITE |
  ermission.DELETE | Permission.ADMIN

)
```

```python title="✅ Good - long conditional statements"
if (user.is_authenticated and user.has_permission('read') and

      user.subscription.is_active and not user.is_banned):

  allow_access = True
```

```python title="❌ Bad - line too long"
def send_notification_email(user_email, subject, template_name, context_data, priority_level, additional_headers):

  pass
```

### 3. Blank Lines

- **Functions and classes should be separated by two blank lines**
**Methods within a class should be separated by one blank line**

```python title="✅ Good"
class UserManager:
  """Manages user operations."""

  def __init__(self):
      self.users = []

  def add_user(self, user):
      """Add a user to the collection."""
      self.users.append(user)

  def remove_user(self, user_id):
      """Remove a user by ID."""
      self.users = [u for u in self.users if u.id != user_id]


class EmailService:  # Two blank lines between classes
  """Handles email operations."""

  def send_email(self, recipient, message):
      """Send an email."""
      pass


def standalone_function():  # Two blank lines before standalone functions
  """A standalone utility function."""
  return "Hello"
```

### 4. Dictionary Whitespace

- **No whitespace between key and colon**
**Single space before value if on same line**

```python title="✅ Good"
user_data = {
  'name': 'John Doe',
  'email': 'john@example.com',
  'age': 30,
  'is_active': True,
  'permissions': ['read', 'write']
}
```

```python title="✅ Good - inline dictionary"
config = {'debug': True, 'timeout': 30}
```

```python title="❌ Bad"
user_data = {
  'name' : 'John Doe',        # Space before colon
  'email':'john@example.com', # No space after colon
  'age'  :   30,             # Inconsistent spacing
}
```

### 5. Variable Assignment
**One space before and after the = operator**

```python title="✅ Good"
user_name = 'Alice'
total_count = len(users)
is_valid = check_validation(data)
result = calculate_total(price, tax_rate)
```

```python title="❌ Bad"
user_name='Alice'              # No spaces around =
total_count =len(users)        # No space before =
is_valid= check_validation(data)  # No space after =
```

### 6. Type Annotations

- **No separation between variable name and colon**
**Use space before type information**

```python title="✅ Good"
def calculate_total(price: float, tax_rate: float) -> float:
  """Calculate total price including tax."""
  return price * (1 + tax_rate)


def process_users(users: list[User]) -> dict[str, int]:
  """Process a list of users and return statistics."""
  return {'processed': len(users)}


class UserService:
  def __init__(self, database_url: str) -> None:
      self.db_url: str = database_url
      self.connection_count: int = 0
```

```python title="❌ Bad"
def calculate_total(price : float, tax_rate: float)->float:  # Space before colon, no space before ->
  return price * (1 + tax_rate)


def process_data(data :list[str]) -> None:  # Space before colon
  pass
```

---

## Naming Conventions

### 1. Functions, Variables, and Attributes
**Use lowercase_underscore format**

```python title="✅ Good"
def calculate_monthly_payment():
  """Calculate monthly payment amount."""
  pass


def fetch_user_profile():
  """Fetch user profile from database."""
  pass


# Variables
user_account_balance = 1500.50
is_authenticated = True
database_connection = None
total_items_count = 42
current_user_session = {}
```

### 2. Protected and Private Attributes

- **Protected: **\_**leading_underscore format**
**Private: **\_\_**double_leading_underscore format**

```python
class BankAccount:
  """Represents a bank account with different access levels."""

  def __init__(self, balance: float):
      # Public attribute
      self.account_number = "12345"
      # Protected attribute (internal use, but accessible)
      self._balance = balance
      # Private attribute (name mangling, harder to access)
      self.__secret_key = "abc123"
      self.__encryption_salt = "xyz789"

  def get_balance(self) -> float:
      """Public method to get balance."""
      return self._balance

  def _internal_validation(self) -> bool:
      """Protected method for internal validation."""
      return self._balance > 0

  def _calculate_interest(self) -> float:
      """Protected method for interest calculation."""
      return self._balance * 0.02

  def __generate_hash(self) -> int:
      """Private method for hash generation."""
      return hash(self.__secret_key)

  def __encrypt_data(self, data: str) -> str:
      """Private method for data encryption."""
      return f"encrypted_{data}_{self.__encryption_salt}"
```

```python title="Usage example"
account = BankAccount(1000.0)
print(account.account_number)    # ✅ Public - accessible
print(account._balance)          # ⚠️  Protected - accessible but shouldn't be used externally
# print(account.__secret_key)    # ❌ Private - AttributeError
```

### 3. Classes and Exceptions
**Use CapitalizedWord format (PascalCase)**

```python title="✅ Good - Classes"
class UserAccount:
  """Represents a user account."""
  pass


class PaymentProcessor:
  """Handles payment processing."""
  pass


class DatabaseManager:
  """Manages database connections."""
  pass


class EmailNotificationService:
  """Service for sending email notifications."""
  pass
```

```python title="✅ Good - Exceptions"
class InvalidPaymentError(Exception):
  """Raised when payment validation fails."""
  pass


class DatabaseConnectionError(Exception):
  """Raised when database connection fails."""
  pass


class UserAuthenticationError(Exception):
  """Raised when user authentication fails."""
  pass


class InsufficientFundsError(Exception):
  """Raised when account has insufficient funds."""
  pass
```

### 4. Module-level Constants
**Use ALL_CAPS format**

```python title="✅ Good - Module constants"
MAX_RETRY_ATTEMPTS = 3
DEFAULT_TIMEOUT = 30
API_BASE_URL = "https://api.example.com"
DATABASE_CONNECTION_POOL_SIZE = 10
# File extensions
SUPPORTED_IMAGE_TYPES = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
SUPPORTED_DOCUMENT_TYPES = ['.pdf', '.doc', '.docx', '.txt']
# Configuration
DEBUG_MODE = True
CACHE_EXPIRATION_TIME = 3600  # seconds
DEFAULT_PAGE_SIZE = 20
MAX_FILE_UPLOAD_SIZE = 10 * 1024 * 1024  # 10MB
# API settings
API_VERSION = "v1"
RATE_LIMIT_PER_HOUR = 1000
AUTH_TOKEN_EXPIRY = 24 * 60 * 60  # 24 hours in seconds
```

### 5. Method Parameters

- ****Instance methods: use **`**self**`**
- ****Class methods: use **`**cls**`**
**Static methods: no special first parameter**

```python
class UserService:
  """Service for user operations."""
  default_timeout = 30

  def __init__(self, database_url: str):
      """Initialize with database URL."""
      self.db_url = database_url
      self.connection_count = 0

  def get_user(self, user_id: int) -> dict:
      """Instance method - uses 'self' as first parameter."""
      self.connection_count += 1
      return {'id': user_id, 'source': self.db_url}

  def update_user_profile(self, user_id: int, profile_data: dict) -> bool:
      """Instance method for updating user profile."""
      # Access instance variables through self
      print(f"Updating user {user_id} via {self.db_url}")
      return True

  @classmethod
  def create_default(cls):
      """Class method - uses 'cls' as first parameter."""
      # Access class variables through cls
      instance = cls("sqlite:///default.db")
      instance.default_timeout = cls.default_timeout
      return instance

  @classmethod
  def from_config(cls, config: dict):
      """Alternative constructor using class method."""
      return cls(config['database_url'])

  @staticmethod
  def validate_email(email: str) -> bool:
      """Static method - no self or cls parameter."""
      return "@" in email and "." in email

  @staticmethod
  def generate_password_hash(password: str) -> str:
      """Static utility method."""
      return f"hashed_{password}"
```

```python title="Usage examples"
service = UserService("postgresql://localhost/mydb")
user = service.get_user(123)                    # Instance method
default_service = UserService.create_default()  # Class method
is_valid = UserService.validate_email("test@example.com")  # Static method
```

---

## Expressions and Statements

Following "The Zen of Python": _*"There should be one—and preferably only one—obvious way to do it."*_

### 1. Inline Negation

- ****Use **`**is not**`** instead of **`**not is**`**
****Use **`**not in**`** instead of **`**not ... in**`**

```python title="✅ Good - inline negation"
if user is not None:
  process_user(user)
if email not in blacklisted_emails:
  send_email(email)
if status != "pending":
  update_status(status)
```

```python title="❌ Bad - negation of positive expressions"
if not user is None:        # Harder to read
  process_user(user)
if not email in blacklisted_emails:  # Less clear
  send_email(email)
if not status == "pending":  # Confusing
  update_status(status)
```

### 2. Container/Sequence Checking

- **Don't check length to determine emptiness**
**Use truthiness of containers directly**

```python title="✅ Good - implicit truthiness"
users = []
emails = ""
data = {}
items = None
# Check for empty containers
if not users:           # Empty list is False
  print("No users found")
if not emails:          # Empty string is False
  print("No emails")
if not data:            # Empty dict is False
  print("No data")
if not items:           # None is False
  print("No items")
# Check for non-empty containers
if users:               # Non-empty list is True
  process_users(users)
if emails:              # Non-empty string is True
  send_emails(emails)
if data:                # Non-empty dict is True
  process_data(data)
```

```python title="❌ Bad - explicit length checking"
if len(users) == 0:     # Unnecessary
  print("No users found")
if len(emails) == 0:    # Unnecessary
  print("No emails")
if len(data) == 0:      # Unnecessary
  print("No data")
if len(users) > 0:      # Unnecessary
  process_users(users)
```

### 3. Single-line Statements

- **Avoid single-line compound statements**
**Spread across multiple lines for clarity**

```python title="✅ Good - multi-line statements"
if user.is_authenticated:
  redirect_to_dashboard()
for item in shopping_cart:
  calculate_tax(item)
while connection.is_active:
  process_messages()
try:
  risky_operation()
except ValueError:
  handle_error()
```

```python title="❌ Bad - single-line compound statements"
if user.is_authenticated: redirect_to_dashboard()
for item in shopping_cart: calculate_tax(item)
while connection.is_active: process_messages()
try: risky_operation()
except ValueError: handle_error()
```

### 4. Multiline Expressions

- **Use parentheses for line continuation**
**Avoid backslash **`**\**`** continuation**

```python title="✅ Good - parentheses for multiline expressions"
total_cost = (
  base_price +
  tax_amount +
  shipping_cost +
  handling_fee
)
user_is_eligible = (
  user.is_authenticated and
  user.subscription.is_active and
  user.payment_method.is_valid and
  not user.account.is_suspended
)
query_result = database.execute(
  "SELECT * FROM users WHERE age > %s AND country = %s",
  (min_age, target_country)
)
# Complex conditional
if (
  user.has_permission('admin') or
  (user.has_permission('moderator') and post.author == user) or
  (user.has_permission('edit') and post.created_recently)
):
  allow_edit = True
```

```python title="❌ Bad - backslash continuation"
total_cost = base_price + \
           tax_amount + \
           shipping_cost + \
           handling_fee
user_is_eligible = user.is_authenticated and \
                 user.subscription.is_active and \
                 user.payment_method.is_valid and \
                 not user.account.is_suspended
```

### 5. Complex Expressions

- **Break down complex logic into readable parts**
**Use intermediate variables for clarity**

```python title="✅ Good - readable complex expressions"
def can_access_admin_panel(user):
  """Check if user can access admin panel."""
  is_admin = user.role == 'admin'
  is_superuser = user.has_permission('superuser')
  is_organization_owner = (
      user.organization and
      user.organization.owner == user
  )
  return is_admin or is_superuser or is_organization_owner


def calculate_discount(user, order):
  """Calculate discount for user order."""
  base_discount = 0.0
  # Loyalty discount
  if user.loyalty_points > 1000:
      loyalty_discount = min(0.15, user.loyalty_points / 10000)
      base_discount += loyalty_discount
  # Volume discount
  if order.total > 500:
      volume_discount = 0.10
      base_discount += volume_discount
  # First-time customer
  if user.orders.count() == 1:
      first_time_discount = 0.05
      base_discount += first_time_discount
  return min(base_discount, 0.25)  # Max 25% discount
```

```python title="❌ Bad - complex one-liner"
def can_access_admin_panel(user):
  return user.role == 'admin' or user.has_permission('superuser') or (user.organization and user.organization.owner == user)
```

---

## Import Guidelines

### 1. Import Location

- **Always put imports at the top of the file**
**After module docstrings and before globals**

```python title="✅ Good - imports at top"
"""
User management module for handling authentication and profiles.
"""
import os
import sys
from datetime import datetime, timedelta
import requests
import redis
from flask import Flask, request, jsonify
from myapp.models import User, Profile
from myapp.utils import hash_password, validate_email
# Module constants
DEFAULT_TIMEOUT = 30
API_VERSION = "v1"


# Module code starts here
def create_user(email: str, password: str) -> User:
  """Create a new user."""
  pass
```

### 2. Absolute vs Relative Imports

- **Use absolute imports by default**
**Use explicit relative imports when necessary**

```python title="✅ Good - absolute imports"
# In file: myapp/services/user_service.py
from myapp.models.user import User
from myapp.models.profile import Profile
from myapp.utils.validation import validate_email
from myapp.database import get_connection
```

```python title="✅ Good - explicit relative imports (when appropriate)"
# In file: myapp/services/user_service.py
from ..models.user import User          # Parent package
from ..models.profile import Profile    # Parent package
from .email_service import EmailService # Same package
from ..utils.validation import validate_email
```

```python title="❌ Bad - implicit relative imports"
# In file: myapp/services/user_service.py
import user                 # Ambiguous - which user module?
from models import User     # Could be any models module
```

### 3. Import Organization

- **Standard library modules first**
- **Third-party modules second**
- **Your own modules third**
**Alphabetical order within each section**

```python title="✅ Good - organized imports"
"""User authentication service."""
# Standard library imports
import json
import os
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
# Third-party imports
import bcrypt
import jwt
import redis
import requests
from flask import Flask, request, jsonify
from sqlalchemy import create_engine
from werkzeug.security import generate_password_hash
# Local application imports
from myapp.config import get_database_url, get_redis_config
from myapp.models.user import User, UserProfile
from myapp.services.email_service import EmailService
from myapp.utils.exceptions import AuthenticationError, ValidationError
from myapp.utils.validators import validate_email, validate_password
```

```python title="❌ Bad - mixed up imports"
from myapp.models import User
import os
from flask import Flask
import sys
from myapp.utils import hash_password
import requests
from datetime import datetime
```

### 4. Import Styles

- **Use specific imports when possible**
- **Avoid wildcard imports**
**Use aliases for long module names**

```python title="✅ Good - specific imports"
from datetime import datetime, timedelta
from pathlib import Path
```

```python title="✅ Good - module aliases for readability"
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sqlalchemy.orm import sessionmaker as make_session
```

```python title="✅ Good - importing specific functions"
from myapp.utils import (
  hash_password,
  generate_token,
  validate_email,
  send_notification
)
# ⚠️ Acceptable - importing module for namespace
import myapp.constants as constants
import myapp.exceptions as exceptions
```

```python title="❌ Bad - wildcard imports"
from myapp.models import *      # Pollutes namespace
from myapp.utils import *       # Unclear what's imported
from flask import *             # Too broad
```

```python title="❌ Bad - unnecessary aliases"
import os as operating_system   # os is clear enough
import sys as system           # sys is clear enough
```

### 5. Grouping Related Imports

```python title="✅ Good - grouped related imports"
"""Payment processing service."""
# Standard library
import json
import logging
import os
from datetime import datetime, timedelta
from decimal import Decimal
# Third-party - Web framework
from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy
# Third-party - Payment processing
import stripe
from paypal import PayPalClient
# Third-party - Utilities
import redis
import requests
from celery import Celery
# Local - Models
from myapp.models.payment import Payment, PaymentMethod
from myapp.models.user import User
from myapp.models.subscription import Subscription
# Local - Services
from myapp.services.email_service import EmailService
from myapp.services.notification_service import NotificationService
# Local - Utilities
from myapp.utils.exceptions import PaymentError, ValidationError
from myapp.utils.logging import get_logger
from myapp.utils.validators import validate_amount, validate_currency
```

### 6. Import Best Practices

```python title="✅ Good - clean import patterns"
# When you need many items from one module
from myapp.utils import (
  hash_password,
  generate_token,
  validate_email,
  send_notification,
  log_activity,
  format_response
)
# When module name provides context
import myapp.constants
import myapp.exceptions
if user.role in myapp.constants.ADMIN_ROLES:
  handle_admin_access()
try:
  process_payment()
except myapp.exceptions.PaymentError:
  handle_payment_failure()


# For commonly used types
def process_users(users: list[dict[str, str]]) -> list[User] | None:
  """Process a list of user data dictionaries."""
  pass
```

```python title="❌ Bad - unclear imports"
from utils import *  # What functions are available?
import constants     # Which constants module?
from . import stuff  # What is stuff?
```

---

## Ruby vs Python Comparison

### Syntax and Structure

```ruby
# Ruby style
class UserManager
  MAX_USERS = 100
  def initialize
    @users = []
    @is_active = true
  end

  def add_user(user_data)
    return false if @users.length >= MAX_USERS
    @users << user_data
    true
  end

  def self.create_default
    new
  end
  
  private

  def validate_user_data(data)
    # validation logic
  end
end
```

```python title="Python equivalent"
class UserManager:
  MAX_USERS = 100

  def __init__(self):
      self.users = []
      self._is_active = True

  def add_user(self, user_data: dict) -> bool:
      if len(self.users) >= self.MAX_USERS:
          return False
      self.users.append(user_data)
      return True

  @classmethod
  def create_default(cls):
      return cls()

  def _validate_user_data(self, data: dict) -> bool:
      # validation logic (protected method)
      return True
```

### Expression Differences

| Concept                 | Ruby                  | Python                                       |
| ----------------------- | --------------------- | -------------------------------------------- |
| **Truthiness**          | `if arr.empty?`       | `if not arr:`                                |
| **Presence check**      | `if user.present?`    | `if user:`                                   |
| **Negation**            | `unless condition`    | `if not condition:`                          |
| **Method chaining**     | `user&.profile&.name` | `user.profile.name if user and user.profile else None` |
| **Multiple assignment** | `a, b = [1, 2]`       | `a, b = [1, 2]`                              |

### Import Differences

| Concept               | Ruby                      | Python                        |
| --------------------- | ------------------------- | ----------------------------- |
| **Require files**     | `require 'json'`          | `import json`                 |
| **Relative requires** | `require_relative 'user'` | `from . import user`          |
| **Selective imports** | Not common                | `from module import function` |
| **Namespacing**       | `JSON.parse(data)`        | `json.loads(data)`            |

### Key Differences

| Aspect                 | Ruby                          | Python                                     |
| ---------------------- | ----------------------------- | ------------------------------------------ |
| **Indentation**        | `end` keywords                | Significant whitespace                     |
| **Method naming**      | `snake_case`                  | `snake_case` only                          |
| **Instance variables** | `@variable`                   | `self.variable`                            |
| **Class variables**    | `@@variable`                  | `cls.variable`                             |
| **Private methods**    | `private` keyword             | `_method` or `__method`                    |
| **Self reference**     | `self` (optional)             | `self` (explicit, required)                |
| **Constants**          | `CONSTANT`                    | `CONSTANT`                                 |
| **Class methods**      | `def self.method`             | `@classmethod`                             |
| **Truthiness**         | `nil`, `false` are falsy      | `None`, `False`, `0`, `[]`, `""` are falsy |
| **Imports**            | `require`, `require_relative` | `import`, `from...import`                  |

---

## Quick Reference

### Whitespace Rules

- ✅ 4 spaces for indentation
- ✅ 79 characters max line length
- ✅ 2 blank lines between classes/functions
- ✅ 1 blank line between methods
- ✅ No space before `:` in dictionaries
- ✅ Single space around `=` operator
- ✅ No space before `:` in type annotations

### Naming Rules

- ✅ `function_name()` - functions and variables
- ✅ `_protected_method()` - protected methods
- ✅ `__private_method()` - private methods
- ✅ `ClassName` - classes and exceptions
- ✅ `CONSTANT_NAME` - module constants
- ✅ `self` - instance method first parameter
- ✅ `cls` - class method first parameter

### Expression Rules

- ✅ `if a is not b:` instead of `if not a is b:`
- ✅ `if not items:` instead of `if len(items) == 0:`
- ✅ `if items:` instead of `if len(items) > 0:`
- ✅ Multi-line compound statements
- ✅ Parentheses for line continuation
- ❌ Avoid `\` line continuation

### Import Rules

- ✅ Imports at top of file
- ✅ Absolute imports preferred
- ✅ Group: standard library → third-party → local
- ✅ Alphabetical within groups
- ❌ Avoid wildcard imports (`from module import *`)

### Common Patterns

```python title="Class definition with proper structure"
class PaymentService:
  """Service for processing payments."""
  API_TIMEOUT = 30

  def __init__(self, api_key: str):
      self.api_key = api_key
      self._session = None

  def process_payment(self, amount: float) -> dict:
      """Process a payment."""
      if not amount or amount <= 0:
          raise ValueError("Invalid amount")
      return {'status': 'success', 'amount': amount}

  @classmethod
  def create_sandbox(cls):
      """Create sandbox instance."""
      return cls('sandbox_key')

  def _validate_amount(self, amount: float) -> bool:
      """Validate payment amount."""
      return amount > 0
```

This comprehensive guide covers all major PEP 8 conventions and is specifically designed to help Ruby developers transition smoothly to Python!
