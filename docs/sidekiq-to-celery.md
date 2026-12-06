# Sidekiq to Celery Migration Guide

## Quick Reference (Brief Overview)

| Sidekiq (Ruby)                          | Celery (Python)                                                             | Notes                 |
| --------------------------------------- | --------------------------------------------------------------------------- | --------------------- |
| `SomeWorker.perform_async(arg1, arg2)`  | `some_task.delay(arg1, arg2)` or `some_task.apply_async(args=[arg1, arg2])` | Basic async execution |
| `SomeWorker.perform_in(5.minutes, arg)` | `some_task.apply_async(args=[arg], countdown=300)`                          | Delayed execution     |
| `sidekiq_options queue: :high_priority` | `@app.task(queue='high_priority')`                                          | Queue assignment      |
| `sidekiq_options retry: 3`              | `@app.task(autoretry_for=(Exception,), max_retries=3)`                      | Retry configuration   |
| **Redis**                               | **Redis/RabbitMQ/SQS**                                                      | Message broker        |
| **sidekiq-scheduler**                   | **celery-beat**                                                             | Scheduled tasks       |
| `include Sidekiq::Job`                  | `@app.task`                                                                 | Task definition       |

## Current Project Analysis

Based on your current setup, here's what needs to be migrated:

### Sidekiq Configuration (config/sidekiq.yml)

```yaml
:concurrency: 4
:queues:
- default
- [message_processing, 2] # Priority queue
- notifications
- oneoffs
- message_updates
- weekly_reports
```

### Scheduled Jobs (config/sidekiq-schedule.yml)

```yaml
expire_old_reports:
  cron: "0 0 * * 1" # Weekly Monday 12 AM
  class: "Reports::ExpireWorker"
  queue: weekly_reports
```

### Current Worker Patterns

```ruby
class AudioTranscriptionWorker < BaseWorker
  sidekiq_options queue: :message_processing,
    retry: 3,
    dead: false,
    backtrace: true
  def perform(audio_data, user_id, audio_format, ...)
    Audio::TranscriptionService.call(
      audio_data: audio_data,
      user_id: user_id,
      # ...
    )
  end
end
# Usage:
AudioTranscriptionWorker.perform_async(audio_data, user_id, format)
Billing::CalculateWorker.perform_in(5.seconds, message_id)
```

---

## Detailed Migration Guide

## 1. Environment Setup

### Install Celery and Dependencies

```bash
uv add "celery[redis]"  # For Redis broker
# OR
uv add "celery[sqs]"    # For AWS SQS
# OR
uv add celery  # For RabbitMQ
# Additional packages
uv add flower  # For monitoring (like Sidekiq Web UI)
```

### Project Structure

```
your_python_project/
├── celery_app.py          # Celery configuration (replaces sidekiq.rb)
├── celeryconfig.py        # Settings (replaces sidekiq.yml)
├── tasks/                 # Workers directory (replaces app/workers/)
│   ├── __init__.py
│   ├── base_task.py       # Base task class
│   ├── audio_tasks.py     # Audio processing tasks
│   ├── message_tasks.py   # Message processing tasks
│   └── report_tasks.py    # Report-related tasks
├── services/              # Service classes (similar to your current structure)
├── pyproject.toml
└── uv.lock
```

## 2. Celery Configuration

### celery_app.py (Main Celery Instance)

