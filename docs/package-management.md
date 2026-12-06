# Package Management

## Core Package Management

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Package Management**

</div>

<div markdown>

**Python Package Management (uv)**

</div>

<div markdown>

```ruby
# Gemfile
source 'https://rubygems.org'
gem 'rails', '~> 7.0'
gem 'pg', '~> 1.0'
gem 'puma', '~> 5.0'
gem 'bootsnap', '>= 1.4.4', require: false
group :development, :test do
  gem 'byebug', platforms: [:mri, :windows]
  gem 'rspec-rails'
end
group :development do
  gem 'web-console', '>= 4.1.0'
  gem 'listen', '~> 3.3'
end
group :production do
  gem 'redis', '~> 4.0'
end
```

</div>

<div markdown>

```toml title="pyproject.toml (like Gemfile)"
[project]
name = "my-python-project"
version = "0.1.0"
requires-python = ">=3.13"
dependencies = [
    "django>=5.2",
    "psycopg[binary]>=3.2",
    "gunicorn",
    "redis",
]

[dependency-groups]
dev = [
    "pytest",
    "ruff",
    "mypy",
]
```

</div>

<div markdown>

```bash title="Ruby workflow"
bundle install          # Install dependencies
bundle exec rails s     # Run with specific gem versions
bundle update           # Update all gems
bundle update rails     # Update specific gem
gem list               # List installed gems
```

</div>

<div markdown>

```bash title="uv workflow"
uv sync                           # Install dependencies
uv add --dev pytest               # Install dev dependency
uv run python manage.py runserver # Run with locked versions (like bundle exec)
uv tree                           # Show dependency tree
uv lock --upgrade-package django  # Update specific package
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Dependency Files Comparison

| Purpose                       | Ruby                 | Python (uv)                |
| ----------------------------- | -------------------- | -------------------------- |
| **Main dependencies**     | `Gemfile`            | `pyproject.toml`           |
| **Lock file**             | `Gemfile.lock`       | `uv.lock`                  |
| **Version specification** | `.ruby-version`      | `.python-version`          |
| **Development deps**      | `group :development` | `[dependency-groups] dev`  |
| **Production deps**       | `group :production`  | `[project] dependencies`   |

### Detailed File Examples

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Gemfile.lock (Auto-generated)**

</div>

<div markdown>

**Python uv.lock (Auto-generated, TOML format)**

</div>

<div markdown>

```ruby
GEM
remote: https://rubygems.org/
specs:
  actioncable (7.0.8)
    actionpack (= 7.0.8)
    activesupport (= 7.0.8)
    nio4r (~> 2.0)
    websocket-driver (>= 0.6.1)
  # ... hundreds of lines of exact versions
PLATFORMS
ruby
x86_64-linux
DEPENDENCIES
rails (~> 7.0)
pg (~> 1.0)
RUBY VERSION
 ruby 3.2.0p0
BUNDLED WITH
 2.4.10
```

</div>

<div markdown>

```toml
version = 1
requires-python = ">=3.13"

[[package]]
name = "django"
version = "5.2.1"
source = { registry = "https://pypi.org/simple" }
dependencies = [
    { name = "asgiref" },
    { name = "sqlparse" },
]
sdist = { url = "https://files.pythonhosted.org/...", hash = "sha256:..." }
wheels = [
    { url = "https://files.pythonhosted.org/...", hash = "sha256:..." },
]

# ... more packages
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Virtual Environments vs Bundler

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby's Bundler Approach**

</div>

<div markdown>

**Python's Virtual Environment Approach**

</div>

<div markdown>

```ruby
# Ruby automatically isolates gems per project
# Bundler manages gem versions and conflicts
# .ruby-version
3.2.0
# Gemfile
source 'https://rubygems.org'
ruby '3.2.0'
gem 'rails', '~> 7.0'
```

</div>

<div markdown>

```bash title="uv creates .venv automatically"
uv sync                  # Creates .venv and installs dependencies
uv run python app.py     # Runs inside .venv, no activation needed

# Optional: activate manually
source .venv/bin/activate
```

</div>

<div markdown>

```bash title="Ruby workflow"
rbenv install 3.2.0    # Install Ruby version
rbenv local 3.2.0      # Set local Ruby version
bundle install         # Install gems from Gemfile
bundle exec rails s    # Run with bundled gems
```

</div>

<div markdown>


</div>

</div>

### Key Differences

| Aspect               | Ruby (Bundler)            | Python (uv)                        |
| -------------------- | ------------------------- | ---------------------------------- |
| **Isolation**        | Automatic per project     | Automatic `.venv` per project      |
| **Activation**       | `bundle exec`             | `uv run`                           |
| **Location**         | Shared gem dir (`GEM_HOME`) | `.venv/` in project                |
| **Tool integration** | Built into Ruby ecosystem | One tool (uv)                      |

---

## Version Management

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Version Management**

</div>

<div markdown>

**Python Version Management**

</div>

<div markdown>

```bash title="rbenv (most popular)"
rbenv install 3.2.0
rbenv global 3.2.0      # Set global Ruby version
rbenv local 3.1.0       # Set local Ruby version for project
rbenv versions          # List installed versions
# RVM (alternative)
rvm install 3.2.0
rvm use 3.2.0
rvm gemset create myproject
rvm use 3.2.0@myproject
# .ruby-version file
echo "3.2.0" > .ruby-version
```

</div>

<div markdown>

