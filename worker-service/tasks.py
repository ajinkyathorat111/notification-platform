from celery import Celery
from celery.signals import worker_process_init
from kombu import Exchange, Queue
import time
import asyncio


from utils.config import BROKER_URL
from utils.update_status import get_state_id_map, update_sent


STATE_ID_MAP = {}

app = Celery('tasks', broker=BROKER_URL, backend="rpc://")

@worker_process_init.connect
def configure_worker_startup(*args, **kwargs):
    print("Worker process starting: Fetching global values from DB...")
    global STATE_ID_MAP
    
    # Fetch and populate the global dictionary
    db_values = asyncio.run(get_state_id_map())
    STATE_ID_MAP.update(db_values)
    
    print("Global values loaded successfully.")

# 1. Define RabbitMQ Exchanges
default_exchange = Exchange('default', type='direct')
media_exchange = Exchange('media', type='direct')

# 2. Declare custom queues and bind them to exchanges with routing keys
app.conf.task_queues = (
    Queue('default', default_exchange, routing_key='default'),
    Queue('email_queue', default_exchange, routing_key='email'),
    Queue('video_queue', media_exchange, routing_key='media.video'),
)

app.conf.task_default_queue = 'default'
app.conf.task_default_exchange = 'default'
app.conf.task_default_routing_key = 'default'

# 3. Route specific tasks to specific queues automatically
app.conf.task_routes = {
    'tasks.send_welcome_email': {'queue': 'email_queue', 'routing_key': 'email'},
    'tasks.encode_video': {'queue': 'video_queue', 'routing_key': 'media.video'},
    # All other unrecognized tasks will fall back to 'default'
}

app.conf.update(

    worker_prefetch_multiplier=1,
    
    task_acks_late=True,
    
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
)

@app.task
def add(x, y):
    print(f"Processing task: Adding {x} + {y}")
    return x + y

@app.task(bind=True, max_retries=3, default_retry_delay=5)
def send_welcome_email(self, request_id, user_id: str = ""):
    time.sleep(5)
    asyncio.run(update_sent(request_id=request_id, state_id_map=STATE_ID_MAP))
    return f"Email sent to {user_id} for {request_id}"

@app.task
def encode_video(file_path):
    return f"Encoded {file_path}"

