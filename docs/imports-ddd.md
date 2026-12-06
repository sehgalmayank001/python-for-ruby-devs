# Imports in Domain-Driven Systems

## Python Import Fundamentals

### How Python Finds Modules

Python uses `sys.path` to locate modules:

```python
import sys
print(sys.path)
# ['/current/directory',
#  '/usr/lib/python3.14',
#  '/usr/lib/python3.14/site-packages',
#  ...]
```

**Search Order:**

1. Built-in modules (`sys`, `os`, etc.)

2. Script's directory (current directory for the REPL, `-c` or `-m`)

3. `PYTHONPATH` environment variable directories

4. Standard library directories

5. Site-packages (pip installed packages)

### Module vs Package

```python
# Module: single .py file
# user.py
class User:
  pass


# Package: directory with __init__.py
# users/
#   __init__.py
#   models.py
#   services.py
```

### The `__init__`.py File

```python
# users/__init__.py - Controls what gets imported
# Import key classes to package level
from .models import User, UserProfile
from .services import UserService
from .exceptions import UserNotFoundError
# This allows:
# from users import User, UserService
# instead of:
# from users.models import User
# from users.services import UserService
# Package metadata
__version__ = "1.0.0"
__all__ = ["User", "UserProfile", "UserService", "UserNotFoundError"]
```

## Domain-Driven Design Folder Structure

### Layered Architecture Structure

One app, split by business area (a "bounded context"). Every area has the same layers:

- `domain/`: business rules, plain Python, no framework (like models without ActiveRecord)
- `application/`: use cases (like service objects)
- `infrastructure/`: database and external APIs (like ActiveRecord, API clients)

**Rule:** imports only point inward: `infrastructure` → `application` → `domain`. `domain` imports nothing.

**Ruby:** each area is roughly a Rails engine or a packwerk package.

```
ecommerce_system/
├── config/              # settings, database, logging
├── shared/              # code every area can use
├── user_management/     # bounded context
│   ├── domain/          # business rules
│   ├── application/     # use cases
│   ├── infrastructure/  # database, external APIs
│   └── tests/
├── order_management/    # same layers
└── product_catalog/     # same layers
```

??? note "Full structure (every file)"

    ```
    ecommerce_system/
    ├── __init__.py
    ├── main.py                     # Application entry point
    ├── config/
    │   ├── __init__.py
    │   ├── settings.py
    │   ├── database.py
    │   └── logging.py
    ├── shared/                     # Shared Kernel
    │   ├── __init__.py
    │   ├── domain/
    │   │   ├── __init__.py
    │   │   ├── base_entity.py
    │   │   ├── base_repository.py
    │   │   ├── domain_events.py
    │   │   └── value_objects.py
    │   ├── infrastructure/
    │   │   ├── __init__.py
    │   │   ├── database.py
    │   │   ├── event_bus.py
    │   │   └── cache.py
    │   └── utils/
    │       ├── __init__.py
    │       ├── decorators.py
    │       └── validators.py
    ├── user_management/           # Bounded Context 1
    │   ├── __init__.py
    │   ├── domain/
    │   │   ├── __init__.py
    │   │   ├── entities/
    │   │   │   ├── __init__.py
    │   │   │   ├── user.py
    │   │   │   └── profile.py
    │   │   ├── value_objects/
    │   │   │   ├── __init__.py
    │   │   │   ├── email.py
    │   │   │   └── user_id.py
    │   │   ├── repositories/
    │   │   │   ├── __init__.py
    │   │   │   └── user_repository.py
    │   │   ├── services/
    │   │   │   ├── __init__.py
    │   │   │   ├── user_service.py
    │   │   │   └── authentication_service.py
    │   │   └── events/
    │   │       ├── __init__.py
    │   │       ├── user_created.py
    │   │       └── user_updated.py
    │   ├── application/
    │   │   ├── __init__.py
    │   │   ├── commands/
    │   │   │   ├── __init__.py
    │   │   │   ├── create_user.py
    │   │   │   └── update_user.py
    │   │   ├── queries/
    │   │   │   ├── __init__.py
    │   │   │   ├── get_user.py
    │   │   │   └── list_users.py
    │   │   ├── handlers/
    │   │   │   ├── __init__.py
    │   │   │   ├── command_handlers.py
    │   │   │   └── query_handlers.py
    │   │   └── services/
    │   │       ├── __init__.py
    │   │       └── user_application_service.py
    │   ├── infrastructure/
    │   │   ├── __init__.py
    │   │   ├── repositories/
    │   │   │   ├── __init__.py
    │   │   │   └── sql_user_repository.py
    │   │   ├── external_services/
    │   │   │   ├── __init__.py
    │   │   │   └── email_service.py
    │   │   └── web/
    │   │       ├── __init__.py
    │   │       ├── controllers/
    │   │       │   ├── __init__.py
    │   │       │   └── user_controller.py
    │   │       └── serializers/
    │   │           ├── __init__.py
    │   │           └── user_serializer.py
    │   └── tests/
    │       ├── __init__.py
    │       ├── unit/
    │       ├── integration/
    │       └── e2e/
    ├── order_management/          # Bounded Context 2
    │   ├── __init__.py
    │   ├── domain/
    │   │   ├── __init__.py
    │   │   ├── entities/
    │   │   │   ├── __init__.py
    │   │   │   ├── order.py
    │   │   │   └── order_item.py
    │   │   ├── value_objects/
    │   │   │   ├── __init__.py
    │   │   │   ├── money.py
    │   │   │   └── order_id.py
    │   │   ├── repositories/
    │   │   │   ├── __init__.py
    │   │   │   └── order_repository.py
    │   │   ├── services/
    │   │   │   ├── __init__.py
    │   │   │   └── order_service.py
    │   │   └── events/
    │   │       ├── __init__.py
    │   │       ├── order_created.py
    │   │       └── order_completed.py
    │   ├── application/
    │   └── infrastructure/
    ├── product_catalog/           # Bounded Context 3
    │   └── ...
    ├── pyproject.toml
    └── uv.lock
    ```

