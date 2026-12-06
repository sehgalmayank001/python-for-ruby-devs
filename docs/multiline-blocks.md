# Multiline Blocks

**Great question!** Ruby's multiline blocks with `do...end` are one of its most elegant features. Python handles this differently but achieves similar results.

## 🧱 Ruby Multiline Blocks

### Ruby's Beautiful Multiline Syntax:

```ruby
# Ruby - multiline blocks with do...end
users.each do |user|
  puts "Processing user: #{user[:name]}"
  user[:processed_at] = Time.now
  user[:status] = 'active'

  if user[:email].present?
    send_welcome_email(user[:email])
    log_user_activity(user[:id], 'email_sent')
  end

  save_user(user)
end

# Ruby - complex processing with blocks
filtered_users = users.select do |user|
  user[:age] > 18 && 
  user[:active] && 
  user[:email_verified] &&
  user[:created_at] > 1.month.ago
end

# Ruby - nested blocks
categories.each do |category|
  puts "Processing category: #{category[:name]}"

  category[:items].each do |item|
    puts "  Processing item: #{item[:name]}"
    item[:processed] = true
    update_item(item)
  end

  puts "Finished category: #{category[:name]}"
end
```

## 🐍 Python Equivalents (Multiple Approaches)

### 1. For Loops (Most Common Python Pattern):

```python title="Python - explicit for loops (most Pythonic)"
for user in users:
  print(f"Processing user: {user['name']}")
  user['processed_at'] = datetime.now()
  user['status'] = 'active'
  
  if user.get('email'):
      send_welcome_email(user['email'])
      log_user_activity(user['id'], 'email_sent')
  
  save_user(user)

# Python - filtering with list comprehensions or functions
def is_valid_user(user):
  return (user.get('age', 0) > 18 and 
          user.get('active', False) and 
          user.get('email_verified', False) and 
          user.get('created_at', datetime.min) > one_month_ago)

filtered_users = [user for user in users if is_valid_user(user)]
# Or using filter:
filtered_users = list(filter(is_valid_user, users))

# Python - nested loops
for category in categories:
  print(f"Processing category: {category['name']}")
  
  for item in category['items']:
      print(f"  Processing item: {item['name']}")
      item['processed'] = True
      update_item(item)
  
  print(f"Finished category: {category['name']}")
```

### 2. Functions with Higher-Order Functions:

```python title="Python - define processing function, then apply it"
def process_user(user):
  """Multi-line user processing logic"""
  print(f"Processing user: {user['name']}")
  user['processed_at'] = datetime.now()
  user['status'] = 'active'
  
  if user.get('email'):
      send_welcome_email(user['email'])
      log_user_activity(user['id'], 'email_sent')
  
  save_user(user)

# Apply to all users
for user in users:
  process_user(user)

# Or using map (less common in Python)
list(map(process_user, users))
```

### 3. List Comprehensions for Complex Logic:

```python
# Python - list comprehensions can handle some multiline logic
processed_users = [
  {
      **user,
      'processed_at': datetime.now(),
      'status': 'active',
      'email_sent': send_welcome_email(user['email']) if user.get('email') else False
  }
  for user in users
  if user.get('age', 0) > 18
]
```

### 4. Generator Functions (For Lazy Processing):

```python title="Python - generator for memory-efficient processing"
def process_users_generator(users):
  """Generator that yields processed users one at a time"""
  for user in users:
      print(f"Processing user: {user['name']}")
      user['processed_at'] = datetime.now()
      user['status'] = 'active'
      
      if user.get('email'):
          send_welcome_email(user['email'])
          log_user_activity(user['id'], 'email_sent')
      
      save_user(user)
      yield user  # Return processed user

# Use the generator
processed_users = list(process_users_generator(users))
# Or iterate lazily:
for processed_user in process_users_generator(users):
  # Handle one user at a time
  pass
```

## 🎯 In Your FastAPI Codebase

Looking at your actual patterns, here's how multiline processing typically appears:

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby-Style Block Processing**

</div>

<div markdown>

**Python FastAPI Pattern**

</div>

<div markdown>

```ruby
# Ruby - what you might expect
conversations.each do |conversation|
  messages = fetch_messages(conversation[:id])

  messages.each do |message|
    if message[:needs_ai_response]
      response = generate_ai_response(message[:content])
      save_ai_response(conversation[:id], response)
      broadcast_to_websocket(conversation[:user_id], response)
    end
  end

  update_conversation_status(conversation[:id], 'processed')
end
```

</div>

<div markdown>

