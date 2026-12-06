# Bytes vs Str

## Understanding the Difference

Python treats text and binary data as **completely separate types**:

### `str` - Unicode Text

- Contains Unicode code points (human-readable text)
- No associated binary encoding
Used for text processing in your application logic

```python title="str examples"
text = "Hello World"
unicode_text = "Hello 世界 🌟"
special_chars = "café résumé naïve"
print(type(text))        # <class 'str'>
print(len(unicode_text)) # 10 (counts Unicode code points)
print(list("café"))      # ['c', 'a', 'f', 'é']
# Unicode escape sequences
accented = 'a\U00000300 propos'  # 'à propos'
print(list(accented))        # ['a', '`', ' ', 'p', 'r', 'o', 'p', 'o', 's']
print(accented)              # à propos
```

### `bytes` - Raw Binary Data

- Contains raw, unsigned 8-bit values
- No associated encoding (displayed as ASCII when printable)
Used for network I/O, file I/O, binary protocols

```python title="bytes examples"
binary_data = b"Hello"
raw_bytes = b'\x48\x65\x6c\x6c\x6f'  # Same as b"Hello"
mixed_bytes = b'h\x65llo'
print(type(binary_data))    # <class 'bytes'>
print(list(binary_data))    # [72, 101, 108, 108, 111] (ASCII values)
print(len(binary_data))     # 5 (counts bytes)
# Creating bytes from integers
data = bytes([72, 101, 108, 108, 111])  # b'Hello'
print(data)  # b'Hello'
```

### Key Difference

```python title="These look similar but are completely different types!"
str_version = "Hello"      # Unicode text
bytes_version = b"Hello"   # Binary data
print(str_version == bytes_version)    # False!
print(type(str_version))               # <class 'str'>
print(type(bytes_version))             # <class 'bytes'>
```

---

## The Unicode Sandwich Pattern

**Best Practice**: Keep your program's core working with `str` (Unicode text), and only convert to/from `bytes` at the boundaries.

```python
def process_user_data(user_input: str) -> str:
  """Core business logic works with Unicode strings."""
  # All internal processing uses str
  cleaned = user_input.strip().lower()
  processed = f"Processed: {cleaned}"
  return processed


def save_to_file(filename: str, content: str):
  """Boundary: convert str to bytes for file I/O."""
  # Convert to bytes at the boundary
  with open(filename, 'wb') as f:
      f.write(content.encode('utf-8'))


def load_from_file(filename: str) -> str:
  """Boundary: convert bytes to str when reading."""
  # Convert from bytes at the boundary
  with open(filename, 'rb') as f:
      raw_data = f.read()
      return raw_data.decode('utf-8')


# Usage - core logic only deals with str
user_text = "  HELLO WORLD  "
result = process_user_data(user_text)
save_to_file('output.txt', result)
loaded_text = load_from_file('output.txt')
```

---

## Encoding and Decoding

### Converting Between Types

```python title="str → bytes (encoding)"
text = "Hello 世界"
utf8_bytes = text.encode('utf-8')
latin1_bytes = text.encode('latin1', errors='ignore')  # Ignores unsupported chars
print(utf8_bytes)    # b'Hello \xe4\xb8\x96\xe7\x95\x8c'
print(latin1_bytes)  # b'Hello '
# bytes → str (decoding)
binary_data = b'Hello \xe4\xb8\x96\xe7\x95\x8c'
decoded_text = binary_data.decode('utf-8')
print(decoded_text)  # Hello 世界
```

### Common Encodings

```python
text = "Hello café"
# UTF-8 (most common, supports all Unicode)
utf8 = text.encode('utf-8')
print(utf8)  # b'Hello caf\xc3\xa9'
# ASCII (basic English only)
try:
  ascii_bytes = text.encode('ascii')
except UnicodeEncodeError as e:
  print(f"Can't encode to ASCII: {e}")
  ascii_bytes = text.encode('ascii', errors='ignore')  # b'Hello caf'
