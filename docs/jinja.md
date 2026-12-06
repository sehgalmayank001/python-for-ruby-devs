# Jinja Tutorial for ERB/Liquid Users

A comprehensive guide to Jinja templating for developers familiar with ERB and Liquid.

## Quick Syntax Comparison

| Feature    | ERB              | Liquid                     | Jinja             |
| ---------- | ---------------- | -------------------------- | ----------------- |
| Output     | `<%= var %>`     | `{{ var }}`                | `{{ var }}`       |
| Logic      | `<% if %>`       | `{% if %}`                 | `{% if %}`        |
| Comments   | `<%# comment %>` | `{% comment %}`            | `{# comment #}`   |
| Raw output | `<%== var %>`    | `{{ var }}` (not escaped)  | `{{ var\|safe }}` |

## 1. Basic Syntax

### Variables and Expressions

```jinja2
{# Comments - similar to Liquid comments #}
{{ user.name }}                    {# Simple variable #}
{{ user.posts[0].title }}          {# Nested access #}
{{ items|length }}                 {# Filter application #}
{{ price * 1.1 }}                  {# Mathematical expressions #}
```

### Control Structures

```jinja2
{# Conditionals - similar to both ERB and Liquid #}
{% if user.is_admin %}
  <p>Admin panel access</p>
{% elif user.is_moderator %}
  <p>Moderator tools</p>
{% else %}
  <p>Regular user</p>
{% endif %}
{# Loops - enhanced compared to Liquid #}
{% for post in posts %}
  <article>
      <h2>{{ post.title }}</h2>
      <p>{{ post.content }}</p>
      {# Loop variables (more extensive than Liquid) #}
      <small>Post {{ loop.index }} of {{ loop.length }}</small>
  </article>
{% else %}
  <p>No posts found</p>  {# else clause for empty loops #}
{% endfor %}
```

## 2. Advanced Features (Beyond ERB/Liquid)

### Template Inheritance (Similar to Rails layouts but more flexible)

```jinja2
{# base.html - Base template #}
<!DOCTYPE html>
<html>
<head>
  <title>{% block title %}Default Title{% endblock %}</title>
  {% block head %}{% endblock %}
</head>
<body>
  <nav>{% block navigation %}{% endblock %}</nav>
  <main>{% block content %}{% endblock %}</main>
  <footer>{% block footer %}{% endblock %}</footer>
</body>
</html>
{# child.html - Child template #}
{% extends "base.html" %}
{% block title %}My Page{% endblock %}
{% block content %}
  <h1>Welcome to my page</h1>
  {{ super() }}  {# Include parent block content #}
{% endblock %}
```

### Macros (Function-like reusable components)

```jinja2
{# Define macro - like a helper method #}
{% macro render_field(field, label_text) %}
  <div class="form-group">
      <label for="{{ field.id }}">{{ label_text }}</label>
      {{ field(class="form-control") }}
      {% if field.errors %}
          <div class="error">{{ field.errors[0] }}</div>
      {% endif %}
  </div>
{% endmacro %}
{# Use macro #}
{{ render_field(form.username, "Username") }}
{{ render_field(form.email, "Email Address") }}
```

### Includes and Imports

```jinja2
{# Include template (like Rails partials) #}
{% include "partials/header.html" %}
{# Import macros from another template #}
{% from "macros/forms.html" import render_field, render_button %}
```

## 3. Filters (Enhanced from Liquid)

### Built-in Filters

```jinja2
{{ name|upper }}                   {# JOHN DOE #}
{{ items|length }}                 {# 5 #}
{{ price|round(2) }}               {# 19.99 #}
{{ content|truncate(100) }}        {# First 100 chars... #}
{{ date.strftime("%Y-%m-%d") }}    {# 2024-01-15 #}
{{ data|tojson }}                  {# JSON serialization #}
{{ html_content|safe }}            {# Disable auto-escaping #}
{{ None|default("N/A", true) }}    {# Default values #}
```