```python
from celery import Celery
from kombu import Queue
import os
# Create Celery instance (replaces Sidekiq.configure_server)
app = Celery('myapp_tasks', task_cls='tasks.base_task:BaseTask')
# Load configuration
app.config_from_object('celeryconfig')
# Auto-discover tasks in all modules (like Rails autoloading)
app.autodiscover_tasks([
  'tasks.audio_tasks',          # AudioTranscriptionWorker, etc.
  'tasks.message_tasks',        # EmbeddingGenerationWorker, MessageArchiveWorker
  'tasks.report_tasks',         # All your report-related workers
  'tasks.oneoff_tasks',         # One-off processing tasks
])
"""
DETAILED EXPLANATION: autodiscover_tasks()
In Ruby/Rails, you don't need to explicitly require worker files because of Rails' autoloading:
  # Ruby - Rails automatically finds and loads workers
  app/workers/audio_transcription_worker.rb  # ← Automatically available
  app/workers/embedding_generation_worker.rb # ← Automatically available
In Python/Celery, you must explicitly tell Celery where to find your tasks:
  # Python - Must explicitly discover tasks
  tasks/audio_tasks.py     # ← Must be listed in autodiscover_tasks
  tasks/message_tasks.py   # ← Must be listed in autodiscover_tasks
This is equivalent to having an initializer that requires all your worker files:
  # Ruby equivalent (if Rails didn't have autoloading)
  Dir[Rails.root.join('app/workers/**/*.rb')].each { |f| require f }
Benefits of explicit discovery:
- ✅ Faster startup (only loads what you specify)
- ✅ Clear dependencies (you know exactly what's loaded)
- ✅ Better for large applications (no scanning overhead)
"""
# Queue routing (replaces Sidekiq queue assignment per worker): task_routes lives in celeryconfig.py
"""
DETAILED EXPLANATION: task_routes
In Sidekiq, you assign queues per worker class:
  # Ruby - Queue assignment per worker
  class AudioTranscriptionWorker < BaseWorker
    sidekiq_options queue: :message_processing  # ← Individual assignment
  end
  class EmbeddingGenerationWorker < BaseWorker
    sidekiq_options queue: :message_updates     # ← Individual assignment
  end
In Celery, you can do BOTH individual assignment AND pattern-based routing:
Method 1: Individual assignment (like Sidekiq)
  @app.task(queue='message_processing')        # ← Like sidekiq_options
  def process_audio_transcription():
      pass
Method 2: Pattern-based routing (more powerful)
  app.conf.task_routes = {
      'tasks.audio_tasks.*': {'queue': 'message_processing'},  # All audio tasks
      'tasks.report_tasks.*': {'queue': 'weekly_reports'},     # All report tasks
  }
Pattern matching benefits:
- ✅ Group related tasks automatically
- ✅ Easier to reorganize queues
- ✅ Less repetitive than individual assignment
- ✅ Can override with specific task decorators if needed
Pattern matching examples:
  'tasks.audio_tasks.*'                    # Matches: tasks.audio_tasks.process_transcription
  'tasks.audio_tasks.process_*'            # Matches: tasks.audio_tasks.process_transcription
  'tasks.*.urgent_*'                       # Matches: tasks.any_module.urgent_anything
Ruby equivalent (conceptual):
  # If Sidekiq had pattern-based routing
  Sidekiq.configure_server do |config|
    config.queue_routes = {
      /AudioTranscription.*Worker/ => :message_processing,
      /.*Report.*Worker/ => :weekly_reports,
    }
  end
"""


# Advanced: Dynamic task discovery (like Rails engines)
def discover_tasks_from_apps(app_list):
  """
  Dynamically discover tasks from multiple Django apps or modules
  Similar to how Rails engines automatically load workers
  """
  discovered = []
  for app_name in app_list:
      try:
          # Try to import tasks module from each app
          tasks_module = f"{app_name}.tasks"
          __import__(tasks_module)
          discovered.append(tasks_module)
      except ImportError:
          # Skip apps without tasks
          continue
  return discovered


# Usage for large applications
# auto_discovered = discover_tasks_from_apps(['users', 'orders', 'payments', 'notifications'])
# app.autodiscover_tasks(auto_discovered)
# Advanced: Conditional task routing (like Rails environments)
import os


def get_task_routes():
  """
  Environment-specific task routing
  Like having different Sidekiq configs per Rails environment
  """
  base_routes = {
      'tasks.audio_tasks.*': {'queue': 'message_processing'},
      'tasks.report_tasks.*': {'queue': 'weekly_reports'},
  }
  if os.getenv('ENVIRONMENT') == 'development':
      # In development, route everything to default queue for simplicity
      return {task: {'queue': 'default'} for task in base_routes.keys()}
  elif os.getenv('ENVIRONMENT') == 'production':
      # In production, add priority routing
      base_routes.update({
          'tasks.audio_tasks.urgent_*': {'queue': 'high_priority'},
          'tasks.*.critical_*': {'queue': 'critical'},
      })
  return base_routes


# Usage: only in place of task_routes in celeryconfig.py (this assignment overwrites it)
# app.conf.task_routes = get_task_routes()
if __name__ == '__main__':
  app.start()
```

