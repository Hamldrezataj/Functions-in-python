def calculate_price( price, discount_price) :
    final_price=price -(price*discount_price/100)
    return  final_price
price1=int(input("enter_price_calculate"))
discount_price1=int(input("enter_your_discount"))
result=calculate_price(price1,discount_price1)
print(result)