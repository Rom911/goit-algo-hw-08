from heapq import heapify, heappop, heappush
from typing import Iterable, List, Tuple

def min_connect_cost(lengths: Iterable[int]) -> int:
    """
    Обчислює мінімально можливу суму витрат на з'єднання кабелів.
    Uses a min-heap (Huffman-like merging). Time: O(n log n), Space: O(n).
    Rules:
      - На кожному кроці беремо два найкоротші кабелі a, b;
      - Вартість кроку = a + b, додаємо до загальних витрат;
      - Новий кабель довжини (a+b) повертаємо в купу.
    Повертає: мінімальну суму загальних витрат.
    """
    # Перетворюємо у список, щоб мати можливість повторно використовувати ітератор
    h = list(lengths)
    if not h:
        return 0  # немає кабелів => немає витрат
    if len(h) == 1:
        return 0  # один кабель не треба з'єднувати

    heapify(h)
    total = 0
    while len(h) > 1:
        a = heappop(h)
        b = heappop(h)
        cost = a + b
        total += cost
        heappush(h, cost)
    return total

def min_connect_cost_with_order(lengths: Iterable[int]) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Варіант з поверненням порядку з'єднань.
    Повертає кортеж (мінімальна вартість, список кроків),
    де кожен крок: (a, b, a_plus_b).
    """
    h = list(lengths)
    if not h:
        return 0, []
    if len(h) == 1:
        return 0, []

    heapify(h)
    total = 0
    steps: List[Tuple[int, int, int]] = []
    while len(h) > 1:
        a = heappop(h)
        b = heappop(h)
        cost = a + b
        total += cost
        steps.append((a, b, cost))
        heappush(h, cost)
    return total, steps

if __name__ == "__main__":
    # Demo / приклад
    cases = [
        [8, 4, 6, 12],   # очікуємо 58
        [1, 2, 3, 4, 5], # очікуємо 33
        [5],             # 0
        [],              # 0
    ]
    for arr in cases:
        total, steps = min_connect_cost_with_order(arr)
        print(f"Вхід: {arr} -> Мін. витрати: {total}; Кроки: {steps}")
