import random


def randomize_data_set():
    ids = list(range(1, 548551))
    random.shuffle(ids)

    training_size = int(len(ids) * 2 / 3)

    for index in training_size:
        print('insert into product_training select * from product where id=' + str(ids[index]))


randomize_data_set()
