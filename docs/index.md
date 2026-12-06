# Python for Ruby Devs

<p class="lead">I know how to do it in Ruby. How the heck do I do it in Python?</p>

Each section answers the question that follows from the one before.

## 1. How do I get Python and set up a project?

- How do I install Python? → [Python Installation Guide for macOS](installation.md)
- What's Bundler and the Gemfile here? → [Package Management](package-management.md)
- Where's IRB? → [Basic Python Console](python-console.md)

## 2. What does the basic language look like?

- How does control flow look? → [Iteration and Control Flow](iteration.md)
- What data types are there? → [Data Types](data-types.md)
- Wait, strings are immutable? In Ruby only symbols are. → [String Mutability](string-mutability.md)
- And why are there two string types? → [Bytes vs Str](bytes-vs-str.md)
- What replaces `to_s`, `to_i`, `to_a`? → [Type Conversion](type-conversion.md)
- Is there a style guide, like RuboCop? → [PEP 8 Style Guide](pep8.md)
- How does string interpolation look? → [String Formatting](string-formatting.md)

## 3. How do arguments, blocks and lambdas work?

- How do keyword arguments work? → [Named Arguments](named-arguments.md)
- What replaces blocks, procs and lambdas? → [Procs, Lambdas and Blocks](procs-lambdas-blocks.md)
- Is there a `->`? → [Stabby Lambda](stabby-lambda.md)
- How do I write a multi-line block? → [Multiline Blocks](multiline-blocks.md)

## 4. How do classes work?

- Classes, modules, mixins? → [OOP](oop.md)
- Where are `send`, `define_method`, `method_missing`? → [Meta-Programming](meta-programming.md)

## 5. How do I structure a real project?

- How do imports and folders work? → [Imports in Domain-Driven Systems](imports-ddd.md)

## 6. What replaces my Rails tools?

- What replaces ERB? → [Jinja](jinja.md)
- What replaces Sidekiq? → [Sidekiq to Celery Migration Guide](sidekiq-to-celery.md)
