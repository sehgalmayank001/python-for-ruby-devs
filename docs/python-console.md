# Basic Python Console

### Command Line Methods

```bash title="Most common - opens Python interpreter"
python

# For Python 3 specifically (on systems with both Python 2 and 3)
python3

# On Windows, might need
py
# or
py -3

# Check Python version first
python --version
python3 --version
```

### What You'll See

```python
Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> 
```

The `>>>` prompt is where you type Python commands (like Ruby's `irb(main):001>`)

## Ruby vs Python Console Comparison

| Ruby | Python | Purpose |
|------|--------|---------|
| `irb` | `python` | Basic interactive interpreter |
| `pry` | `ipython` | Enhanced interpreter with more features |
| - | `python -i script.py` | Run script then drop to console |

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby IRB Example**

</div>

<div markdown>

**Python Console Example**

</div>

<div markdown>

```ruby
$ irb
irb(main):001> puts "Hello World"
Hello World
=> nil
irb(main):002> x = 5
=> 5
irb(main):003> exit
```

</div>

<div markdown>

```python
$ python
>>> print("Hello World")
Hello World
>>> x = 5
>>> x
5
>>> exit()
```

</div>

</div>

## Different Ways to Start Python Console

### 1. Basic Python Interpreter

```bash title="Start basic Python console"
python
```

```bash title="Usage"
>>> 2 + 2
4
>>> name = "Alice"
>>> f"Hello {name}"
'Hello Alice'
>>> quit()  # or exit() or Ctrl+D (Linux/Mac) / Ctrl+Z (Windows)
```

### 2. Python with Script then Console

```bash title="Run script.py then drop to interactive mode"
python -i script.py

# Example: create test.py
echo "x = 10" > test.py
echo "print('Script loaded')" >> test.py

# Run and stay in console
python -i test.py
# Script loaded
# >>> x
# 10
```

### 3. Python Module as Script

```bash title="Run module then drop to console"
python -i -m module_name

# Example: run json module
python -i -m json.tool
```

## Enhanced Python Consoles

### IPython (Recommended)
IPython is like Ruby's Pry - much more powerful than basic `irb`:

```bash title="Install IPython"
uv add --dev ipython

# Start IPython
ipython
```

**IPython Features:**

- Syntax highlighting
- Tab completion
- Magic commands
- History
Better help system

```python
In [1]: print("Hello World")
Hello World

In [2]: ?print  # Get help on print function

In [3]: %who   # Magic command to list variables

In [4]: exit
```

### IDLE (Built-in GUI)

```bash title="Start Python IDLE (GUI)"
idle

# Or on some systems
python -m idlelib
```

## Console Usage Examples

### Basic Operations

```python
>>> # Math operations
>>> 2 + 2
4
>>> 10 / 3
3.3333333333333335
>>> 10 // 3
3

>>> # Variables
>>> name = "Alice"
>>> age = 30
>>> f"Hello {name}, you are {age}"
'Hello Alice, you are 30'

>>> # Lists
>>> numbers = [1, 2, 3, 4, 5]
>>> [x**2 for x in numbers]
[1, 4, 9, 16, 25]
```

### Import and Test Libraries

```python
>>> import datetime
>>> datetime.datetime.now()
datetime.datetime(2024, 1, 15, 14, 30, 25, 123456)

>>> from collections import Counter
>>> Counter(['a', 'b', 'a', 'c', 'b', 'a'])
Counter({'a': 3, 'b': 2, 'c': 1})
```

### Define Functions

```python
>>> def greet(name):
...     return f"Hello {name}!"
... 
>>> greet("World")
'Hello World!'
```

## Console Commands

### Getting Help

```python
>>> help()          # Interactive help
>>> help(print)     # Help on specific function
>>> dir()           # List current variables
>>> dir(str)        # List methods on string class
>>> type(42)        # Get type of object
<class 'int'>
```

### History and Editing

```python
# Arrow keys work for history (like IRB)
# Up arrow: previous command (whole multi-line blocks in 3.13+)
# Down arrow: next command
# Tab: auto-completion; 3.13+: F1 help, F2 history, F3 paste mode
```

### Exiting Console

```python
>>> exit()          # Function call, or just exit in 3.13+
>>> quit()          # Function call, or just quit in 3.13+  
>>> Ctrl+D          # Linux/Mac
>>> Ctrl+Z          # Windows
>>> import sys; sys.exit()  # Programmatic exit
```

## Platform-Specific Notes

### macOS

```bash title="Usually comes with Python 3"
python3

# If using uv
uv python install
uv run python

# Check which Python
which python3
```

### Windows

```bash title="Python Launcher (recommended)"
py
py -3        # Python 3 specifically
py -3.11     # Specific version

# Direct call (if in PATH)
python
python3
```

### Linux/Ubuntu

```bash title="Usually pre-installed"
python3

# If not installed
sudo apt update
sudo apt install python3

# With uv
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Advanced Console Usage

### Running Code from Files

```python
>>> exec(open('script.py').read())  # Execute file contents
>>> import script                   # Import as module
>>> from script import function_name
```

### Debugging with Console

```python title="Add breakpoint in code"
import pdb; pdb.set_trace()

# Or Python 3.7+
breakpoint()

# This drops you into debugger console
```

### Virtual Environment Console

```bash title="Activate virtual environment first"
source .venv/bin/activate  # Linux/Mac
# or
.venv\Scripts\activate     # Windows

# Then start Python
python
```

## IDE Integration

### VS Code

- `Ctrl+Shift+P` → "Python: Start Terminal REPL"
- Or use integrated terminal

### PyCharm

- Tools → Python or Debug Console
- Or use terminal pane

### Vim/Neovim

- Use `:terminal python`
- Or plugins like vim-slime

## Best Practices

### 1. Use IPython for Interactive Work

```bash
uv add --dev ipython
ipython
```

### 2. Create Aliases

```bash title="In .bashrc or .zshrc"
alias py="python3"
alias ipy="ipython"
```

### 3. Start with Project Context

```bash title="Navigate to project directory first"
cd my_project
python  # Now imports will work relative to project
```

### 4. Use Virtual Environments

```bash
uv venv
source .venv/bin/activate  # Linux/Mac
python  # Clean environment
```

## Quick Reference

| Command | Purpose | Ruby Equivalent |
|---------|---------|-----------------|
| `python` | Start Python console | `irb` |
| `ipython` | Enhanced Python console | `pry` |
| `python -i script.py` | Run script + console | `irb -r ./script.rb` |
| `exit()` | Exit console | `exit` |
| `help(obj)` | Get help | `show_doc` or `ri` |
| `dir(obj)` | List methods | `obj.methods` |

The Python console is your interactive playground for testing code, just like Ruby's IRB. IPython is highly recommended for a better experience!