### Import Configuration in `__init__`.py Files

```python title="shared/__init__.py - Shared Kernel exports"
from .domain.base_entity import BaseEntity
from .domain.base_repository import BaseRepository
from .domain.domain_events import DomainEvent, EventBus
from .infrastructure.database import Database
from .utils.decorators import transaction, cache_result
__all__ = [
  "BaseEntity", "BaseRepository", "DomainEvent", "EventBus",
  "Database", "transaction", "cache_result"
]
```

```python title="user_management/__init__.py - Bounded Context exports"
from .domain.entities import User, Profile
from .domain.value_objects import Email, UserId
from .application.services import UserApplicationService
from .infrastructure.repositories import SqlUserRepository
# Only expose public interface
__all__ = [
  "User", "Profile", "Email", "UserId",
  "UserApplicationService", "SqlUserRepository"
]
```

```python title="user_management/domain/__init__.py - Domain layer exports"
from .entities import User, Profile
from .value_objects import Email, UserId
from .repositories import UserRepository
from .services import UserService, AuthenticationService
from .events import UserCreated, UserUpdated
__all__ = [
  "User", "Profile", "Email", "UserId", "UserRepository",
  "UserService", "AuthenticationService",
  "UserCreated", "UserUpdated"
]
```

## Import Strategies for DDD

### 1. Absolute Imports (Recommended)

```python title="Always use absolute imports from project root"
from ecommerce_system.shared.domain.base_entity import BaseEntity
from ecommerce_system.user_management.domain.entities.user import User
from ecommerce_system.user_management.application.services.user_application_service import UserApplicationService
from ecommerce_system.order_management.domain.entities.order import Order
```

### 2. Clean Package-Level Imports

```python title="user_management/domain/entities/user.py"
from ecommerce_system.shared.domain import BaseEntity, DomainEvent
from ecommerce_system.shared.utils import transaction
from ecommerce_system.user_management.domain.value_objects import Email, UserId
from ecommerce_system.user_management.domain.events import UserCreated


class User(BaseEntity):
  def __init__(self, user_id: UserId, email: Email):
      super().__init__()
      self.id = user_id
      self.email = email

  @transaction
  def update_email(self, new_email: Email):
      old_email = self.email
      self.email = new_email
      self.raise_event(UserCreated(self.id, old_email, new_email))
```

### 3. Application Service Layer Imports

