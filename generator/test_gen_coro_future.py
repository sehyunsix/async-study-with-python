from typing import Coroutine
import asyncio


# async def first_coroutine()-> Coroutine[int, str, str]:
#     print("firsr_coroutine 시작")
#     print("first_corutine 종료")
#     return "secondC_test 종료"

async def second_coroutine() -> Coroutine[int, str, str]:
    print("second 코루틴 시작")
    await asyncio.sleep(1)
    print("second 코루틴 종료")     
    
async def third_coroutine() -> Coroutine[int, str, str]:
    print("third 코루틴 시작")
    await second_coroutine()
    print("third 코루틴 종료") 
    return "thirdC_test 종료"


coro = third_coroutine()


async def main():
    try:
        result =coro.send(None)
        print(result)
    except StopIteration as e:
        print(f"코루틴의 반환값: {e.value}")

if __name__ == "__main__":
    asyncio.run(main())