### celeryconfig.py (Replaces sidekiq.yml)

```python
import os
import ssl
from kombu import Queue
# Broker settings (replaces Redis configuration)
broker_url = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
result_backend = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
# Worker settings (replaces :concurrency: 4)
worker_concurrency = 4
worker_prefetch_multiplier = 1
# Queue configuration (replaces your queue setup)
task_default_queue = 'default'  # Like Sidekiq's default queue
task_queues = (
  Queue('default'),
  Queue('message_processing'),  # Replaces your [ message_processing, 2 ] priority
  Queue('notifications'),
  Queue('oneoffs'),
  Queue('message_updates'),
  Queue('weekly_reports'),
)
"""
DETAILED EXPLANATION: Queue Configuration & Priority Handling
Your current Sidekiq setup (config/sidekiq.yml):
  :queues:
    - default                    # Standard priority
    - [ message_processing, 2 ]  # High priority (weight 2)
    - notifications              # Standard priority
    - oneoffs                    # Standard priority
    - message_updates            # Standard priority
    - weekly_reports             # Standard priority
In Sidekiq, queue priority is handled with weights:
  [ message_processing, 2 ]  # This queue gets 2x more attention
In Celery, queue priority is handled differently:
Method 1: Worker-level queues (queue order doesn't set priority)
  # Worker gives equal weight to all listed queues, whatever the order
  celery -A celery_app worker -Q message_processing,default,notifications,oneoffs
Method 2: Message-level priority (within same queue)
  task.apply_async(args=[...], priority=0)  # Redis: 0-9, lower = more priority (needs queue_order_strategy='priority')
Method 3: Separate workers for high-priority queues (RECOMMENDED for your setup)
  # Dedicated high-priority worker (replaces weight 2 behavior)
  celery -A celery_app worker -Q message_processing --concurrency=4 --hostname=priority-worker@%h
  # General worker for other queues
  celery -A celery_app worker -Q default,notifications,oneoffs,message_updates,weekly_reports --concurrency=2
Your migration strategy:
Since your message_processing queue had weight 2, we'll use Method 3 to ensure
audio transcription and high-priority tasks get dedicated processing power.
Startup commands to replace your Sidekiq setup:
  # High-priority worker (replaces weight 2 behavior)
  celery -A celery_app worker -Q message_processing --concurrency=2 --loglevel=info &
  # General worker for standard queues
  celery -A celery_app worker -Q default,notifications,oneoffs,message_updates,weekly_reports --concurrency=2 --loglevel=info &
  # Scheduled tasks worker
  celery -A celery_app beat --loglevel=info &
Benefits over Sidekiq weights:
- ✅ True isolation (high-priority tasks never wait for low-priority ones)
- ✅ Independent scaling (scale high-priority workers separately)
- ✅ Better resource allocation (dedicated CPU/memory per queue type)
- ✅ Easier monitoring (separate worker processes to track)
"""
# Route specific tasks to queues (replaces sidekiq_options queue:)
task_routes = {
  'tasks.audio_tasks.process_audio_transcription': {
      'queue': 'message_processing'
  },
  'tasks.message_tasks.generate_embedding': {
      'queue': 'message_updates'
  },
  'tasks.report_tasks.*': {
      'queue': 'weekly_reports'
  },
  'tasks.oneoff_tasks.*': {
      'queue': 'oneoffs'
  },
}
# Retry settings (replaces sidekiq_options retry:): max_retries / default_retry_delay are set on BaseTask
# Serialization (equivalent to Sidekiq's JSON serialization)
task_serializer = 'json'
accept_content = ['json']
result_serializer = 'json'
# Timezone settings
timezone = 'UTC'
enable_utc = True
# Monitoring (equivalent to Sidekiq Web UI)
worker_send_task_events = True
task_send_sent_event = True
# Security (equivalent to your SSL settings)
broker_use_ssl = {
  'ssl_cert_reqs': ssl.CERT_REQUIRED,
  'ssl_ca_certs': None,
  'ssl_certfile': None,
  'ssl_keyfile': None,
}
```