```python
# user_management/application/services/user_application_service.py
# Domain imports
from ecommerce_system.user_management.domain import (
  User, UserId, Email, UserRepository, UserService
)
from ecommerce_system.user_management.domain.events import UserCreated
# Application layer imports
from ecommerce_system.user_management.application.commands import CreateUserCommand
from ecommerce_system.user_management.application.queries import GetUserQuery
# Infrastructure imports (dependency injection)
from ecommerce_system.user_management.infrastructure.repositories import SqlUserRepository
# Shared imports
from ecommerce_system.shared.domain import EventBus
from ecommerce_system.shared.utils import transaction


class UserApplicationService:
  def __init__(
      self,
      user_repository: UserRepository,
      user_service: UserService,
      event_bus: EventBus
  ):
      self._user_repository = user_repository
      self._user_service = user_service
      self._event_bus = event_bus

  @transaction
  async def create_user(self, command: CreateUserCommand) -> UserId:
      # Domain logic
      email = Email(command.email)
      user = self._user_service.create_user(email, command.name)
      # Persistence
      await self._user_repository.save(user)
      # Events
      for event in user.domain_events:
          await self._event_bus.publish(event)
      return user.id
```

### 4. Cross-Bounded Context Communication

```python
# order_management/domain/services/order_service.py
# Internal domain imports
from ecommerce_system.order_management.domain import Order, OrderId, Money
from ecommerce_system.order_management.domain.repositories import OrderRepository
# External bounded context imports (only through public interfaces)
from ecommerce_system.user_management import User, UserId  # Public interface
from ecommerce_system.product_catalog import Product, ProductId
# Shared kernel
from ecommerce_system.shared.domain import DomainService


class OrderService(DomainService):
  def __init__(self, order_repository: OrderRepository):
      self._order_repository = order_repository

  async def create_order(
      self,
      user_id: UserId,
      product_ids: list[ProductId],
      # Note: We work with IDs, not full objects from other contexts
  ) -> Order:
      # Domain logic for creating orders
      order = Order.create(user_id=user_id, product_ids=product_ids)
      return order
```

## Circular Dependency Management

### Problem: Circular Dependencies

```python title="❌ BAD: Circular dependency"
# user_management/domain/entities/user.py
from ecommerce_system.order_management.domain.entities.order import Order


class User:
  def get_orders(self) -> list[Order]:  # Creates circular dependency
      pass


# order_management/domain/entities/order.py
from ecommerce_system.user_management.domain.entities.user import User


class Order:
  def __init__(self, user: User):  # Creates circular dependency
      self.user = user
```

### Solution 1: Use IDs Instead of Objects

```python title="✅ GOOD: Use IDs to break circular dependencies"
# user_management/domain/entities/user.py
from ecommerce_system.shared.domain import BaseEntity


class User(BaseEntity):
  def __init__(self, user_id: UserId):
      self.id = user_id
      # No direct reference to Order entities


# order_management/domain/entities/order.py
from ecommerce_system.shared.domain import BaseEntity
from ecommerce_system.user_management.domain.value_objects import UserId


class Order(BaseEntity):
  def __init__(self, order_id: OrderId, user_id: UserId):
      self.id = order_id
      self.user_id = user_id  # Reference by ID, not object
```

### Solution 2: TYPE_CHECKING Import

```python title="✅ GOOD: Use TYPE_CHECKING for type hints only"
from typing import TYPE_CHECKING
from ecommerce_system.shared.domain import BaseEntity
if TYPE_CHECKING:
  # These imports only exist during type checking, not runtime
  from ecommerce_system.order_management.domain.entities.order import Order


class User(BaseEntity):
  def __init__(self, user_id: UserId):
      self.id = user_id

  def get_orders(self) -> list['Order']:  # String annotation
      # Implementation gets orders via repository/service
      # Not direct object reference
      pass
```

### Solution 3: Dependency Injection

```python title="✅ GOOD: Use dependency injection in application services"
# user_management/application/services/user_application_service.py
from typing import Protocol
from ecommerce_system.user_management.domain import User, UserId


# Define interface instead of importing concrete class
class OrderQueryService(Protocol):
  async def get_orders_for_user(self, user_id: UserId) -> list[dict]:
      ...


class UserApplicationService:
  def __init__(
      self,
      user_repository: UserRepository,
      order_query_service: OrderQueryService  # Injected dependency
  ):
      self._user_repository = user_repository
      self._order_query_service = order_query_service

  async def get_user_with_orders(self, user_id: UserId) -> dict:
      user = await self._user_repository.find_by_id(user_id)
      orders = await self._order_query_service.get_orders_for_user(user_id)
      return {
          "user": user,
          "orders": orders
      }
```

### Solution 4: Event-Driven Communication

