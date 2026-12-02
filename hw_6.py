class Product:
    CATEGORY_LIST = ['Electronics', 'Food', 'Games']

    def __init__(self, name, price, quantity, category):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError('назва не може бути порожньою')

        self.__name = value

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("ціна не може бути від'ємною")

        self.__price = value

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("кількість не може бути від'ємною")

        self.__quantity = value

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self, value):
        if not value:
            raise ValueError('категорія не може бути порожньою')

        if value in self.CATEGORY_LIST: 
            self.__category = value
        else:
            raise ValueError(f'Категорії немає у списку категорій. Список: {", ".join(self.CATEGORY_LIST)}.') 

    def increase_stock(self, amount):
        if amount <= 0:
            raise ValueError("кількість не може бути від'ємною")

        self.quantity += amount

    def decrease_stock(self, amount):
        if amount <= 0:
            raise ValueError("кількість не може бути від'ємною")

        if amount > self.quantity:
            raise ValueError('не вистачає кількості')
        
        self.quantity -= amount

    def calculate_total_value(self):
        return self.price * self.quantity

    def __str__(self):
        return f"Назва: {self.name}, Ціна: {self.price}, Кількість: {self.quantity}, Категорія: {self.category}"

    def __eq__(self, other_product):
        if not isinstance(other_product, Product):
            raise ValueError("об'єкт Product може проводити операції лише з об'єктом Product")

        return self.name == other_product.name and self.category == other_product.category

    def __lt__(self, other_product):
        if not isinstance(other_product, Product):
            raise ValueError("об'єкт Product може проводити операції лише з об'єктом Product")
                
        return self.price < other_product.price

    def __add__(self, other_product):
        if not isinstance(other_product, Product):
            raise ValueError("об'єкт Product може проводити операції лише з об'єктом Product")

        self.quantity += other_product.quantity
        return self.quantity


    def __mul__(self, other):
        self.quantity *= other
        return self.quantity

prod1 = Product('prod1', 20, 37, 'Games')
prod2 = Product('prod2', 38, 59, 'Food')


print('=== Збільшення запасів ===')
print(str(prod1))
prod1.increase_stock(3)
print(str(prod1))

print('\n=== Зменшення запасів ===')
print(str(prod1))
prod1.decrease_stock(10)
print(str(prod1))
print('=== ===')
print(f'Загальна вартість товару: {prod1.calculate_total_value()}')
print('===  Магічні методи ===')
print(str(prod1))
print(str(prod2))
print(f'{prod1.name} == {prod2.name} це {prod1 == prod2}')
print(f'{prod1.name} < {prod2.name} це {prod1 < prod2}')

print(f'{prod1.name} + {prod2.name} це {prod1 + prod2}')
print(str(prod1))
print(f'{prod1.name} * 3 це {prod1 * 3}')
print(str(prod1))