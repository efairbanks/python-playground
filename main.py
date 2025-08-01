from functools import reduce
from math import floor

print(reduce(
    lambda x, y: y + x,
    list(map(
        lambda x: [floor(x["value"]/4)],
        list(filter(
            lambda x: x["index"] % 2 == 0,
            list(map(
                lambda i: {"index": i, "value": i*2},
                [i for i in range(10)]))))))))