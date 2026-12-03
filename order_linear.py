quantity = int(input("Количество: "))
stock = int(input("Остаток: "))

if stock < 0:
    status = "Некорректный остаток товара"
elif quantity <= 0:
    status = "Некорректное количество"
elif quantity > stock:
    status = "Недостаточно товара"
else:
    status = "Заказ доступен"

print(status)
