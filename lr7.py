class AdjacencyListTree:
    """Дерево на основе списка смежности."""

    def __init__(self):
        # nodes: {node_id: {'parent': ..., 'name': ..., 'children': [...]}}
        self.nodes = {}
        self.root_id = None

    def add_node(self, node_id, name, parent_id=None):
        """Добавляет узел в дерево."""
        if node_id in self.nodes:
            raise ValueError(f"Узел с ID {node_id} уже существует")

        self.nodes[node_id] = {
            'name': name,
            'parent': parent_id,
            'children': []
        }

        if parent_id is None:
            self.root_id = node_id
        else:
            if parent_id not in self.nodes:
                raise ValueError(f"Родительский узел {parent_id} не найден")
            self.nodes[parent_id]['children'].append(node_id)

    def get_children(self, node_id):
        """Возвращает непосредственных потомков узла."""
        return self.nodes.get(node_id, {}).get('children', [])

    def get_parent(self, node_id):
        """Возвращает родителя узла."""
        return self.nodes.get(node_id, {}).get('parent')

    def get_subtree(self, node_id):
        """Рекурсивно получает всех потомков узла (включая сам узел)."""
        result = [node_id]
        for child_id in self.get_children(node_id):
            result.extend(self.get_subtree(child_id))
        return result

    def display(self, node_id=None, level=0):
        """Рекурсивный вывод дерева в консоль."""
        if node_id is None:
            if self.root_id is None:
                print("Дерево пустое")
                return
            node_id = self.root_id

        node = self.nodes[node_id]
        print("  " * level + f"├─ {node['name']} (id: {node_id})")
        for child_id in node['children']:
            self.display(child_id, level + 1)
2. Класс для работы с Nested Set
Эта структура хранит узлы в списке с вычисленными границами lft и rgt.

class NestedSetTree:
    """Дерево на основе вложенных множеств."""

    def __init__(self):
        # nodes: список словарей в порядке обхода
        self.nodes = []

    def add_node(self, node_id, name, parent_info=None):
        """
        Добавляет узел.
        parent_info: (parent_lft, parent_rgt, parent_level) для вставки
        """
        new_node = {
            'id': node_id,
            'name': name,
            'lft': 0,
            'rgt': 0,
            'level': 0
        }

        if not self.nodes:
            # Первый элемент (корень)
            new_node['lft'] = 1
            new_node['rgt'] = 2
            self.nodes.append(new_node)
        else:
            if parent_info is None:
                raise ValueError("Для не-корневого узла нужен parent_info")
            parent_lft, parent_rgt, parent_level = parent_info
            # Смещаем ключи существующих узлов
            for node in self.nodes:
                if node['lft'] > parent_lft:
                    node['lft'] += 2
                if node['rgt'] >= parent_rgt:
                    node['rgt'] += 2
            # Вставляем новый узел
            new_node['lft'] = parent_lft + 1
            new_node['rgt'] = parent_lft + 2
            new_node['level'] = parent_level + 1
            # Находим правильную позицию для вставки
            insert_pos = next(
                (i for i, n in enumerate(self.nodes) if n['lft'] > new_node['lft']),
                len(self.nodes)
            )
            self.nodes.insert(insert_pos, new_node)

    def get_descendants(self, node_id):
        """Возвращает всех потомков узла (без рекурсии)."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['lft'] > node['lft'] and n['rgt'] < node['rgt']]

    def get_children(self, node_id):
        """Возвращает непосредственных детей узла."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['level'] == node['level'] + 1 
                and n['lft'] > node['lft'] 
                and n['rgt'] < node['rgt']]

    def display(self):
        """Вывод дерева в консоль."""
        for node in self.nodes:
            indent = "  " * node['level']
            print(f"{indent}├─ {node['name']} (id: {node['id']}, "
                  f"lft: {node['lft']}, rgt: {node['rgt']}, level: {node['level']})")
class NestedSetTree:
    """Дерево на основе вложенных множеств."""

    def __init__(self):
        # nodes: список словарей в порядке обхода
        self.nodes = []

    def add_node(self, node_id, name, parent_info=None):
        """
        Добавляет узел.
        parent_info: (parent_lft, parent_rgt, parent_level) для вставки
        """
        new_node = {
            'id': node_id,
            'name': name,
            'lft': 0,
            'rgt': 0,
            'level': 0
        }

        if not self.nodes:
            # Первый элемент (корень)
            new_node['lft'] = 1
            new_node['rgt'] = 2
            self.nodes.append(new_node)
        else:
            if parent_info is None:
                raise ValueError("Для не-корневого узла нужен parent_info")
            parent_lft, parent_rgt, parent_level = parent_info
            # Смещаем ключи существующих узлов
            for node in self.nodes:
                if node['lft'] > parent_lft:
                    node['lft'] += 2
                if node['rgt'] >= parent_rgt:
                    node['rgt'] += 2
            # Вставляем новый узел
            new_node['lft'] = parent_lft + 1
            new_node['rgt'] = parent_lft + 2
            new_node['level'] = parent_level + 1
            # Находим правильную позицию для вставки
            insert_pos = next(
                (i for i, n in enumerate(self.nodes) if n['lft'] > new_node['lft']),
                len(self.nodes)
            )
            self.nodes.insert(insert_pos, new_node)

    def get_descendants(self, node_id):
        """Возвращает всех потомков узла (без рекурсии)."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['lft'] > node['lft'] and n['rgt'] < node['rgt']]

    def get_children(self, node_id):
        """Возвращает непосредственных детей узла."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['level'] == node['level'] + 1 
                and n['lft'] > node['lft'] 
                and n['rgt'] < node['rgt']]

    def display(self):
        """Вывод дерева в консоль."""
        for node in self.nodes:
            indent = "  " * node['level']
            print(f"{indent}├─ {node['name']} (id: {node['id']}, "
                  f"lft: {node['lft']}, rgt: {node['rgt']}, level: {node['level']})")