## 3. Worker Migration

### Base Task Class (Replaces BaseWorker)

```python title="tasks/base_task.py"
from celery import Task
from celery_app import app
import logging
logger = logging.getLogger(__name__)


class BaseTask(Task):
  """Base task class with common functionality"""
  max_retries = 3  # Replaces sidekiq_options retry: 3
  default_retry_delay = 60  # seconds

  def on_failure(self, exc, task_id, args, kwargs, einfo):
      """Handle task failure (replaces sidekiq_retries_exhausted)"""
      logger.error(f"Task {self.name} failed: {exc}")
      # Add custom failure handling here

  def on_retry(self, exc, task_id, args, kwargs, einfo):
      """Handle task retry"""
      logger.warning(f"Task {self.name} retrying: {exc}")

  def on_success(self, retval, task_id, args, kwargs):
      """Handle task success"""
      logger.info(f"Task {self.name} completed successfully")


# Set as default base class
app.Task = BaseTask
```

### Audio Processing Worker Migration

```python title="tasks/audio_tasks.py"
from celery_app import app
from services.audio.process_transcription_service import ProcessTranscriptionService
import logging
logger = logging.getLogger(__name__)


@app.task(
  bind=True,  # Equivalent to having access to 'self'
  queue='message_processing',  # Replaces sidekiq_options queue:
  max_retries=3,  # Replaces retry: 3
  default_retry_delay=60,
)
def process_audio_transcription(
  self,
  audio_data,
  user_id,
  audio_format,
  output_audio_format,
  send_audio_file=False,
  is_retry_exhausted=False
):
  """
  Replaces AudioTranscriptionWorker
  """
  try:
      result = ProcessTranscriptionService.call(
          audio_data=audio_data,
          user_id=user_id,
          audio_format=audio_format,
          output_audio_format=output_audio_format,
          send_audio_file=send_audio_file,
          is_retry_exhausted=is_retry_exhausted,
      )
      if result.get('status') != 'success':
          raise Exception(result.get('message', 'Processing failed'))
      return result
  except Exception as exc:
      logger.error(f"Audio transcription failed: {exc}")
      # Handle retry exhausted (replaces sidekiq_retries_exhausted)
      if self.request.retries >= self.max_retries and not is_retry_exhausted:
          return process_audio_transcription.apply_async(
              args=[audio_data, user_id, audio_format,
                    output_audio_format, send_audio_file, True]
          )
      # Retry the task
      raise self.retry(exc=exc)


# Alternative: More Pythonic approach using class-based tasks
class AudioTranscriptionTask(app.Task):
  """Class-based task (more similar to Ruby class structure)"""
  queue = 'message_processing'
  max_retries = 3
  default_retry_delay = 60

  def run(self, audio_data, user_id, audio_format,
          output_audio_format, send_audio_file=False, is_retry_exhausted=False):
      """Main task execution"""
      try:
          result = ProcessTranscriptionService.call(
              audio_data=audio_data,
              user_id=user_id,
              audio_format=audio_format,
              output_audio_format=output_audio_format,
              send_audio_file=send_audio_file,
              is_retry_exhausted=is_retry_exhausted,
          )
          if result.get('status') != 'success':
              raise Exception(result.get('message', 'Processing failed'))
          return result
      except Exception as exc:
          raise self.retry(exc=exc)

  def on_failure(self, exc, task_id, args, kwargs, einfo):
      """Handle failure with retry exhausted flag"""
      logger.error(f"Audio transcription failed permanently: {exc}")
      # Call with retry exhausted flag (once)
      if not kwargs.get('is_retry_exhausted'):
          return self.apply_async(args=args, kwargs={**kwargs, 'is_retry_exhausted': True})


# Register the class-based task
audio_transcription_task = app.register_task(AudioTranscriptionTask())
```

