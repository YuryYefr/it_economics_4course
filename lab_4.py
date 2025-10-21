import networkx as nx

# Клас PERT-аналізу
class PERT:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_activity(self, start, end, to, tm, tp):
        # Розрахунок очікуваної тривалості (TE) та дисперсії (VAR)
        te = (to + 4*tm + tp) / 6
        var = ((tp - to) / 6) ** 2
        self.graph.add_edge(start, end, duration=te, variance=var)

    def critical_path(self):
        # Обчислюємо критичний шлях та загальний час
        path_length = nx.dag_longest_path_length(self.graph, weight='duration')
        path_nodes = nx.dag_longest_path(self.graph, weight='duration')
        return path_nodes, path_length

    def total_variance(self, path_nodes):
        # Дисперсія критичного шляху
        var_total = 0
        for i in range(len(path_nodes)-1):
            edge_data = self.graph.get_edge_data(path_nodes[i], path_nodes[i+1])
            var_total += edge_data['variance']
        return var_total

# Приклад використання
pert = PERT()

# Додаємо діяльності (start, end, to, tm, tp)
# Приклад проекту розробки ПЗ
pert.add_activity('A', 'B', to=2, tm=4, tp=6)  # Аналіз вимог
pert.add_activity('B', 'C', to=3, tm=5, tp=9)  # Дизайн
pert.add_activity('C', 'D', to=4, tm=6, tp=8)  # Розробка
pert.add_activity('B', 'E', to=1, tm=2, tp=3)  # Налаштування середовища
pert.add_activity('D', 'F', to=2, tm=3, tp=4)  # Тестування
pert.add_activity('E', 'F', to=1, tm=2, tp=3)  # Інтеграція

# Критичний шлях
cp_nodes, cp_length = pert.critical_path()
cp_variance = pert.total_variance(cp_nodes)

print(f"Критичний шлях: {cp_nodes}")
print(f"Очікувана тривалість проекту (TE): {cp_length:.2f}")
print(f"Дисперсія критичного шляху: {cp_variance:.2f}")
