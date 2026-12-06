# Python Installation Guide for macOS

## ✅ 1. Install uv

```
brew install uv
```

Confirm installation:

```
uv --version
```

💡 uv installs Python for you and replaces `pip` and `python3 -m venv`, so no Homebrew Python or aliases needed.

---

## ✅ 2. Install  `direnv`  for Auto-Activation

```
brew install direnv
```

Add this to the **bottom of your `~/.zshrc`** (or `~/.bashrc` if using Bash):

```
eval "$(direnv hook zsh)"
```

Then reload:

```
source ~/.zshrc
```

---

## ✅ 3. Create a Python Project with  `.venv`

```
mkdir -p ~/projects/my-python-app
cd ~/projects/my-python-app
uv init
uv sync
```

---

## ✅ 4. Setup  `.envrc`  for  `direnv`

Inside the project directory:

```
echo "source .venv/bin/activate" > .envrc
direnv allow
```

🔒 Now every time you `cd` into this project, `.venv` auto-activates.

---

## ✅ 5. Confirm it works

From inside the project folder:

```
which python3
# → Should point to: ~/projects/my-python-app/.venv/bin/python3

echo $VIRTUAL_ENV
# → Should point to: ~/projects/my-python-app/.venv
```

Install a test package:

```
uv add requests
uv pip show requests
```

---
