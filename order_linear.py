quantity = int(input("Количество: "))
stock = int(input("Остаток: "))
if quantity <= 0:
    status = "Некорректное количество"
elif quantity > stock:
    status = "Недостаточно товара"
else:
    status = "Заказ доступен"
print(status)
