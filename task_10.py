import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print(
            f"Function {func.__name__} "
            f"took {end - start:.4f} seconds"
        )

        return result

    return wrapper

@timer
def heavy_computation(n):
    return sum(i * i for i in range(n))

numbers = [1, 2, 3, 4, 5]

squared = list(map(lambda x: x ** 2, numbers))

filtered = list(filter(lambda x: x > 10, squared))

print(squared)
print(filtered)

heavy_computation(1000000)