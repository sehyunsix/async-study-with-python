import time
import asyncio



async def async_print_100(name):
    for i in range(100):
        await asyncio.sleep(0.01)

async def main():
    task1 = asyncio.create_task(async_print_100("A"))
    task2 = asyncio.create_task(async_print_100("B"))
    await asyncio.gather(task1, task2)
    
    
if __name__ == "__main__":    
    start = time.perf_counter()
    asyncio.run(main())
    end = time.perf_counter()
    print(f"✅ asyncio: {end - start} seconds")