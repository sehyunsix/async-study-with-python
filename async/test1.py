
"""
async 함수를 실행하면 코르틴 객체가 반환됨
코르틴 객체는 await될 때 실행되는 제너레이터 객체를 반환하는 __await__메서드를 가짐
__
"""




async def test2():
    return "test2"

async def test1():
    print("Hello from async-study-with-python!")
    return "test1"

    
if __name__ == "__main__":
    cor = test1()
    gen = cor.__await__()
    print(gen)
    try:
        print(gen.send(None))
    except StopIteration as e:
        print(f"Coroutine finished with value: {e.value}")
    