```python title="✅ GOOD: Use domain events instead of direct coupling"
# user_management/domain/entities/user.py
from ecommerce_system.shared.domain import BaseEntity, DomainEvent


class UserCreated(DomainEvent):
  def __init__(self, user_id: UserId, email: str):
      super().__init__()
      self.user_id = user_id
      self.email = email


class User(BaseEntity):
  def create(user_id: UserId, email: str) -> 'User':
      user = User(user_id, email)
      user.raise_event(UserCreated(user_id, email))
      return user


# order_management/application/handlers/user_event_handler.py
from ecommerce_system.user_management.domain.events import UserCreated
from ecommerce_system.order_management.domain import OrderService


class UserEventHandler:
  def __init__(self, order_service: OrderService):
      self._order_service = order_service

  async def handle_user_created(self, event: UserCreated):
      # React to user creation without direct coupling
      await self._order_service.initialize_user_cart(event.user_id)
```

## Advanced Import Patterns

### 1. Lazy Imports for Performance

```python
# user_management/application/services/user_application_service.py
from typing import TYPE_CHECKING
if TYPE_CHECKING:
  from ecommerce_system.external_services.email_service import EmailService


class UserApplicationService:
  def __init__(self):
      self._email_service = None

  @property
  def email_service(self) -> 'EmailService':
      if self._email_service is None:
          # Lazy import - only imported when needed
          from ecommerce_system.external_services.email_service import EmailService
          self._email_service = EmailService()
      return self._email_service

  async def send_welcome_email(self, user: User):
      await self.email_service.send_welcome(user.email)
```

### 2. Plugin Architecture with Dynamic Imports

```python title="shared/infrastructure/plugin_loader.py"
import importlib
from typing import Any


class PluginLoader:
  def __init__(self):
      self._plugins: dict[str, Any] = {}

  def load_plugin(self, plugin_name: str, module_path: str) -> Any:
      """Dynamically load plugin from module path"""
      if plugin_name not in self._plugins:
          module = importlib.import_module(module_path)
          plugin_class = getattr(module, plugin_name)
          self._plugins[plugin_name] = plugin_class()
      return self._plugins[plugin_name]


# Usage in bounded context
class OrderService:
  def __init__(self, plugin_loader: PluginLoader):
      self._plugin_loader = plugin_loader

  async def calculate_shipping(self, order: Order) -> Money:
      # Load shipping calculator plugin dynamically
      calculator = self._plugin_loader.load_plugin(
          "ShippingCalculator",
          "ecommerce_system.shipping_plugins.fedex_calculator"
      )
      return await calculator.calculate(order)
```

### 3. Factory Pattern with Imports

```python title="shared/factories/repository_factory.py"
import importlib
from typing import TypeVar
from ecommerce_system.shared.domain import BaseRepository
T = TypeVar('T', bound=BaseRepository)


class RepositoryFactory:
  _implementations: dict[str, str] = {
      "SqlUserRepository": "ecommerce_system.user_management.infrastructure.repositories.sql_user_repository",
      "SqlOrderRepository": "ecommerce_system.order_management.infrastructure.repositories.sql_order_repository",
      "RedisUserRepository": "ecommerce_system.user_management.infrastructure.repositories.redis_user_repository",
  }

  def create_repository(self, repository_type: str) -> BaseRepository:
      if repository_type not in self._implementations:
          raise ValueError(f"Unknown repository type: {repository_type}")
      module_path = self._implementations[repository_type]
      module = importlib.import_module(module_path)
      repository_class = getattr(module, repository_type)
      return repository_class()
```

## Performance and Best Practices

### 1. Import Performance

```python title="❌ BAD: Import everything at module level"
from ecommerce_system.user_management.domain import *  # Imports everything
from ecommerce_system.order_management.domain import *  # Imports everything
from ecommerce_system.product_catalog.domain import *   # Imports everything
```

```python title="✅ GOOD: Import only what you need"
from ecommerce_system.user_management.domain import User, UserId
from ecommerce_system.order_management.domain import Order
from ecommerce_system.shared.domain import BaseEntity
```

### 2. Import Organization

```python title="✅ GOOD: Organize imports in order"
"""
Order of imports:
1. Standard library
2. Third-party packages
3. Local application imports
4. Relative imports (if any)
"""
# Standard library
import asyncio
import logging
from datetime import datetime
from uuid import UUID
# Third-party
import sqlalchemy
from fastapi import FastAPI, Depends
from pydantic import BaseModel
# Local application - shared
from ecommerce_system.shared.domain import BaseEntity
from ecommerce_system.shared.infrastructure import Database
# Local application - same bounded context
from ecommerce_system.user_management.domain import User
from ecommerce_system.user_management.infrastructure import SqlUserRepository
# Local application - other bounded contexts
from ecommerce_system.order_management.domain import OrderId
```

