def linear_search(prices, target):
    i = 0
    while i < len(prices):
        if prices[i] == target:
            return i
        i += 1
    return -1

def binary_search(prices, target):
    left = 0
    right = len(prices) - 1
    while left <= right:
        mid = (left + right) // 2
        if prices[mid] == target:
            return mid
        if prices[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def two_ended_search(prices, target):
    left = 0
    right = len(prices) - 1
    while left <= right:
        if prices[left] == target:
            return left
        if prices[right] == target:
            return right
        left += 1
        right -= 1
    return -1

if __name__ == "__main__":
    prices = [1000, 2000, 3000, 4000, 5000]
    target = int(input("Введите цену в рублях: "))
    print("Цены:", prices)
    print("Последовательный поиск:", linear_search(prices, target))
    print("Двоичный поиск:", binary_search(prices, target))
    print("Двусторонний поиск:", two_ended_search(prices, target))
