def extract_data(f):
    records = []
    stop = 5
    counter = 0
    with open(f, 'r') as fil, open('./amazon_data.csv', 'w') as outputfile:
        line = fil.readline()
        id = skipUntilReachId(fil)

        if not id:
            fil.close()
            outputfile.close()
            return

        while id:
            id, records = getRecord(id, fil)
            if not 'discontinued product' in records:
                result = create_insert_product(records)
                outputfile.write(result)
                outputfile.write('\n')

            # counter += 1
            # if counter >= stop:
            #   break

    fil.close()
    outputfile.close()


def skipUntilReachId(fil):
    line = fil.readline()
    while line:
        if not line.startswith('Id:'):
            line = fil.readline()
        else:
            return line


def getRecord(id, fil):
    records = []
    records.append(id.strip())
    line = fil.readline()
    while line:
        if not line.startswith('Id:'):
            records.append(line.strip())
        else:
            return line, records
        line = fil.readline()

    return None, records


def create_insert_product(arr):
    attribs = ('ASIN:', 'salesrank:', 'title:', 'group:')

    result = "insert into product values ("
    id = arr[0][len('Id:'):].strip()
    result += id

    for x in attribs:
        attrib = find_attribute(arr, x)
        if attrib:
            result += ",'" + attrib + "'"

    result += ');'
    # print(result)
    return result


def find_attribute(arr, name):
    filtered = list(filter(lambda item: item.startswith(name), arr))
    if len(filtered) > 0:
        attrib = filtered[0][len(name):].strip().replace('\'', '').replace('\\', '')
        return attrib
    else:
        return None


def create_insert_similarity(arr):
    result = []
    id = arr[0][len('Id:'):].strip()
    ASIN = arr[1][len('ASIN:'):].strip()

    similarity_list = find_attribute(arr, 'similar:')
    # print(similarity_list)
    if similarity_list:
        items = list(filter(lambda x: x.strip() != '', similarity_list.split(' ')))
        for x in range(1, len(items)):
            result.append(
                "insert into product_similarity values (" + id + ", '" + ASIN + "', '" + items[x].strip() + "')\n")
    # print(result)
    return result


def create_insert_review(arr):
    id = arr[0][len('Id:'):].strip()
    ASIN = arr[1][len('ASIN:'):].strip()
    review = find_attribute(arr, 'reviews:')
    remainder = review[len('total:'):].strip()

    total = remainder[0:remainder.index('downloaded')].strip()
    remainder = remainder[remainder.index('downloaded'):].strip()
    downloaded = remainder[0:remainder.index('avg')].strip()
    downloaded = downloaded[len('downloaded:'):].strip()

    remainder = remainder[remainder.index('avg'):].strip()
    avg = remainder[len('avg rating:'):].strip()

    result = "insert into product_review values (" + id + ", '" + ASIN + "', " + total + ", " + downloaded + ", " + avg + ")"
    # print(result)
    return result


extract_data('/home/paul/Downloads/amazon-meta.txt')
