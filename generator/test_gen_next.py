def test():
    for i in range(3):
        yield i


if __name__ == "__main__":
    gen =test()
    print(next(gen))
    print(next(gen))
    print(next(gen))
    print(next(gen))