class NestedSetTree:
    """Дерево на основе вложенных множеств."""

    def __init__(self):
        # nodes: список словарей в порядке обхода
        self.nodes = []

    def add_node(self, node_id, name, parent_info=None):
        """
        Добавляет узел.
        parent_info: (parent_lft, parent_rgt, parent_level) для вставки
        """
        new_node = {
            'id': node_id,
            'name': name,
            'lft': 0,
            'rgt': 0,
            'level': 0
        }

        if not self.nodes:
            # Первый элемент (корень)
            new_node['lft'] = 1
            new_node['rgt'] = 2
            self.nodes.append(new_node)
        else:
            if parent_info is None:
                raise ValueError("Для не-корневого узла нужен parent_info")
            parent_lft, parent_rgt, parent_level = parent_info
            # Смещаем ключи существующих узлов
            for node in self.nodes:
                if node['lft'] > parent_lft:
                    node['lft'] += 2
                if node['rgt'] >= parent_rgt:
                    node['rgt'] += 2
            # Вставляем новый узел
            new_node['lft'] = parent_lft + 1
            new_node['rgt'] = parent_lft + 2
            new_node['level'] = parent_level + 1
            # Находим правильную позицию для вставки
            insert_pos = next(
                (i for i, n in enumerate(self.nodes) if n['lft'] > new_node['lft']),
                len(self.nodes)
            )
            self.nodes.insert(insert_pos, new_node)

    def get_descendants(self, node_id):
        """Возвращает всех потомков узла (без рекурсии)."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['lft'] > node['lft'] and n['rgt'] < node['rgt']]

    def get_children(self, node_id):
        """Возвращает непосредственных детей узла."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['level'] == node['level'] + 1 
                and n['lft'] > node['lft'] 
                and n['rgt'] < node['rgt']]

    def display(self):
        """Вывод дерева в консоль."""
        for node in self.nodes:
            indent = "  " * node['level']
            print(f"{indent}├─ {node['name']} (id: {node['id']}, "
                  f"lft: {node['lft']}, rgt: {node['rgt']}, level: {node['level']})")
