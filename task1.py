# Завдання 1. Пошук максимального та мінімального елементів

def find_min_max(arr):
    """
    Знаходить мінімальний та максимальний елементи в масиві,
    використовуючи метод «розділяй і володарюй».
    """
    if len(arr) == 1:
        return arr[0], arr[0]

    # Розділяємо масив на дві частини
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Рекурсивно знаходимо мінімум і максимум у лівій половині
    min1, max1 = find_min_max(left_half)
    
    # Рекурсивно знаходимо мінімум і максимум у правій половині
    min2, max2 = find_min_max(right_half)

    # Визначаємо загальний мінімум і максимум
    final_min = min(min1, min2)
    final_max = max(max1, max2)

    return final_min, final_max


print(find_min_max([0]))
print(find_min_max([0, 2, 4, 5]))
print(find_min_max([-1, 2, 1000 , -5, 100, 13]))
