
import time

DEPTH = 5
WIDTH = 2

LEAVES = [
    3, 5, 6, 9, 1, 2, 0, -1,
    7, 4, 8, 2, 5, 3, 6, 1,
    9, 8, 2, 4, -3, 7, 5, 6,
    1, 0, 4, 2, 8, 3, 7, 5
]

# Построение игрового дерева
def build_tree(depth, values):
    if depth == 0:
        return next(values)

    return [
        build_tree(depth - 1, values)
        for _ in range(WIDTH)
    ]


# Обычный алгоритм мини-макс
def minimax(node, maximizing, stats):
    stats["nodes"] += 1

    if isinstance(node, int):
        return node

    if maximizing:
        return max(
            minimax(child, False, stats)
            for child in node
        )

    return min(
        minimax(child, True, stats)
        for child in node
    )


# Мини-макс с альфа-бета отсечением
def alpha_beta(node, alpha, beta, maximizing, stats):
    stats["nodes"] += 1

    if isinstance(node, int):
        return node

    if maximizing:
        value = float("-inf")

        for i, child in enumerate(node):
            value = max(
                value,
                alpha_beta(child, alpha, beta, False, stats)
            )

            alpha = max(alpha, value)

            if alpha >= beta:
                stats["pruned"] += len(node) - i - 1
                break

        return value

    else:
        value = float("inf")

        for i, child in enumerate(node):
            value = min(
                value,
                alpha_beta(child, alpha, beta, True, stats)
            )

            beta = min(beta, value)

            if alpha >= beta:
                stats["pruned"] += len(node) - i - 1
                break

        return value


tree = build_tree(DEPTH, iter(LEAVES))

stats_minimax = {"nodes": 0}
stats_alpha = {"nodes": 0, "pruned": 0}

# Измерение времени обычного мини-макса
start = time.perf_counter()
result_minimax = minimax(tree, True, stats_minimax)
time_minimax = time.perf_counter() - start

# Измерение времени альфа-бета алгоритма
start = time.perf_counter()

result_alpha = alpha_beta(
    tree,
    float("-inf"),
    float("inf"),
    True,
    stats_alpha
)

time_alpha = time.perf_counter() - start

saved = stats_minimax["nodes"] - stats_alpha["nodes"]
efficiency = saved / stats_minimax["nodes"] * 100

print("Лабораторная работа №2")
print("Вариант №1")
print("Мини-макс с альфа-бета отсечением")
print(f"Глубина дерева: {DEPTH}")
print(f"Ширина дерева: {WIDTH}")
print(f"Количество листьев: {len(LEAVES)}")
print(f"Листовые значения: {LEAVES}")

print("\n--- Обычный мини-макс ---")
print(f"Результат: {result_minimax}")
print(f"Посещено узлов: {stats_minimax['nodes']}")
print(f"Время: {time_minimax:.9f} сек.")

print("\n--- Альфа-бета отсечение ---")
print(f"Результат: {result_alpha}")
print(f"Посещено узлов: {stats_alpha['nodes']}")
print(f"Отсечено ветвей: {stats_alpha['pruned']}")
print(f"Время: {time_alpha:.9f} сек.")

print("\n--- Сравнение алгоритмов ---")
print(f"Пропущено узлов: {saved}")
print(f"Сокращение числа узлов: {efficiency:.2f}%")
print(
    "Результаты совпадают:",
    result_minimax == result_alpha
)
