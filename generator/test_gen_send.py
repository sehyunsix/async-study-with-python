#이전 yeild 멈춘 곳에서 부터 다음 yield 까지 실행
#이전 yeild에 값을 전달함

def first_test():
    print("첫 번째 테스트 시작")
    print("첫 번째 테스트 종료")

def second_test():
    print("두 번째 테스트 시작")
    yield first_test()
    print("두 번째 테스트 종료")
    yield "done"

if __name__ == "__main__":
    gen=second_test()
    try: 
        gen.send(None)
    except StopIteration as e:
        print(f"Generator finished with value: {e.value}")