nums = [1,2,3]
itr = iter(nums)

# print(next(itr))
# print(next(itr))
# print(next(itr))

def func():
    return 1

# print(func())

def gen():
    yield 1
    yield 2
    yield 3
g = gen()
# print(next(g))
# print(next(g))
# print(next(g))


def get_numbers():
    for i in range(43):
        yield i

numbers = get_numbers()
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))

nums = [1,2,3]
it = iter(nums)
# print(next(it))
# print(next(it))
# print(next(it))
it = iter([1])
# print(next(it))

def count_up(n):
    for i in range(1, n+1):
        yield i
n = [5,3]
count = count_up(n)
# print(next(count))
# print(next(count))

def squares(n):
    for i in range(n):
        yield i*i

n = [5,3]
sqauress = squares(n)
print(next(sqauress))
print(next(sqauress))