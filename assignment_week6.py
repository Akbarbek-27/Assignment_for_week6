# You are a data analyst for an online store. You have a dataset of products, represented as a list of tuples.
#  Each tuple contains a (product_id, category, price, units_sold). Your task is to write a Python script to extract key business metrics from this data.

# You must implement the following functions:

# calculate_product_revenue(product_tuple):
# Input: A single product tuple (id, cat, price, sold).
# Output: The total revenue for that product (price * units_sold).
# find_top_revenue_product(products):
# Input: The main list of product tuples.
# Output: The product_id of the product that generated the most revenue. If there’s a tie, return the product_id that comes first alphabetically.
# get_products_in_category(products, category_name):
# Input: The products list and a string category_name.
# Output: A list of product_ids that belong to the specified category. The list should be sorted alphabetically.
# get_category_sales_summary(products):
# Input: The products list.
# Logic: Find all unique categories. For each category, calculate the total number of units sold.
# Output: A list of tuples ('category_name', total_units_sold). This list must be sorted alphabetically by category name.
# Finally, create a main function analyze_products(products) that uses your helper functions to
#  return a summary tuple containing: (top_revenue_product_id, electronics_product_ids, category_summary)

# Testing Inputs:

# products = [
#     ('P101', 'Electronics', 799.99, 150),
#     ('P205', 'Books', 24.50, 500),
#     ('P102', 'Electronics', 499.50, 200),
#     ('P301', 'Home Goods', 120.00, 800),
#     ('P206', 'Books', 19.99, 650)
# ]
# Expected Output:

# ('P101', ['P101', 'P102'], [('Books', 1150), ('Electronics', 350), ('Home Goods', 800)])
def calculate_product_revenue(product_tuple):
    product_id, category, price, units_sold = product_tuple
    return price * units_sold
def find_top_revenue_product(products):
    new_max = 0
    new_top = ""
    for product in products:
        revenue = calculate_product_revenue(product)
        if revenue > new_max:
            new_max = revenue
            new_top = product[0]
        elif revenue == new_max:
            new_top = min(new_top, product[0])
    return new_top
def get_products_in_category(products, category_name):
    matching = []
    for product in products:
        if product[1] == category_name:
            matching.append(product[0])
    matching.sort()
    return matching
def get_category_sales_summary(products):
    unique_categories = []
    for product in products:
        category = product[1]
        if category not in unique_categories:
            unique_categories.append(category)
    result = []
    for category in unique_categories:
            total_units = 0
            for produc in products:
              if produc[1] == category:
                total_units += produc[-1]
            result.append((category, total_units))
    result.sort()
    return result
def analyze_products(products):
    top_product = find_top_revenue_product(products)
    electronic = get_products_in_category(products, 'Electronics')
    summary = get_category_sales_summary(products)
    return top_product, electronic, summary
products = [
     ('P101', 'Electronics', 799.99, 150),
     ('P205', 'Books', 24.50, 500),
     ('P102', 'Electronics', 499.50, 200),
     ('P301', 'Home Goods', 120.00, 800),
     ('P206', 'Books', 19.99, 650)
 ]
print(analyze_products(products))