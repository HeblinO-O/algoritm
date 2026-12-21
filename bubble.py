import random

random.seed(42)                      # фиксированный seed — данные одинаковые у всех
BASE = [random.randint(0, 9999) for _ in range(5000)]

DATA = {
   "A_random":       BASE,                                   # случайные
   "B_sorted":       sorted(BASE),                           # отсортированы по возрастанию
   "C_reverse":      sorted(BASE, reverse=True),             # отсортированы по убыванию
   "D_nearly":       None,                                   # почти отсортированные (см. ниже)
   "E_dups":         [random.randint(0, 49) for _ in range(5000)],  # всего 50 уникальных значений
}

# Набор D: отсортированный массив + 50 случайных перестановок соседних пар
D = sorted(BASE)
for _ in range(50):
   i = random.randint(0, len(D) - 2)
   D[i], D[i+1] = D[i+1], D[i]
DATA["D_nearly"] = D


def bubble_sorted(a):
    a = a.copy()
    count_swap = 0
    count_cmp = 0
    for k in range(len(a) - 1):
        for i in range(len(a) - 1 - k):
            count_cmp += 1
            if a[i] > a[i + 1]:
                f = a[i]
                a[i] = a[i + 1]
                a[i + 1] = f
                count_swap += 1
    return a, count_cmp, count_swap

#сортировка по границе послденего обмена
def bubble_sort_last_swap(a):
    a = a.copy()
    cmp_count = 0
    swap_count = 0
    end = len(a) - 1
    while end > 0:
        last_swap = 0
        for i in range(end):
            cmp_count += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swap_count += 1
                last_swap = i + 1
        if last_swap == 0:
            break
        end = last_swap
    return a, cmp_count, swap_count

def bubble_sort_early(a):
    a = a.copy()
    count_swap = 0
    count_cmp = 0

    for k in range(len(a) - 1):
        swap = False
        for i in range(len(a) - 1 - k):
            count_cmp += 1

            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                count_swap += 1
                swap = True

        if not swap:
            break

    return a, count_cmp, count_swap

for name, array in DATA.items():
    print("\nНабор:", name)

    # Базовая сортировка
    result1, cmp1, swap1 = bubble_sorted(array)

    # Модификация 1 — ранний выход
    result2, cmp2, swap2 = bubble_sort_early(array)

    # Модификация 2 — граница последнего обмена
    result3, cmp3, swap3 = bubble_sort_last_swap(array)

    print("Базовая:", result1 == sorted(array),
          "Сравнения:", cmp1, "Обмены:", swap1)

    print("Ранний выход:", result2 == sorted(array),
          "Сравнения:", cmp2, "Обмены:", swap2)

    print("Последний обмен:", result3 == sorted(array),
          "Сравнения:", cmp3, "Обмены:", swap3)