# Latin-1 (Western European)
latin1 = text.encode('latin-1')
print(latin1)  # b'Hello caf\xe9'
# Different encodings produce different bytes!
print(f"UTF-8 length: {len(utf8)}")      # 11 bytes
print(f"Latin-1 length: {len(latin1)}")  # 10 bytes
```

### Error Handling

```python title="Encoding errors"
problematic_text = "Hello 世界"
# Different error strategies
strategies = ['strict', 'ignore', 'replace', 'xmlcharrefreplace']
for strategy in strategies:
  try:
      result = problematic_text.encode('ascii', errors=strategy)
      print(f"{strategy}: {result}")
  except UnicodeEncodeError as e:
      print(f"{strategy}: Error - {e}")
```

```text title="Output"
strict: Error - 'ascii' codec can't encode characters in position 6-7: ordinal not in range(128)
ignore: b'Hello '
replace: b'Hello ??'
xmlcharrefreplace: b'Hello &#19990;&#30028;'
```

---

## Common Gotchas and Errors

### 1. Cannot Mix bytes and str

```python title="❌ These all fail with TypeError"
try:
  result = b'Hello' + ' World'  # Can't add bytes + str
except TypeError as e:
  print(f"Addition error: {e}")
try:
  result = 'Hello' + b' World'  # Can't add str + bytes
except TypeError as e:
  print(f"Addition error: {e}")
try:
  result = 'Hello' > b'Hello'   # Can't compare str vs bytes
except TypeError as e:
  print(f"Comparison error: {e}")
```

```python title="✅ These work - same types"
print(b'Hello' + b' World')  # b'Hello World'
print('Hello' + ' World')    # Hello World
print('Hello' == 'Hello')    # True
print(b'Hello' == b'Hello')  # True
# ⚠️ This is always False (even with same content)
print('Hello' == b'Hello')   # False - different types!
```

### 2. String Formatting Issues

```python
name = "Alice"
age_bytes = b"25"
```

```python title="❌ Can't format bytes into str"
try:
  message = "Hello %s, you are %s" % (name, age_bytes)
  print(message)  # Prints: Hello Alice, you are b'25' (not what we want!)
except Exception as e:
  print(f"Formatting error: {e}")
```

```python title="❌ Can't format str into bytes"
try:
  message = b"Hello %s, you are %s" % (name, age_bytes)
except TypeError as e:
  print(f"Bytes formatting error: {e}")
```

```python title="✅ Proper approaches"
# Convert everything to str
message = "Hello %s, you are %s" % (name, age_bytes.decode('utf-8'))
print(message)  # Hello Alice, you are 25
# Or convert everything to bytes
message = b"Hello %s, you are %s" % (name.encode('utf-8'), age_bytes)
print(message)  # b'Hello Alice, you are 25'
```

### 3. File Mode Confusion

```python title="❌ Wrong mode for data type"
try:
  with open('data.bin', 'w') as f:  # Text mode
      f.write(b'\xf1\xf2\xf3\xf4\xf5')  # bytes data - ERROR!
except TypeError as e:
  print(f"File write error: {e}")
try:
  with open('data.bin', 'wb') as f:  # Binary mode
      f.write('\xf1\xf2\xf3\xf4\xf5')  # str data - ERROR!
except TypeError as e:
  print(f"File write error: {e}")
```

```python title="✅ Correct combinations"
# Text mode + str data
with open('text.txt', 'w', encoding='utf-8') as f:
  f.write("Hello World")
# Binary mode + bytes data
with open('data.bin', 'wb') as f:
  f.write(b'\xf1\xf2\xf3\xf4\xf5')
```

---

## File Handling

### Text Files (Use 'r', 'w', 'a' modes)

```python title="Writing text files"
text_data = "Hello World\nLine 2 with émojis 🌟"
with open('text_file.txt', 'w', encoding='utf-8') as f:
  f.write(text_data)
# Reading text files
with open('text_file.txt', 'r', encoding='utf-8') as f:
  content = f.read()
  print(type(content))  # <class 'str'>
  print(content)
# ⚠️ Always specify encoding for text files!
# Default encoding varies by system (Windows vs Linux vs Mac)
import locale
print(f"System default encoding: {locale.getpreferredencoding()}")
```

### Binary Files (Use 'rb', 'wb', 'ab' modes)

```python title="Writing binary files"
binary_data = b'\xff\xd8\xff\xe0\x00\x10JFIF'  # JPEG header
with open('image.jpg', 'wb') as f:
  f.write(binary_data)