### Custom Filters (Python functions)

```python title="In your FastAPI app"
from jinja2 import Environment


def currency_filter(value):
  return f"${value:,.2f}"


def slugify_filter(value):
  import re
  return re.sub(r'[^\w\s-]', '', value).strip().lower().replace(' ', '-')


# Register filters
env = Environment()
env.filters['currency'] = currency_filter
env.filters['slugify'] = slugify_filter
```

```jinja2
{# Using custom filters #}
{{ product.price|currency }}       {# $1,299.99 #}
{{ post.title|slugify }}           {# my-awesome-post #}
```

## 4. Tests (Boolean checks)

```jinja2
{% if user is defined %}           {# Check if variable exists #}
{% if posts %}                     {# Check if not empty #}
{% if user.role is equalto("admin") %}  {# Equality test #}
{% if email is match(".*@gmail\.com") %}  {# Custom regex test, not built-in #}
{# Custom tests #}
{% if user is premium_member %}    {# Custom boolean test #}
```

## 5. Configuration Files (Your Use Case)

### Database Configuration with Jinja

```yaml title="database.yml - Your current pattern"
development:
database: "{{ DB_NAME | default('app_development') }}"
username: "{{ DB_USERNAME | default('postgres') }}"
password: "{{ DB_PASSWORD | default('') }}"
host: "{{ DB_HOST | default('localhost') }}"
port: "{{ DB_PORT | default(5432) | int }}"
url: "{{ DATABASE_URL | default('') }}"
production:
url: "{{ DATABASE_URL }}"  {# Required in production #}
pool_size: "{{ DB_POOL_SIZE | default(20) | int }}"
max_overflow: "{{ DB_MAX_OVERFLOW | default(30) | int }}"
```

### Environment-Specific Templates

```jinja2
{# config.json.j2 #}
{
"app_name": "{{ APP_NAME | default('FastAPI App') }}",
"debug": {{ DEBUG | default(false) | lower }},
"database": {
  "url": "{{ DATABASE_URL }}",
  "pool_size": {{ DB_POOL_SIZE | default(10) | int }}
},
"redis": {
  {% if REDIS_URL %}
  "url": "{{ REDIS_URL }}",
  {% endif %}
  "timeout": {{ REDIS_TIMEOUT | default(30) | int }}
},
"features": {
  {% for feature in ENABLED_FEATURES.split(',') if ENABLED_FEATURES %}
  "{{ feature.strip() }}": true{% if not loop.last %},{% endif %}
  {% endfor %}
}
}
```

## 6. Python Integration Patterns

### Using Jinja in FastAPI

```python
from jinja2 import Environment, FileSystemLoader, select_autoescape
import yaml
import os
# Setup Jinja environment
jinja_env = Environment(
  loader=FileSystemLoader('config'),
  autoescape=select_autoescape(['html', 'xml']),
  trim_blocks=True,
  lstrip_blocks=True
)


def load_templated_config(template_name: str) -> dict:
  """Load and render a Jinja template with environment variables."""
  template = jinja_env.get_template(template_name)
  rendered = template.render(**os.environ)
  return yaml.safe_load(rendered)
```

```python title="Usage"
db_config = load_templated_config('database.yml')
```

### Custom Functions in Templates

```python
def url_for(endpoint: str, **kwargs) -> str:
  """Generate URLs (like Rails url_for)"""
  # Your URL generation logic
  return f"/api/{endpoint}"


def asset_path(filename: str) -> str:
  """Generate asset paths with versioning"""
  return f"/static/{filename}?v={get_asset_version(filename)}"


# Register functions
jinja_env.globals['url_for'] = url_for
jinja_env.globals['asset_path'] = asset_path
```

```jinja2
{# Using custom functions #}
<link rel="stylesheet" href="{{ asset_path('styles.css') }}">
<a href="{{ url_for('user_profile', user_id=user.id) }}">Profile</a>
```

## 7. Advanced Control Flow

### Set Variables

