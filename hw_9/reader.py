import csv
from itertools import islice


def read_sales(page=1, per_page=20):
    start = (page - 1) * per_page
    end = start + per_page

    with open("./data/sale.csv", 'r', encoding='utf-8') as file:
        content = csv.DictReader(file)
        return list(islice(content, start, end))



