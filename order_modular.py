def check_order(quantity, stock):
    if quantity <= 0:
        status = "Некорректное количество"
    elif quantity > stock:
        status = "Недостаточно товара"
    else:
        status = "Заказ доступен"
    return status

quantity = int(input("Количество: "))
stock = int(input("Остаток: "))
status = check_order(quantity, stock)
print(status)
