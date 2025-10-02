class Node:
    """Узел связного списка"""
    def __init__(self, data, priority=None):
        self.data = data
        self.priority = priority  # Для приоритетной очереди
        self.next = None

class PriorityQueue:
    """Приоритетная очередь (больший приоритет = ближе к началу)"""
    def __init__(self):
        self.head = None
    
    def is_empty(self):
        """Проверка на пустоту"""
        return self.head is None
    
    def push(self, data, priority):
        """Добавление элемента с приоритетом"""
        new_node = Node(data, priority)
        
        # Если очередь пуста или новый элемент имеет высший приоритет чем голова
        if self.is_empty() or priority > self.head.priority:
            new_node.next = self.head
            self.head = new_node
        else:
            # Ищем место для вставки
            current = self.head
            while (current.next is not None and 
                   current.next.priority >= priority):
                current = current.next
            
            new_node.next = current.next
            current.next = new_node
    
    def pop(self):
        """Извлечение элемента с наивысшим приоритетом"""
        if self.is_empty():
            raise IndexError("Приоритетная очередь пуста")
        
        data = self.head.data
        self.head = self.head.next
        return data
    
    def peek(self):
        """Просмотр элемента с наивысшим приоритетом без извлечения"""
        if self.is_empty():
            raise IndexError("Приоритетная очередь пуста")
        return self.head.data
    
    def display(self):
        """Вывод содержимого очереди"""
        if self.is_empty():
            print("Приоритетная очередь пуста")
            return
        
        current = self.head
        elements = []
        while current:
            elements.append(f"({current.data}, приоритет: {current.priority})")
            current = current.next
        print(" -> ".join(elements))

class Queue:
    """Очередь (FIFO - First In First Out)"""
    def __init__(self):
        self.head = None
        self.tail = None
    
    def is_empty(self):
        """Проверка на пустоту"""
        return self.head is None
    
    def enqueue(self, data):
        """Добавление элемента в конец очереди"""
        new_node = Node(data)
        
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
    
    def dequeue(self):
        """Извлечение элемента из начала очереди"""
        if self.is_empty():
            raise IndexError("Очередь пуста")
        
        data = self.head.data
        self.head = self.head.next
        
        # Если после извлечения очередь стала пустой
        if self.head is None:
            self.tail = None
            
        return data
    
    def peek(self):
        """Просмотр первого элемента без извлечения"""
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self.head.data
    
    def display(self):
        """Вывод содержимого очереди"""
        if self.is_empty():
            print("Очередь пуста")
            return
        
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

class Stack:
    """Стек (LIFO - Last In First Out)"""
    def __init__(self):
        self.top = None
    
    def is_empty(self):
        """Проверка на пустоту"""
        return self.top is None
    
    def push(self, data):
        """Добавление элемента на вершину стека"""
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
    
    def pop(self):
        """Извлечение элемента с вершины стека"""
        if self.is_empty():
            raise IndexError("Стек пуст")
        
        data = self.top.data
        self.top = self.top.next
        return data
    
    def peek(self):
        """Просмотр вершины стека без извлечения"""
        if self.is_empty():
            raise IndexError("Стек пуст")
        return self.top.data
    
    def display(self):
        """Вывод содержимого стека"""
        if self.is_empty():
            print("Стек пуст")
            return
        
        current = self.top
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

# Демонстрация работы всех структур
if __name__ == "__main__":
    print("=== ДЕМОНСТРАЦИЯ РАБОТЫ СТРУКТУР ДАННЫХ ===\n")
    
    # Приоритетная очередь
    print("1. ПРИОРИТЕТНАЯ ОЧЕРЕДЬ:")
    pq = PriorityQueue()
    
    # Добавляем элементы с разными приоритетами
    pq.push("Задача 1", 1)
    pq.push("Срочная задача", 10)
    pq.push("Задача 2", 2)
    pq.push("Очень срочно", 15)
    
    print("Содержимое после добавления:")
    pq.display()
    
    print(f"Следующий элемент: {pq.peek()}")
    print(f"Извлекаем: {pq.pop()}")
    print("Содержимое после извлечения:")
    pq.display()
    
    print("\n" + "="*50 + "\n")
    
    # Очередь
    print("2. ОЧЕРЕДЬ (FIFO):")
    queue = Queue()
    
    # Добавляем элементы
    queue.enqueue("Первый")
    queue.enqueue("Второй")
    queue.enqueue("Третий")
    
    print("Содержимое после добавления:")
    queue.display()
    
    print(f"Первый в очереди: {queue.peek()}")
    print(f"Извлекаем: {queue.dequeue()}")
    print("Содержимое после извлечения:")
    queue.display()
    
    print("\n" + "="*50 + "\n")
    
    # Стек
    print("3. СТЕК (LIFO):")
    stack = Stack()
    
    # Добавляем элементы
    stack.push("Первый")
    stack.push("Второй")
    stack.push("Третий")
    
    print("Содержимое после добавления:")
    stack.display()
    
    print(f"Верхний элемент: {stack.peek()}")
    print(f"Извлекаем: {stack.pop()}")
    print("Содержимое после извлечения:")
    stack.display()