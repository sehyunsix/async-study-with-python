#이전 yeild 멈춘 곳에서 부터 다음 yield 까지 실행
#이전 yeild에 값을 전달함


def test():
    x = yield "first"
    print(f"Received: {x}")
    y = yield "second"
    print(f"Received: {y}")
    return "done"

if __name__ == "__main__":
    gen = test()
    print(gen.send(None))  # Start the generator
    print(gen.send("hello")) 
    try: 
        print(gen.send("world"))  #이전 yeild 멈춘 곳에서 부터 다음 yield 까지 실행
    except StopIteration as e:
        print(f"Generator finished with value: {e.value}")