### 3. Dependency Injection Container

```python title="shared/infrastructure/container.py"
from typing import Any, Callable
import inspect


class DIContainer:
  def __init__(self):
      self._services: dict[type, Any] = {}
      self._factories: dict[type, Callable] = {}

  def register_singleton(self, interface: type, implementation: Any):
      self._services[interface] = implementation

  def register_factory(self, interface: type, factory: Callable):
      self._factories[interface] = factory

  def get(self, service_type: type) -> Any:
      if service_type in self._services:
          return self._services[service_type]
      if service_type in self._factories:
          return self._factories[service_type]()
      # Auto-wire by constructor
      return self._create_instance(service_type)

  def _create_instance(self, service_type: type) -> Any:
      signature = inspect.signature(service_type.__init__)
      params = {}
      for param_name, param in signature.parameters.items():
          if param_name == 'self':
              continue
          param_type = param.annotation
          params[param_name] = self.get(param_type)
      return service_type(**params)


# Usage in main.py
def setup_container() -> DIContainer:
  container = DIContainer()
  # Register repositories
  from ecommerce_system.user_management.infrastructure import SqlUserRepository
  from ecommerce_system.user_management.domain.repositories import UserRepository
  container.register_singleton(UserRepository, SqlUserRepository())
  # Register services
  from ecommerce_system.user_management.domain.services import UserService
  container.register_factory(UserService, lambda: UserService())
  return container
```

### 4. Module-Level Configuration

```python title="config/imports.py - Centralized import configuration"
"""
This module defines import aliases and shortcuts for the entire application.
Use this to maintain consistency and make refactoring easier.
"""
# Domain model aliases
from ecommerce_system.user_management.domain.entities.user import User as DomainUser
from ecommerce_system.user_management.infrastructure.web.serializers.user_serializer import User as WebUser
# Repository aliases
from ecommerce_system.user_management.domain.repositories.user_repository import UserRepository as IUserRepository
from ecommerce_system.user_management.infrastructure.repositories.sql_user_repository import SqlUserRepository
# Service aliases
UserService = "ecommerce_system.user_management.domain.services.user_service.UserService"
OrderService = "ecommerce_system.order_management.domain.services.order_service.OrderService"
# Event aliases
UserEvents = "ecommerce_system.user_management.domain.events"
OrderEvents = "ecommerce_system.order_management.domain.events"
```

### 5. Testing Import Strategies

```python title="user_management/tests/unit/domain/test_user.py"
import pytest
from unittest.mock import Mock
# Test-specific imports
from ecommerce_system.user_management.domain.entities.user import User
from ecommerce_system.user_management.domain.value_objects.user_id import UserId
from ecommerce_system.user_management.domain.value_objects.email import Email
from ecommerce_system.shared.domain.domain_events import DomainEvent


class TestUser:
  def test_user_creation(self):
      # Arrange
      user_id = UserId.generate()
      email = Email("test@example.com")
      # Act
      user = User.create(user_id, email)
      # Assert
      assert user.id == user_id
      assert user.email == email
      assert len(user.domain_events) > 0
```

## Key Takeaways for DDD Systems

### 1. Import Boundaries

- **Within Bounded Context**: Use absolute imports freely
- **Between Bounded Contexts**: Only import public interfaces
- **Shared Kernel**: Available to all bounded contexts
- **External Systems**: Isolate behind interfaces

### 2. Dependency Direction

```
Infrastructure → Application → Domain
     ↓             ↓          ↑
 External    Application   Domain
 Systems      Services     Models
```

### 3. Common Anti-Patterns to Avoid

- ❌ Domain importing from Infrastructure
- ❌ Circular dependencies between bounded contexts
- ❌ Star imports (`from module import *`)
- ❌ Deep relative imports (`from ....shared import ...`)

### 4. Best Practices

- ✅ Use absolute imports from project root
- ✅ Organize imports by layer (standard → third-party → local)
- ✅ Use `__init__.py` to control public interfaces
- ✅ Leverage dependency injection for cross-context communication
- ✅ Use domain events for loose coupling
✅ Apply lazy imports for performance-critical code

This structure provides clean separation of concerns while maintaining the flexibility to evolve your domain-driven system over time!
