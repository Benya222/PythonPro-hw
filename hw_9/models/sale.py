class Sale:
    STATUSES = ['completed', 'cancelled', 'pending']
    VALID_KEYS = {'id', 'product', 'category', 'quantity', 'price', 'status'}

    attempts = 0
    successful = 0

    def __init__(self, record):
        self.id = record["id"]
        self.product = record["product"]
        self.category = record["category"]
        self.quantity = record["quantity"]
        self.price = record["price"]
        self.status = record["status"]

    @classmethod
    def create(cls, record: dict):
        cls.attempts += 1

        if not set(record.keys()) == cls.VALID_KEYS:
            return None
        
        try:
            id = int(record['id'])
            record['id'] = id

            quantity = int(record["quantity"])
            record['quantity'] = quantity

            price = float(record["price"])
            record['price'] = price

            product = record["product"]
            category = record["category"]
            status = record["status"]
        except ValueError:
            return None 



        if id <= 0 or quantity <= 0 or price <= 0:
            return None

        if not isinstance(product, str) or not isinstance(category, str):
            return None

        if status not in cls.STATUSES:
            return None

        cls.successful += 1
        return cls(record)
