import threading
import time
import asyncio

def thread_print_100(name):
    
    for i in range(100):
        time.sleep(0.01)

t1 = threading.Thread(target=thread_print_100, args=("A",))
t2 = threading.Thread(target=thread_print_100, args=("B",))



async def async_print_100(name):
    for i in range(100):
        await asyncio.sleep(0.01)

async def main():
    task1 = asyncio.create_task(async_print_100("A"))
    task2 = asyncio.create_task(async_print_100("B"))
    await asyncio.gather(task1, task2)
    
    
if __name__ == "__main__":    
    start =time.perf_counter()
    t1.start()
    t2.start()

    t1.join()
    t2.join()
    end = time.perf_counter()
    print(f"✅ Thread: {end - start} seconds")

        
    start = time.perf_counter()
    asyncio.run(main())
    end = time.perf_counter()
    print(f"✅ asyncio: {end - start} seconds")