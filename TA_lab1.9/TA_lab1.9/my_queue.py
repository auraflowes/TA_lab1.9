queue = []

def enqueue(queue_data, value):
    queue_data.append(value)

def dequeue(queue_data):
    if len(queue_data) == 0:
        return "Черга порожня"
    return queue_data.pop(0)

enqueue(queue, "First")
enqueue(queue, "Second")
enqueue(queue, "Third")

print(f"Черга після додавання: {queue}")

removed = dequeue(queue)
print(f"Вилучено з черги: {removed}")
print(f"Черга після вилучення: {queue}")
