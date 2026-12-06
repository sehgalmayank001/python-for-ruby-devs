# Python for Ruby Devs

I know how to do it in Ruby. How the heck do I do it in Python?

My notes from learning Python as a Ruby developer, published at
https://sehgalmayank001.github.io/python-for-ruby-devs/

## Run locally

```sh
uvx zensical serve
```

The pages come from my Logseq graph. `scripts/convert.py` turns the Logseq pages into the Markdown in `docs/`:

```sh
uv run --no-project --python 3.14 python scripts/convert.py <logseq pages dir> docs
```
