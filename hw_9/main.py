from reader import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics


analytics = SalesAnalytics()



def analyze_everything():
    page = 1
    while True:
        sales = [Sale.create(record) for record in read_sales(page, 20)]
        filtred_sales = list(filter(lambda r: r is not None, sales))

        if not filtred_sales:
            break

        page += 1
        analytics.add_sales(filtred_sales)



analyze_everything()

with open('./reports/sales_report.txt', 'w', encoding='utf-8') as file:
    file.write(analytics.get_report())



