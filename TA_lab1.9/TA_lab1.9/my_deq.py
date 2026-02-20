deque = []

#Включення елемента праворуч
def push_right(data, value):
    data.append(value)

#Включення елемента зліва
def push_left(data, value):
    data.insert(0, value)

#Виключення елемента праворуч
def pop_right(data):
    if len(data) == 0:
        return "Дек порожній"
    return data.pop()

#Виключення елемента зліва
def pop_left(data):
    if len(data) == 0:
        return "Дек порожній"
    return data.pop(0)

# Визначення розміру структури
def get_size(data):
    return len(data)

# Очищення структури
def clear_deque(data):
    data.clear()
    print("Дек повністю очищено.")

# Неруйнівне читання (Peek)
def peek_right(data):
    if len(data) == 0:
        return "Дек порожній"
    return data[-1] 

def peek_left(data):
    if len(data) == 0:
        return "Дек порожній"
    return data[0]  

push_right(deque, 10)
push_right(deque, 20)
push_left(deque, 5)

print(f"Поточний дек: {deque}")

print(f"Розмір дека: {get_size(deque)}")
print(f"Читання справа: {peek_right(deque)}")
print(f"Читання зліва: {peek_left(deque)}")

val_r = pop_right(deque)
print(f"Вилучено праворуч: {val_r}")
print(f"Дек після pop_right: {deque}")

clear_deque(deque)
