from database.DB_connect import DBConnect
from model.Product import Product


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getDateRange():

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = "SELECT distinct (order_date) from orders o order by order_date"

        cursor.execute(query)

        for row in cursor:
            results.append(row["order_date"])

        first = results[0]
        last = results[-1]

        cursor.close()
        conn.close()
        return first, last

    @staticmethod
    def getCategories():

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct category_name 
                from categories """

        cursor.execute(query)

        for row in cursor:
            results.append(row["category_name"])


        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(category):

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct  p.*
                    from products p , categories c 
                    where p.category_id = c.category_id 
                    and c.category_name = %s """

        cursor.execute(query, (category,))

        for row in cursor:
            results.append(Product(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(category, date1, date2):

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select p1.product_id as p1, p2.product_id as p2, COUNT(DISTINCT o1.order_id) as peso1,  COUNT(DISTINCT o2.order_id) as peso2
                from products p1 , products p2, categories c , order_items oi1 , orders o1 , order_items oi2 , orders o2 
                where c.category_name = %s and c.category_id = p1.category_id and p2.category_id = c.category_id 
                and p1.product_id = oi1.product_id and p2.product_id = oi2.product_id 
                and oi1.order_id = o1.order_id and oi2.order_id = o2.order_id 
                and o1.order_date between %s and %s
                and o2.order_date between %s and %s
                and p1.product_id <>p2.product_id 
                GROUP BY p1.product_id, p2.product_id"""

        cursor.execute(query, (category, date1, date2, date1, date2))

        for row in cursor:
            results.append((row["p1"], row["p2"], row["peso1"], row["peso2"]))

        cursor.close()
        conn.close()
        return results