# Reading binary files
with open('image.jpg', 'rb') as f:
  content = f.read()
  print(type(content))  # <class 'bytes'>
  print(content[:20])   # First 20 bytes
```

### Mixed Reading Example

```python title="Same file, read different ways"
with open('mixed_data.txt', 'w', encoding='utf-8') as f:
  f.write("Hello 世界")
# Read as text
with open('mixed_data.txt', 'r', encoding='utf-8') as f:
  text_content = f.read()
  print(f"Text: {text_content!r}")        # 'Hello 世界'
  print(f"Length: {len(text_content)}")   # 8 characters
# Read as binary
with open('mixed_data.txt', 'rb') as f:
  binary_content = f.read()
  print(f"Binary: {binary_content!r}")    # b'Hello \xe4\xb8\x96\xe7\x95\x8c'
  print(f"Length: {len(binary_content)}") # 12 bytes
# Convert binary back to text
decoded = binary_content.decode('utf-8')
print(f"Decoded: {decoded!r}")             # 'Hello 世界'
```

---

## Helper Functions

### Type-Safe Conversion Functions

```python
def to_str(bytes_or_str, encoding='utf-8'):
  """Convert bytes or str to str."""
  if isinstance(bytes_or_str, bytes):
      return bytes_or_str.decode(encoding)
  elif isinstance(bytes_or_str, str):
      return bytes_or_str
  else:
      raise TypeError(f"Expected bytes or str, got {type(bytes_or_str)}")


def to_bytes(bytes_or_str, encoding='utf-8'):
  """Convert bytes or str to bytes."""
  if isinstance(bytes_or_str, str):
      return bytes_or_str.encode(encoding)
  elif isinstance(bytes_or_str, bytes):
      return bytes_or_str
  else:
      raise TypeError(f"Expected bytes or str, got {type(bytes_or_str)}")
```

```python title="Usage examples"
print(repr(to_str(b'foo')))      # 'foo'
print(repr(to_str('bar')))       # 'bar'
print(repr(to_bytes(b'foo')))    # b'foo'
print(repr(to_bytes('bar')))     # b'bar'


# Safe operations
def safe_concat(*items, encoding='utf-8'):
  """Concatenate mixed bytes/str as str."""
  return ''.join(to_str(item, encoding) for item in items)


result = safe_concat('Hello ', b'World', ' from ', b'Python')
print(result)  # Hello World from Python
```

### Advanced Helper Functions

```python
def detect_encoding(data: bytes) -> str:
  """Attempt to detect text encoding of bytes."""
  # Try common encodings
  encodings = ['ascii', 'utf-8', 'cp1252', 'latin-1']
  for encoding in encodings:
      try:
          data.decode(encoding)
          return encoding
      except UnicodeDecodeError:
          continue
  return 'unknown'


def safe_decode(data: bytes, fallback_encoding='latin-1') -> str:
  """Decode bytes to str with fallback."""
  encodings = ['utf-8', 'cp1252', fallback_encoding]
  for encoding in encodings:
      try:
          return data.decode(encoding)
      except UnicodeDecodeError:
          continue
  # Last resort - decode with errors='replace'
  return data.decode('utf-8', errors='replace')
```

```python title="Usage"
mystery_data = b'\xff\xfe\x48\x00\x65\x00\x6c\x00\x6c\x00\x6f\x00'
encoding = detect_encoding(mystery_data)
decoded = safe_decode(mystery_data)
print(f"Detected: {encoding}, Content: {decoded!r}")
```

---

## Practical Examples

### 1. Web API Client

```python
import urllib.request
import json


def fetch_api_data(url: str) -> dict:
  """Fetch JSON data from API (demonstrates bytes→str conversion)."""
  # HTTP response comes as bytes
  with urllib.request.urlopen(url) as response:
      raw_data = response.read()  # bytes
      print(f"Received {len(raw_data)} bytes")
      # Convert bytes to str for JSON parsing
      json_text = raw_data.decode('utf-8')
      return json.loads(json_text)
```

```python title="Usage"
# data = fetch_api_data('https://api.github.com/users/octocat')
```

### 2. File Processing

```python
def process_log_file(filename: str) -> dict:
  """Process log file and return statistics."""
  stats = {'total_lines': 0, 'error_lines': 0, 'warning_lines': 0}
  # Read as text with explicit encoding
  with open(filename, 'r', encoding='utf-8') as f:
      for line in f:  # str
          stats['total_lines'] += 1
          if 'ERROR' in line:
              stats['error_lines'] += 1
          elif 'WARNING' in line:
              stats['warning_lines'] += 1
  return stats