class NestedSetTree:
    """Дерево на основе вложенных множеств."""

    def __init__(self):
        # nodes: список словарей в порядке обхода
        self.nodes = []

    def add_node(self, node_id, name, parent_info=None):
        """
        Добавляет узел.
        parent_info: (parent_lft, parent_rgt, parent_level) для вставки
        """
        new_node = {
            'id': node_id,
            'name': name,
            'lft': 0,
            'rgt': 0,
            'level': 0
        }

        if not self.nodes:
            # Первый элемент (корень)
            new_node['lft'] = 1
            new_node['rgt'] = 2
            self.nodes.append(new_node)
        else:
            if parent_info is None:
                raise ValueError("Для не-корневого узла нужен parent_info")
            parent_lft, parent_rgt, parent_level = parent_info
            # Смещаем ключи существующих узлов
            for node in self.nodes:
                if node['lft'] > parent_lft:
                    node['lft'] += 2
                if node['rgt'] >= parent_rgt:
                    node['rgt'] += 2
            # Вставляем новый узел
            new_node['lft'] = parent_lft + 1
            new_node['rgt'] = parent_lft + 2
            new_node['level'] = parent_level + 1
            # Находим правильную позицию для вставки
            insert_pos = next(
                (i for i, n in enumerate(self.nodes) if n['lft'] > new_node['lft']),
                len(self.nodes)
            )
            self.nodes.insert(insert_pos, new_node)

    def get_descendants(self, node_id):
        """Возвращает всех потомков узла (без рекурсии)."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['lft'] > node['lft'] and n['rgt'] < node['rgt']]

    def get_children(self, node_id):
        """Возвращает непосредственных детей узла."""
        node = next((n for n in self.nodes if n['id'] == node_id), None)
        if node is None:
            return []
        return [n for n in self.nodes 
                if n['level'] == node['level'] + 1 
                and n['lft'] > node['lft'] 
                and n['rgt'] < node['rgt']]

    def display(self):
        """Вывод дерева в консоль."""
        for node in self.nodes:
            indent = "  " * node['level']
            print(f"{indent}├─ {node['name']} (id: {node['id']}, "
                  f"lft: {node['lft']}, rgt: {node['rgt']}, level: {node['level']})")
🔄 Механизмы конвертации
3. Конвертация из Adjacency List в Nested Set
Использует рекурсивный обход дерева для вычисления границ.
def adjacency_to_nested(adj_tree):
    """Конвертирует Adjacency List в Nested Set."""
    if adj_tree.root_id is None:
        return NestedSetTree()

    nested_tree = NestedSetTree()
    counter = [1]  # Используем список для mutable counter в замыкании

    def _dfs(node_id, level):
        lft = counter[0]
        counter[0] += 1
        
        # Обрабатываем всех детей
        for child_id in adj_tree.get_children(node_id):
            _dfs(child_id, level + 1)
        
        rgt = counter[0]
        counter[0] += 1
        
        # Добавляем узел в nested tree
        node_data = adj_tree.nodes[node_id]
        nested_tree.nodes.append({
            'id': node_id,
            'name': node_data['name'],
            'lft': lft,
            'rgt': rgt,
            'level': level
        })

    # Запускаем обход с корня
    _dfs(adj_tree.root_id, 0)
    
    # Сортируем узлы по lft для корректного отображения
    nested_tree.nodes.sort(key=lambda x: x['lft'])
    return nested_tree
4. Конвертация из Nested Set в Adjacency List
Восстанавливает отношения родитель-потомок на основе интервалов.

def nested_to_adjacency(nested_tree):
    """Конвертирует Nested Set в Adjacency List."""
    if not nested_tree.nodes:
        return AdjacencyListTree()

    adj_tree = AdjacencyListTree()
    nodes_sorted = sorted(nested_tree.nodes, key=lambda x: x['lft'])
    
    # Стек для отслеживания текущей цепочки родителей
    stack = []
    
    for node in nodes_sorted:
        # Убираем из стека узлы, чей интервал уже закончился
        while stack and stack[-1]['rgt'] < node['lft']:
            stack.pop()
        
        # Родитель - последний узел в стеке (если есть)
        parent_id = stack[-1]['id'] if stack else None
        
        # Добавляем узел в adjacency tree
        adj_tree.add_node(node['id'], node['name'], parent_id)
        
        # Добавляем текущий узел в стек
        stack.append(node)
    
    return adj_tree

🧪 Демонстрация работы
def demonstrate_conversion():
    """Демонстрация работы конвертации."""
    print("=" * 50)
    print("СОЗДАЕМ ДЕРЕВО В ФОРМАТЕ ADJACENCY LIST")
    print("=" * 50)
    
    # 1. Создаем дерево в формате Adjacency List
    adj_tree = AdjacencyListTree()
    adj_tree.add_node(1, "FOOD")
    adj_tree.add_node(2, "VEGETABLE", 1)
    adj_tree.add_node(3, "POTATO", 2)
    adj_tree.add_node(4, "TOMATO", 2)
    adj_tree.add_node(5, "FRUIT", 1)
    adj_tree.add_node(6, "APPLE", 5)
    adj_tree.add_node(7, "BANANA", 5)
    
    print("Исходное дерево (Adjacency List):")
    adj_tree.display()
    print("\nВсе потомки узла 'FOOD' (id: 1):")
    print(adj_tree.get_subtree(1))
    
    # 2. Конвертируем в Nested Set
    print("\n" + "=" * 50)
    print("КОНВЕРТИРУЕМ В NESTED SET")
    print("=" * 50)
    
    nested_tree = adjacency_to_nested(adj_tree)
    print("Дерево в формате Nested Set:")
    nested_tree.display()
    
    print("\nПроверка - потомки 'FOOD' через Nested Set:")
    descendants = nested_tree.get_descendants(1)
    for node in descendants:
        print(f"  - {node['name']} (lft:{node['lft']}, rgt:{node['rgt']})")
    
    # 3. Конвертируем обратно в Adjacency List
    print("\n" + "=" * 50)
    print("КОНВЕРТИРУЕМ ОБРАТНО В ADJACENCY LIST")
    print("=" * 50)
    
    adj_tree_restored = nested_to_adjacency(nested_tree)
    print("Восстановленное дерево (Adjacency List):")
    adj_tree_restored.display()
    
    # 4. Проверка корректности конвертации
    print("\n" + "=" * 50)
    print("ПРОВЕРКА КОРРЕКТНОСТИ")
    print("=" * 50)
    
    original_structure = []
    restored_structure = []
    
    def collect_structure(tree, node_id, result):
        node = tree.nodes[node_id]
        result.append((node_id, node['name'], node['parent']))
        for child_id in node['children']:
            collect_structure(tree, child_id, result)
    
    collect_structure(adj_tree, 1, original_structure)
    collect_structure(adj_tree_restored, 1, restored_structure)
    
    if original_structure == restored_structure:
        print("✓ Конвертация выполнена корректно!")
        print("Структуры идентичны.")
    else:
        print("✗ Ошибка при конвертации!")
        print("Оригинал:", original_structure)
        print("Результат:", restored_structure)

if __name__ == "__main__":
    demonstrate_conversion()