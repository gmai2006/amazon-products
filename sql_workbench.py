import mysql.connector


def main():
    query = input('Enter SQL query or type quit to exist the SQL workbench: ')

    while query and query != 'quit':
        doQuery(query)
        query = input('Enter SQL query or type quit to exist the SQL workbench: ')


def doQuery(query):
    myConnection = mysql.connector.connect(host='localhost', user='dung', passwd='saigon123$$', db='amazon_product')
    cur = myConnection.cursor()
    try:
        cur.execute(query)

        myresult = cur.fetchall()

        for x in myresult:
            print(x)
    except mysql.connector.Error as e:
        try:
            print("MySQL Error ", e)
            return None
        except IndexError:
            return None

    finally:
        cur.close()
        myConnection.close()


main()
