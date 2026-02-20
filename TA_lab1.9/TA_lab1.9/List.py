head = None

def add_day(current_head, day_number):
    new_node = [None, day_number, None]
  
    if current_head is None:
        return new_node
   
    temp = current_head
    while temp[2] is not None:
        temp = temp[2]

    temp[2] = new_node
    new_node[0] = temp 
    
    return current_head

#Додавання перед середнім
def add_bef_mid(current_head, day_number):
    new_node = [None, day_number, None]
    
    if current_head is None:
        return new_node

    count = 0
    temp = current_head
    while temp is not None:
        count += 1
        temp = temp[2] 

    mid = count // 2

    item = current_head
    for i in range(mid):
        item = item[2] 

    prev_node = item[0]
    
    new_node[2] = item    
    new_node[0] = prev_node 
    
    item[0] = new_node 
    
    if prev_node is not None:
        prev_node[2] = new_node 
    else:
        current_head = new_node 

    return current_head

# Видалення певного дня за номером
def delete_day(current_head, day_number):
    if current_head is None:
        print("Список порожній, нічого видаляти.")
        return None

    temp = current_head
    while temp is not None and temp[1] != day_number:
        temp = temp[2]

    if temp is None:
        print(f"День {day_number} не знайдено у списку.")
        return current_head

    prev_node = temp[0] 
    next_node = temp[2]

    if prev_node is not None:
        prev_node[2] = next_node
    else:
        current_head = next_node

    if next_node is not None:
        next_node[0] = prev_node

    print(f"День {day_number} видалено.")
    return current_head

# Визначення останнього елемента списку
def find_last_element(current_head):
    if current_head is None:
        print("Список порожній.")
        return None

    temp = current_head
    while temp[2] is not None: 
        temp = temp[2]

    print(f"Останній елемент у списку: [Day {temp[1]}]")
    return temp

def show_list(current_head):
    if current_head is None:
        print("Список пустий")
        return
    
    print("\nСписок:")
    temp = current_head
    while temp is not None:
        print(f"[Day {temp[1]}]", end=" <-> ")
        temp = temp[2]
    print("None")

head = None

#Головне меню
while True:
    print("\n1 Додати день в кінець")
    print("2 Додати перед середнім")
    print("3 Видалити певний день")
    print("4 Визначити останній елемент")
    print("5 Показати список")
    print("0 Вихід")
    
    choice = input("Вибір: ")
    
    if choice == "1":
        d = int(input("Введіть номер дня (1-31): "))
        if 1 <= d <= 31:
            head = add_day(head, d)
        else:
            print("Номер дня має бути від 1 до 31")
            
    elif choice == "2":
        d = int(input("Введіть номер дня для середини (1-31): "))
        if 1 <= d <= 31:
            head = add_bef_mid(head, d)
        else:
            print("Номер дня має бути від 1 до 31")
            
    elif choice == "3":
        d = int(input("Який день видалити (1-31)? "))
        if 1 <= d <= 31:
            head = delete_day(head, d)
        else:
            print("Номер дня має бути від 1 до 31")
            
    elif choice == "4":
        find_last_element(head)
        
    elif choice == "5":
        show_list(head)
        
    elif choice == "0":
        break