### Message Processing Worker Migration

```python title="tasks/message_tasks.py"
from celery_app import app
from services.message_processing.embedding_generation_service import EmbeddingGenerationService
import logging
logger = logging.getLogger(__name__)


@app.task(
  queue='message_updates',
  max_retries=3,
  bind=True
)
def generate_embedding(self, message_id):
  """
  Replaces EmbeddingGenerationWorker
  """
  try:
      result = EmbeddingGenerationService.call(message_id=message_id)
      if result.get('status') != 'success':
          error_msg = result.get('message', 'Embedding generation failed')
          logger.error(f"EmbeddingGenerationService failed: {error_msg}")
          raise Exception(error_msg)
      return result
  except Exception as exc:
      logger.error(f"Failed to generate embeddings for message {message_id}: {exc}")
      raise self.retry(exc=exc)


@app.task(queue='default')
def archive_message(conversation_id, user_id):
  """
  Replaces MessageArchiveWorker
  """
  try:
      # Your archiving logic here
      logger.info(f"Archiving message for conversation {conversation_id}")
      return {"status": "success", "conversation_id": conversation_id}
  except Exception as exc:
      logger.error(f"Failed to archive message: {exc}")
      raise


@app.task(queue='default')
def calculate_billing(message_id):
  """
  Replaces Billing::CalculateWorker
  """
  try:
      # Your billing logic here
      logger.info(f"Calculating billing for message {message_id}")
      return {"status": "success", "message_id": message_id}
  except Exception as exc:
      logger.error(f"Failed to calculate billing: {exc}")
      raise
```

## 4. Scheduled Tasks Migration

### Celery Beat Configuration (Replaces sidekiq-schedule.yml)

```python title="In celeryconfig.py, add:"
from celery.schedules import crontab
# Scheduled tasks (replaces sidekiq-schedule.yml)
beat_schedule = {
  # expire_old_reports - Replaces "0 0 * * 1"
  'expire-old-reports': {
      'task': 'tasks.report_tasks.expire_old_reports',
      'schedule': crontab(hour=0, minute=0, day_of_week=1),  # Monday 12 AM
  },
  # schedule_report_notifications - Replaces "0 13 * * 1"
  'schedule-report-notifications': {
      'task': 'tasks.report_tasks.schedule_initial_notifications',
      'schedule': crontab(hour=13, minute=0, day_of_week=1),  # Monday 1 PM
  },
  # update_next_show_date - Replaces "0 3 * * 2,3,4,5"
  'update-next-show-date': {
      'task': 'tasks.report_tasks.update_next_show_date',
      'schedule': crontab(hour=3, minute=0, day_of_week='2,3,4,5'),  # Tue-Fri 3 AM
  },
  # schedule_report_reminder_notifications - Replaces "0 6 * * 3,4,5,6"
  'schedule-report-reminders': {
      'task': 'tasks.report_tasks.schedule_reminder_notifications',
      'schedule': crontab(hour=6, minute=0, day_of_week='3,4,5,6'),  # Wed-Sat 6 AM
  },
  # weekly_report_scores_calculation - Replaces "0 2 * * 1"
  'weekly-report-scores': {
      'task': 'tasks.report_tasks.calculate_weekly_scores',
      'schedule': crontab(hour=2, minute=0, day_of_week=1),  # Monday 2 AM
  },
  # organization_scores_calculation - Replaces "0 7 * * 1"
  'organization-scores': {
      'task': 'tasks.report_tasks.calculate_organization_scores',
      'schedule': crontab(hour=7, minute=0, day_of_week=1),  # Monday 7 AM
  },
}
```

### Report Tasks Implementation