def backup_file_binary(source: str, destination: str):
  """Copy file as binary data."""
  # Read/write as bytes for exact copy
  with open(source, 'rb') as src, open(destination, 'wb') as dst:
      while chunk := src.read(8192):  # bytes
          dst.write(chunk)
```

### 3. Network Protocol Implementation

```python
import socket


def send_http_request(host: str, path: str) -> str:
  """Send HTTP request and return response."""
  # Create HTTP request as str
  request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\n\r\n"
  # Convert to bytes for network transmission
  request_bytes = request.encode('utf-8')
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
      sock.connect((host, 80))
      sock.sendall(request_bytes)  # Send bytes
      response_bytes = sock.recv(4096)  # Receive bytes
      response_text = response_bytes.decode('utf-8')  # Convert to str
  return response_text
```

```python title="Usage"
# response = send_http_request('example.com', '/')
```

### 4. Configuration File Handler

```python
import configparser
import json


class ConfigHandler:
  """Handle configuration in different formats."""

  def save_json_config(self, config: dict, filename: str):
      """Save config as JSON (text format)."""
      with open(filename, 'w', encoding='utf-8') as f:
          json.dump(config, f, indent=2, ensure_ascii=False)

  def load_json_config(self, filename: str) -> dict:
      """Load config from JSON."""
      with open(filename, 'r', encoding='utf-8') as f:
          return json.load(f)

  def save_binary_config(self, config: dict, filename: str):
      """Save config as binary (pickle format)."""
      import pickle
      with open(filename, 'wb') as f:
          pickle.dump(config, f)

  def load_binary_config(self, filename: str) -> dict:
      """Load config from binary."""
      import pickle
      with open(filename, 'rb') as f:
          return pickle.load(f)
```

```python title="Usage"
handler = ConfigHandler()
config = {'name': 'MyApp', 'version': '1.0', 'settings': {'debug': True}}
# Text format - human readable
handler.save_json_config(config, 'config.json')
loaded_json = handler.load_json_config('config.json')
# Binary format - more efficient
handler.save_binary_config(config, 'config.pkl')
loaded_binary = handler.load_binary_config('config.pkl')
```

---

## Ruby vs Python Comparison

### String Handling Differences

| Concept         | Ruby                           | Python                            |
| --------------- | ------------------------------ | --------------------------------- |
| **String type** | One `String` class             | Two types: `str` and `bytes`      |
| **Encoding**    | String has encoding attribute  | Separate encode/decode operations |
| **Binary data** | String with binary encoding    | Distinct `bytes` type             |
| **File I/O**    | Mode determines interpretation | Mode + type must match            |

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby String Examples**

</div>

<div markdown>

**Python Equivalent**

</div>

<div markdown>

```ruby
# Ruby - one String type with encoding
text = "Hello World"
text.encoding  # => #<Encoding:UTF-8>
# Ruby - same type, different encoding
binary = "\xFF\xFE\x48\x00".force_encoding('UTF-16LE')
binary.encoding  # => #<Encoding:UTF-16LE>
# Ruby - automatic conversion
text + binary.encode('UTF-8')  # Works with conversion
# Ruby - file handling
File.open('data.txt', 'w') {|f| f.write("text") }      # Text
File.open('data.bin', 'wb') {|f| f.write("\xFF\xFE") } # Binary
```

</div>

<div markdown>

```python title="Python - distinct types"
text = "Hello World"           # str
binary = b"\xFF\xFE\x48\x00"  # bytes
# Python - must explicitly convert
text + binary.decode('utf-16le')  # Explicit conversion required
# Python - file handling must match types
with open('data.txt', 'w', encoding='utf-8') as f: f.write("text")       # str → text mode
with open('data.bin', 'wb') as f: f.write(b"\xFF\xFE") # bytes → binary mode
```

</div>

</div>

### Migration Tips for Ruby Developers

1. **Think in terms of two types**: Ruby's unified String becomes Python's `str` + `bytes`

2. **Be explicit about conversion**: Ruby's automatic encoding conversion becomes explicit `.encode()`/`.decode()`

3. **Match file modes**: Ruby's flexibility becomes Python's strict mode-type matching

4. **Use the Unicode Sandwich**: Keep core logic in `str`, convert at boundaries

---

## Best Practices

### 1. Unicode Sandwich Pattern

```python title="✅ Good - convert at boundaries"
def process_user_input(raw_input: bytes) -> bytes:
  # Convert to str at input boundary
  text = raw_input.decode('utf-8')
  # Process as str (Unicode)
  processed = text.strip().title()
  # Convert to bytes at output boundary
  return processed.encode('utf-8')
