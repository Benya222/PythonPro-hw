from decimal import Decimal

class SalesAnalytics:
    category_revenue = {}

    completed_sales = 0
    total_revenue = 0
    average_check = round(total_revenue / completed_sales if completed_sales and total_revenue else 0, 2)
    most_popular_product = None
    highest_revenue_category = max(category_revenue, key= category_revenue.get) if category_revenue else None
    top_5_products = []

    

    
    def add_sales(self, data: list):
        for record in data:
            self.completed_sales += 1

            if self.most_popular_product is None:
                self.most_popular_product = record
            elif record.quantity > self.most_popular_product.quantity:
                self.most_popular_product = record 


            if record.status == 'completed':
                revenue = Decimal(str(record.quantity * record.price))
                self.total_revenue += revenue

                self.handle_category_revenue(record, revenue)

                self.top_5_check(record, revenue)

        self.average_check =  round(self.total_revenue / self.completed_sales if self.completed_sales and self.total_revenue else 0, 2)       
        self.highest_revenue_category = max(self.category_revenue, key= self.category_revenue.get) if self.category_revenue else None
        self.top_5_products = sorted(self.top_5_products, key= lambda p: p.quantity * p.price, reverse=True)

    def handle_category_revenue(self, record, revenue):
        if record.category in self.category_revenue.keys():
            self.category_revenue[record.category] += revenue
        else:
            self.category_revenue[record.category] = revenue

    def top_5_check(self, record, revenue):
        current_top = self.top_5_products

        if len(current_top) < 5:
            current_top.append(record)
            return
        
        floor_top_5 = min(current_top, key= lambda p: p.quantity * p.price)
        floor_top_5_revenue = floor_top_5.quantity * floor_top_5.price

        if revenue > floor_top_5_revenue:
            current_top.pop(current_top.index(floor_top_5))
            current_top.append(record)

    def get_report(self):
        block1 = f'Total sales: {self.completed_sales}\nTotal revenue: {round(self.total_revenue, 2)}\nAverage check: {self.average_check}\n'
        block2 = f'\nMost popular product: {self.most_popular_product.product}\nHighest revenue category: {self.highest_revenue_category}\n'

        products = []
        for pos, record in enumerate(self.top_5_products, 1):
            products.append(f'{pos}. {record.product} - {record.quantity * record.price}')

        block3 = "\nTop 5 products:\n" + "\n".join(products)    
            

        return '========== SALES ANALYTICS ==========\n'+ block1 + block2 + block3