```python title="tasks/report_tasks.py"
from celery_app import app
import logging
logger = logging.getLogger(__name__)


@app.task(queue='weekly_reports')
def expire_old_reports():
  """
  Replaces Reports::ExpireWorker
  """
  try:
      # Your expiration logic here
      logger.info("Expiring old reports from previous week")
      return {"status": "success", "expired_count": 0}
  except Exception as exc:
      logger.error(f"Failed to expire old reports: {exc}")
      raise


@app.task(queue='weekly_reports')
def schedule_initial_notifications():
  """
  Replaces Reports::ScheduleInitialNotificationsWorker
  """
  try:
      logger.info("Scheduling initial report notifications")
      return {"status": "success", "scheduled_count": 0}
  except Exception as exc:
      logger.error(f"Failed to schedule notifications: {exc}")
      raise


@app.task(queue='weekly_reports')
def update_next_show_date():
  """
  Replaces Reports::UpdateNextShowDateWorker
  """
  try:
      logger.info("Updating next show dates for pending reports")
      return {"status": "success", "updated_count": 0}
  except Exception as exc:
      logger.error(f"Failed to update show dates: {exc}")
      raise


@app.task(queue='weekly_reports')
def schedule_reminder_notifications():
  """
  Replaces Reports::ScheduleReminderNotificationsWorker
  """
  try:
      logger.info("Scheduling report reminder notifications")
      return {"status": "success", "scheduled_count": 0}
  except Exception as exc:
      logger.error(f"Failed to schedule reminders: {exc}")
      raise


@app.task(queue='weekly_reports')
def calculate_weekly_scores():
  """
  Replaces OrganizationReportScores::WeeklyCalculationWorker
  """
  try:
      logger.info("Calculating weekly report scores")
      return {"status": "success", "calculated_count": 0}
  except Exception as exc:
      logger.error(f"Failed to calculate weekly scores: {exc}")
      raise


@app.task(queue='weekly_reports')
def calculate_organization_scores():
  """
  Replaces OrganizationScores::CalculationWorker
  """
  try:
      logger.info("Calculating organization scores")
      return {"status": "success", "calculated_count": 0}
  except Exception as exc:
      logger.error(f"Failed to calculate organization scores: {exc}")
      raise
```

## 5. Usage Pattern Migration

### Async Job Execution

```ruby
# Sidekiq (Current)
AudioTranscriptionWorker.perform_async(audio_data, user_id, format)
EmbeddingGenerationWorker.perform_async(message_id)
```

```python title="Celery (New)"
from tasks.audio_tasks import process_audio_transcription
from tasks.message_tasks import generate_embedding
from uuid import uuid4
# Method 1: Using delay() - simple
process_audio_transcription.delay(audio_data, user_id, format, output_format)
generate_embedding.delay(message_id)
# Method 2: Using apply_async() - more control
process_audio_transcription.apply_async(
  args=[audio_data, user_id, format, output_format],
  queue='message_processing'
)


# Method 3: Django/Flask integration
def process_audio_upload(request):
  audio_data = request.files['audio']
  audio_path = f"uploads/{uuid4()}.wav"
  audio_data.save(audio_path)
  user_id = request.user.id
  # Queue the task
  task = process_audio_transcription.delay(audio_path, user_id, 'wav', 'mp3')
  return {"task_id": task.id, "status": "queued"}
```

### Delayed Job Execution

```ruby
# Sidekiq (Current)
Billing::CalculateWorker.perform_in(5.seconds, message_id)
```

```python title="Celery (New)"
from tasks.message_tasks import calculate_billing
# Method 1: Using countdown (seconds)
calculate_billing.apply_async(
  args=[message_id],
  countdown=5
)
# Method 2: Using eta (specific time)
from datetime import UTC, datetime, timedelta
calculate_billing.apply_async(
  args=[message_id],
  eta=datetime.now(UTC) + timedelta(seconds=5)
)
# Method 3: More complex scheduling
calculate_billing.apply_async(
  args=[message_id],
  countdown=300,  # 5 minutes
  retry=True,
  retry_policy={
      'max_retries': 3,
      'interval_start': 60,
      'interval_step': 60,
  }
)
```