```

### 2. Always Specify Encoding

```python title="✅ Good - explicit encoding"
with open('data.txt', 'r', encoding='utf-8') as f:
  content = f.read()
with open('output.txt', 'w', encoding='utf-8') as f:
  f.write("Hello 世界")
```

```python title="❌ Bad - platform-dependent default encoding"
with open('data.txt', 'r') as f:  # Encoding depends on system!
  content = f.read()
```

### 3. Handle Encoding Errors Gracefully

```python title="✅ Good - handle errors appropriately"
def safe_decode(data: bytes) -> str:
  try:
      return data.decode('utf-8')
  except UnicodeDecodeError:
      # Log the error and use fallback
      print(f"Failed to decode as UTF-8, using fallback")
      return data.decode('utf-8', errors='replace')
```

```python title="✅ Good - validate input types"
def process_text(text_data):
  if not isinstance(text_data, str):
      raise TypeError(f"Expected str, got {type(text_data)}")
  return text_data.upper()
```

### 4. Use Type Hints

```python title="✅ Good - clear type expectations"
def save_data(filename: str, data: str, encoding: str = 'utf-8') -> None:
  with open(filename, 'w', encoding=encoding) as f:
      f.write(data)


def load_binary(filename: str) -> bytes:
  with open(filename, 'rb') as f:
      return f.read()
```

```python title="✅ Good - helper for mixed input"
def normalize_to_str(data: str | bytes, encoding: str = 'utf-8') -> str:
  if isinstance(data, bytes):
      return data.decode(encoding)
  return data
```

### 5. Common Patterns

```python title="Configuration loading"
def load_config(filename: str) -> dict:
  """Load JSON config with proper encoding."""
  with open(filename, 'r', encoding='utf-8') as f:
      return json.load(f)


# Network data processing
def process_api_response(response_bytes: bytes) -> dict:
  """Process JSON API response."""
  json_text = response_bytes.decode('utf-8')
  return json.loads(json_text)


# File content comparison
def files_equal(file1: str, file2: str) -> bool:
  """Compare two files byte by byte."""
  with open(file1, 'rb') as f1, open(file2, 'rb') as f2:
      return f1.read() == f2.read()


# Safe string concatenation
def join_mixed(*items, separator: str = ' ') -> str:
  """Join mixed str/bytes items as str."""
  str_items = [to_str(item) for item in items]
  return separator.join(str_items)
```

---

## Summary

### Key Takeaways

1. **Two distinct types**: `str` (Unicode) and `bytes` (binary) cannot be mixed

2. **Explicit conversion**: Use `.encode()` and `.decode()` to convert between types

3. **Unicode Sandwich**: Convert to `str` at input, process as `str`, convert to `bytes` at output

4. **File modes matter**: Text modes (`'r'`, `'w'`) for `str`, binary modes (`'rb'`, `'wb'`) for `bytes`

5. **Always specify encoding**: Don't rely on system defaults

6. **Handle errors**: Use appropriate error handling strategies for encoding/decoding

### Common Mistakes to Avoid

- ❌ Mixing `str` and `bytes` in operations
- ❌ Using wrong file mode for data type
- ❌ Relying on system default encoding
- ❌ Ignoring encoding errors
- ❌ Comparing `str` and `bytes` for equality

### When to Use Each Type

**Use **`**str**`** for:**

- User interface text
- Configuration values
- Log messages
- Business logic processing
JSON/XML content

**Use **`**bytes**`** for:**

- Network protocols
- Binary file formats
- Cryptographic operations
- Image/video/audio data
Database binary fields

This understanding is crucial for robust Python applications, especially when dealing with international users, file I/O, or network communications!