```python title="Python - your actual FastAPI style"
async def process_conversations(conversations: list[dict]):
  """Process multiple conversations with AI responses"""
  for conversation in conversations:
      messages = await fetch_messages(conversation['id'])
      
      for message in messages:
          if message.get('needs_ai_response'):
              response = await generate_ai_response(message['content'])
              await save_ai_response(conversation['id'], response)
              await broadcast_to_websocket(conversation['user_id'], response)
      
      await update_conversation_status(conversation['id'], 'processed')

# Usage in your FastAPI endpoint
@router.post("/process-conversations")
async def process_conversations_endpoint(
  conversation_ids: list[str],
  current_user: Annotated[User, Depends(get_current_user)],
  db: Annotated[AsyncSession, Depends(get_db)]
):
  conversations = await db.execute(
      select(Conversation).where(Conversation.id.in_(conversation_ids))
  )
  
  await process_conversations(conversations.scalars().all())
  return {"status": "processed", "count": len(conversation_ids)}
```

</div>

</div>

### Pydantic Validation (Replaces Ruby Block Validation):

```python title="Python - your Pydantic models handle complex validation"
class UserCreateRequest(BaseModel):
  email: EmailStr
  full_name: str = Field(..., min_length=1, max_length=255)
  phone_number: str | None = None
  
  @field_validator('full_name')
  @classmethod
  def validate_name(cls, v):
      """Multi-line validation logic"""
      if not v or not v.strip():
          raise ValueError('Name cannot be empty')
      
      # Remove extra whitespace
      v = v.strip()
      
      # Check for prohibited characters
      if any(char in v for char in ['<', '>', '{', '}']):
          raise ValueError('Name contains prohibited characters')
      
      # Capitalize properly
      return ' '.join(word.capitalize() for word in v.split())
```

## ⚡ Async Processing (Your FastAPI Specialty)

<div class="grid side-by-side" markdown>

<div markdown>

**Ruby Blocks Don't Handle Async Well**

</div>

<div markdown>

**Python Async is Perfect for This**

</div>

<div markdown>

```ruby
# Ruby - blocks don't naturally handle async operations
users.each do |user|
  # Can't easily await multiple operations
  email_result = send_email(user[:email])      # Blocking
  sms_result = send_sms(user[:phone])          # Blocking  
  db_result = save_user(user)                  # Blocking
end
```

</div>

<div markdown>

```python title="Python - async processing with your FastAPI patterns"
async def process_users_async(users: list[dict]):
  """Process users with concurrent operations"""
  for user in users:
      # Concurrent async operations
      email_task = send_email_async(user['email']) if user.get('email') else None
      sms_task = send_sms_async(user['phone']) if user.get('phone') else None
      db_task = save_user_async(user)
      
      # Wait for all operations
      tasks = [task for task in [email_task, sms_task, db_task] if task]
      if tasks:
          results = await asyncio.gather(*tasks, return_exceptions=True)
          
          # Handle results
          for i, result in enumerate(results):
              if isinstance(result, Exception):
                  logger.error(f"Task {i} failed: {result}")

# Or process users concurrently
async def process_all_users_concurrent(users: list[dict]):
  """Process all users concurrently"""
  tasks = [process_single_user_async(user) for user in users]
  results = await asyncio.gather(*tasks, return_exceptions=True)
  return results
```

</div>

</div>

## 📊 Comparison Summary

| **Ruby Multiline Blocks** | **Python Equivalent** | **When to Use** |
|---|---|---|
| `items.each do...end` | `for item in items:` | Always (most Pythonic) |
| `items.select do...end` | List comprehension or `filter()` | Simple filtering |
| `items.map do...end` | List comprehension or `map()` | Transformation |
| Complex block logic | Separate function + for loop | Complex processing |
| Nested blocks | Nested for loops | Nested iteration |
| Block with side effects | Async functions | Your FastAPI async operations |

## 💡 Python Philosophy vs Ruby Philosophy

**Ruby:** "Blocks make iteration elegant and readable"

```ruby
users.select { |u| u.active? }.map { |u| u.email }.each { |email| send_email(email) }
```

**Python:** "Explicit is better than implicit"

```python
active_users = [user for user in users if user.get('active')]
emails = [user['email'] for user in active_users]
for email in emails:
  send_email(email)

# Or more concisely:
for user in users:
  if user.get('active') and user.get('email'):
      send_email(user['email'])
```

## 🚀 Bottom Line

**Python doesn't have Ruby's elegant block syntax**, but achieves the same goals through:

1. ✅ **For loops** (explicit, readable)
2. ✅ **List comprehensions** (concise, functional)  
3. ✅ **Async functions** (better for your FastAPI use case)
4. ✅ **Generator functions** (memory efficient)

**In FastAPI development, you'll find Python's explicit approach actually works better** because:

- Async/await is built into the language
- Type hints make code self-documenting
- Error handling is more predictable
Database operations integrate naturally

**You might miss Ruby's elegant blocks initially, but Python's approach fits better with API development patterns!** 🎯