## 6. Service Integration Patterns

### Maintaining Your Service Architecture

```python title="services/audio/process_transcription_service.py"
class ProcessTranscriptionService:
  """Keep your existing service structure"""

  @classmethod
  def call(cls, audio_data, user_id, audio_format,
           output_audio_format, send_audio_file=False,
           is_retry_exhausted=False):
      """Your existing service logic"""
      instance = cls(
          audio_data=audio_data,
          user_id=user_id,
          audio_format=audio_format,
          output_audio_format=output_audio_format,
          send_audio_file=send_audio_file,
          is_retry_exhausted=is_retry_exhausted
      )
      return instance.perform()

  def __init__(self, **kwargs):
      for key, value in kwargs.items():
          setattr(self, key, value)

  def perform(self):
      # Your transcription logic
      try:
          # Process the audio
          result = self._process_audio()
          return {"status": "success", "result": result}
      except Exception as e:
          return {"status": "error", "message": str(e)}

  def _process_audio(self):
      # Implementation details
      pass
```

## 7. Error Handling and Monitoring

### Error Handling Migration

```python title="Equivalent to sidekiq_retries_exhausted"
from celery.exceptions import MaxRetriesExceededError


@app.task(bind=True, max_retries=3)
def risky_task(self, data):
  try:
      # Your risky operation
      result = process_data(data)
      return result
  except Exception as exc:
      try:
          # Retry the task
          raise self.retry(countdown=60)
      except MaxRetriesExceededError:
          # Handle retry exhaustion (equivalent to sidekiq_retries_exhausted)
          logger.error(f"Task permanently failed after {self.max_retries} retries")
          # Perform cleanup or send alerts
          send_failure_alert(data, exc)
          raise
```

### Monitoring Setup (Replaces Sidekiq Web UI)

```python
# Install Flower for monitoring
# uv add flower
# Start Flower dashboard
# celery -A celery_app flower --port=5555
# Or use Celery's built-in monitoring
# celery -A celery_app events
# celery -A celery_app status
```

## 8. Deployment Configuration

### Docker Setup

```dockerfile title="Dockerfile"
FROM python:3.14-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.12 /uv /uvx /bin/
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project
ENV PATH="/app/.venv/bin:$PATH"
COPY . .
# Worker process (replaces sidekiq process)
CMD ["celery", "-A", "celery_app", "worker", "--loglevel=info"]
```

### Docker Compose (Replaces your current setup)

```yaml title="docker-compose.yml"
services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
  # Main application
  app:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379/0
  # Celery worker (replaces sidekiq)
  celery_worker:
    build: .
    command: celery -A celery_app worker --loglevel=info --concurrency=4
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379/0
  # Celery beat (replaces sidekiq-scheduler)
  celery_beat:
    build: .
    command: celery -A celery_app beat --loglevel=info
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379/0
  # Flower monitoring (replaces Sidekiq Web UI)
  flower:
    build: .
    command: celery -A celery_app flower --port=5555
    ports:
      - "5555:5555"
    depends_on:
      - redis
    environment:
      - REDIS_URL=redis://redis:6379/0
```

### Process Management (Replaces your current process setup)

```bash title="Start Celery worker (replaces bundle exec sidekiq)"
celery -A celery_app worker --loglevel=info --concurrency=4
# Start Celery beat scheduler (replaces sidekiq-scheduler)
celery -A celery_app beat --loglevel=info
# Start Flower monitoring (replaces Sidekiq Web UI)
celery -A celery_app flower --port=5555
# Production with supervisor/systemd
# Similar to how you might run Sidekiq in production
```

## 9. Testing Migration

### Testing Background Jobs