```bash title="uv (rbenv equivalent, built in)"
uv python install 3.13    # Install Python version
uv python pin 3.13        # Set local Python version (writes .python-version)
uv python list            # List installed + downloadable versions

# Python version files
echo "3.13" > .python-version

# or in pyproject.toml
[project]
requires-python = ">=3.13"
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Lock Files and Reproducible Builds

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Lock Files**

</div>

<div markdown>

**Python Lock Files**

</div>

<div markdown>

```ruby
# Gemfile.lock ensures exact same versions
# Automatically updated when running bundle install/update
# Should be committed to version control
# Workflow
bundle install    # Respects lock file if exists
bundle update     # Updates lock file
bundle lock       # Generate lock file without installing
```

</div>

<div markdown>

```bash
# uv.lock ensures exact same versions
# Automatically updated by uv add / uv remove / uv lock
# Should be committed to version control

# Workflow
uv sync            # Respects lock file
uv lock --upgrade  # Updates lock file
uv lock            # Generate lock file without installing
uv sync --locked   # CI/production: fail if lock file is out of date
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Workflow Comparisons

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Workflow**

</div>

<div markdown>

**Python Workflow (uv)**

</div>

<div markdown>

```bash title="New project setup"
mkdir myproject && cd myproject
echo "3.2.0" > .ruby-version
bundle init                    # Creates Gemfile
echo "gem 'rails'" >> Gemfile
bundle install
bundle exec rails new . --skip-bundle
bundle install
# Daily development
bundle exec rails s            # Run server
bundle exec rake test          # Run tests
bundle add pg                  # Add new gem
bundle update rails            # Update specific gem
```

</div>

<div markdown>

```bash title="New project setup"
mkdir myproject && cd myproject
uv init                          # Creates pyproject.toml
uv add django                    # Add dependency
uv add --dev pytest              # Add dev dependency
uv sync                          # Install dependencies

# Daily development
uv run python manage.py runserver  # Run server
uv run pytest                    # Run tests
uv add psycopg                   # Add new dependency
uv lock --upgrade-package django # Update specific package
source .venv/bin/activate        # Enter virtual environment (optional)
```

</div>

<div markdown>


</div>

<div markdown>

---

</div>

</div>

## Publishing Packages

### Ruby Gem Publishing

```ruby
# my_gem.gemspec
Gem::Specification.new do |spec|
  spec.name          = "my_gem"
  spec.version       = "0.1.0"
  spec.authors       = ["Your Name"]
  spec.email         = ["you@example.com"]
  spec.summary       = "A sample gem"
  spec.files         = Dir["lib/**/*"]
  spec.require_paths = ["lib"]
  spec.add_dependency "activesupport", "~> 7.0"
  spec.add_development_dependency "rspec", "~> 3.0"
end
```

```bash
gem build my_gem.gemspec
gem push my_gem-0.1.0.gem
```

### Python Package Publishing

#### pyproject.toml (Modern)

```toml
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"
[project]
name = "my-package"
version = "0.1.0"
authors = [{name = "Your Name", email = "you@example.com"}]
description = "A sample package"
dependencies = ["django>=4.0"]
[project.optional-dependencies]
dev = ["pytest", "ruff"]
```

```bash title="Publishing"
uv build      # Build package
uv publish    # Publish to PyPI
```

---

## Best Practices

### Ruby Best Practices

```ruby
# Gemfile
source 'https://rubygems.org'
ruby '3.2.0'
# Use pessimistic version constraints
gem 'rails', '~> 7.0.0'      # >= 7.0.0, < 7.1.0
gem 'pg', '~> 1.0'           # >= 1.0, < 2.0
# Group dependencies appropriately
group :development, :test do
gem 'rspec-rails'
gem 'factory_bot_rails'
end
group :production do
gem 'redis'
end
# Pin Ruby version
echo "3.2.0" > .ruby-version
# Always commit Gemfile.lock
git add Gemfile.lock
```

### Python Best Practices

#### uv Approach (Recommended)

```toml title="pyproject.toml"
[project]
requires-python = ">=3.13"      # Python version constraint
dependencies = [
    "django~=5.2",              # Like Ruby's ~> 5.2: allows 5.x but not 6.0
    "psycopg[binary]>=3.2",
]

[dependency-groups]
dev = ["pytest", "ruff", "mypy"]
prod = ["gunicorn"]
```

```bash title="Development workflow"
uv sync                  # Install dependencies + dev group
uv sync --no-dev         # Skip dev dependencies
uv sync --group prod     # Include prod group

# Always commit uv.lock
git add uv.lock
```

---

## Tool Comparison Summary

| Feature                   | Ruby (Bundler) | Python (uv)                 |
| ------------------------- | -------------- | --------------------------- |
| **Lock files**            | ✅ Automatic   | ✅ Automatic                |
| **Virtual environments**  | ❌ Not needed  | ✅ Automatic                |
| **Dependency resolution** | ✅ Excellent   | ✅ Excellent                |
| **Version constraints**   | ✅ Flexible    | ✅ Flexible                 |
| **Build/publish**         | ✅ via gemspec | ✅ `uv build` / `uv publish` |
| **Performance**           | ✅ Fast        | ✅ Very fast                |
| **Ecosystem adoption**    | ✅ Universal   | ✅ Default for new projects |

## Recommendations

**For Ruby developers learning Python:**

1. **Use uv** - closest to Bundler + rbenv in one tool

2. **Use Poetry or pip** only in existing projects that already use them

3. **Use conda** for data science/scientific computing

**Migration path:**

```bash title="Ruby project structure"
my_ruby_project/
├── Gemfile
├── Gemfile.lock
├── .ruby-version
└── lib/
# Python equivalent (uv)
my_python_project/
├── pyproject.toml
├── uv.lock
├── .python-version  # managed by uv
└── src/
```

The Python ecosystem has more choices but less standardization than Ruby. uv is now the most Ruby-like tool and the default for new projects.