```jinja2
{% set navigation_items = [
  ('home', 'Home', '/'),
  ('about', 'About', '/about'),
  ('contact', 'Contact', '/contact')
] %}
{% for slug, title, url in navigation_items %}
  <a href="{{ url }}" class="nav-link">{{ title }}</a>
{% endfor %}
```

### With Statement (Scoped variables)

```jinja2
{# get_flashed_messages() is Flask-only; in FastAPI pass messages from the route #}
{% with messages = get_flashed_messages() %}
  {% if messages %}
      <div class="alerts">
      {% for message in messages %}
          <div class="alert">{{ message }}</div>
      {% endfor %}
      </div>
  {% endif %}
{% endwith %}
```

### Call Blocks (Advanced macro pattern)

```jinja2
{% macro render_dialog(title) %}
  <div class="dialog">
      <h3>{{ title }}</h3>
      <div class="content">
          {{ caller() }}  {# Content passed to macro #}
      </div>
  </div>
{% endmacro %}
{% call render_dialog("Confirm Action") %}
  <p>Are you sure you want to delete this item?</p>
  <button>Yes</button> <button>No</button>
{% endcall %}
```

## 8. Whitespace Control

```jinja2
{# Trim whitespace (useful for config files) #}
{%- if condition -%}
  content without surrounding whitespace
{%- endif -%}
{# Manual whitespace control #}
{%+ if condition +%}
  preserve whitespace
{%+ endif +%}
```

## 9. Error Handling and Debugging

### Safe Navigation (like Ruby's &.)

```jinja2
{# Needs Environment(undefined=ChainableUndefined) #}
{{ user.profile.avatar.url | default('/default-avatar.png') }}
```

### Debugging

```jinja2
{# Debug filter - shows variable structure #}
{{ user|pprint }}
{# Conditional debugging #}
{% if config.DEBUG %}
  <!-- Debug info: {{ request|pprint }} -->
{% endif %}
```

## 10. FastAPI-Specific Patterns

### API Response Templates

```jinja2
{# api_response.json.j2 #}
{
"status": "{{ status }}",
"message": "{{ message }}",
{% if data %}
"data": {{ data | tojson }},
{% endif %}
"timestamp": "{{ timestamp }}",
"request_id": "{{ request_id }}"
}
```

### Configuration Templates for Different Environments

```jinja2
{# alembic.ini.j2 #}
[alembic]
script_location = {{ ALEMBIC_SCRIPT_LOCATION | default('db') }}
sqlalchemy.url = {{ DATABASE_URL }}
{% if ENV == 'development' %}
[loggers]
keys = root,sqlalchemy,alembic
[logger_sqlalchemy]
level = INFO
handlers =
qualname = sqlalchemy.engine
{% endif %}
```

## Key Advantages Over ERB/Liquid

1. **Template Inheritance**: More powerful than Rails layouts

2. **Macros**: Reusable components with parameters

3. **Rich Filter Library**: Extensive built-in filters

4. **Python Integration**: Direct access to Python objects and functions

5. **Flexible Whitespace Control**: Better for configuration files

6. **Async Support**: Works with async Python applications

## Best Practices for FastAPI Projects

1. **Separate template logic from business logic**

2. **Use filters for formatting, not complex calculations**

3. **Leverage template inheritance for consistent layouts**

4. **Create custom filters for domain-specific formatting**

5. **Use macros for reusable UI components**

6. **Keep templates simple and readable**

## Common Gotchas Coming from ERB/Liquid

1. **Auto-escaping**: plain Jinja doesn't auto-escape by default, FastAPI's `Jinja2Templates` does for .html files (use `|safe` to disable)

2. **Variable scoping**: Variables set in loops/blocks have different scoping rules

3. **None vs undefined**: Python's `None` behaves differently than Ruby's `nil`

4. **Filter chaining**: Filters are applied left-to-right: `{{ value|filter1|filter2 }}`

This should give you a solid foundation for using Jinja in your FastAPI project, building on your existing templating knowledge!
