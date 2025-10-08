def gen():
    try:
        yield 1
    except ValueError:
        print("🔥 ValueError를 잡았다!")
    yield 2

g = gen()
print(next(g))         
print(g.throw(ValueError))    # 🔥 ValueError를 잡았다!

