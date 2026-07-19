import time
from tasks import add

print("🚀 Dispatching task to RabbitMQ...")
# .delay() pushes the message to the queue instantly
result = add.delay(10, 20)

print(f"🆔 Task ID generated: {result.id}")
print("⏳ Waiting for the worker to return the result...")

# Fetch the calculated response via the RPC backend
output = result.get(timeout=10)
print(f"🎉 Task Complete! Calculated Result: {output}")