```python title="test_tasks.py"
import pytest
from unittest.mock import patch, MagicMock
from tasks.audio_tasks import process_audio_transcription
from services.audio.process_transcription_service import ProcessTranscriptionService


class TestAudioTasks:
  def test_process_audio_transcription_success(self):
      """Test successful audio transcription"""
      # Mock the service
      with patch.object(ProcessTranscriptionService, 'call') as mock_service:
          mock_service.return_value = {"status": "success", "result": "transcribed text"}
          # Run the task synchronously for testing
          result = process_audio_transcription.apply(
              args=["audio_data", "user_123", "wav", "mp3"]
          ).get()
          assert result["status"] == "success"
          mock_service.assert_called_once()

  def test_process_audio_transcription_failure(self):
      """Test audio transcription failure and retry"""
      with patch.object(ProcessTranscriptionService, 'call') as mock_service:
          mock_service.side_effect = Exception("Processing failed")
          # Test that it raises an exception (will trigger retry)
          with pytest.raises(Exception):
              process_audio_transcription.apply(
                  args=["bad_audio", "user_123", "wav", "mp3"]
              ).get()


# Integration test with actual Celery
@pytest.fixture
def celery_app():
  from celery_app import app
  app.conf.update(task_always_eager=True)  # Run tasks synchronously
  return app


def test_task_integration(celery_app):
  """Integration test with real Celery instance"""
  result = process_audio_transcription.delay("audio", "user", "wav", "mp3")
  assert result.successful()
```

## 10. Migration Checklist

### Pre-Migration

- [ ] Audit all current Sidekiq workers and their usage
- [ ] Document current queue configurations and priorities
- [ ] List all scheduled jobs and their timing
- [ ] Identify error handling patterns
- [ ] Plan service class reuse strategy

### Implementation

- [ ] Set up Celery configuration files
- [ ] Create base task classes
- [ ] Migrate worker classes to Celery tasks
- [ ] Set up scheduled tasks with Celery Beat
- [ ] Configure queues and routing
- [ ] Implement error handling and retries

### Testing

- [ ] Unit test individual tasks
- [ ] Integration test with message broker
- [ ] Load test queue processing
- [ ] Test scheduled job execution
- [ ] Verify error handling and retries

### Deployment

- [ ] Set up monitoring (Flower)
- [ ] Configure logging
- [ ] Set up process management
- [ ] Deploy worker processes
- [ ] Deploy beat scheduler
- [ ] Migrate existing job queue

### Post-Migration

- [ ] Monitor queue processing performance
- [ ] Verify scheduled jobs run correctly
- [ ] Check error rates and retry behavior
- [ ] Update documentation
- [ ] Train team on new patterns

## 11. Performance Considerations

### Queue Priority Handling

```python
# Your current setup has message_processing with priority 2
# In Celery, handle this with routing (in celeryconfig.py):
from kombu import Queue
task_routes = {
  'tasks.audio_tasks.*': {
      'queue': 'high_priority',
      'routing_key': 'high_priority',
  },
  'tasks.message_tasks.*': {
      'queue': 'medium_priority',
      'routing_key': 'medium_priority',
  },
}
# Declare the queues (a worker gives equal weight to every queue it consumes)
task_queues = (
  Queue('high_priority', routing_key='high_priority'),
  Queue('medium_priority', routing_key='medium_priority'),
  Queue('low_priority', routing_key='low_priority'),
)
# Start a dedicated worker per priority level:
# celery -A celery_app worker -Q high_priority
# celery -A celery_app worker -Q medium_priority,low_priority
```

### Memory and Performance Optimization

```python title="Equivalent to your concurrency: 4 setting"
app.conf.worker_concurrency = 4
app.conf.worker_prefetch_multiplier = 1  # Equivalent to fair dispatching
# For memory management (like your MemoryMonitoringMiddleware)
app.conf.worker_max_tasks_per_child = 1000  # Restart worker after N tasks
app.conf.worker_max_memory_per_child = 200000  # Restart if memory exceeds limit (KB)
```

This migration guide maintains your current architecture while moving from Sidekiq to Celery. The service-based approach you're using translates well to Python, and the queue/scheduling patterns map directly to Celery's features.
