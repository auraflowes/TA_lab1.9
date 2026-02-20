stack = []

def push(stack_data, value):
    stack_data.append(value)

def pop(stack_data):
    if len(stack_data) == 0:
        return "Стек порожній"
    return stack_data.pop()

push(stack, 10)
push(stack, 20)
push(stack, 30)

print(f"Стек після додавання: {stack}")

removed = pop(stack)
print(f"Вилучено елемент: {removed}")
print(f"Стек після видалення: {stack}")
