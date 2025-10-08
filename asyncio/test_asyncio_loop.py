import asyncio
import threading

def start_loop(loop,start_msg):
    asyncio.set_event_loop(loop)
    loop.run_until_complete(main(start_msg))
    
async def main(start_msg):
    print("start:", start_msg)
    await asyncio.sleep(3)
    print("end:", start_msg)

async def worker(name):
    print(f"Worker {name} starting")
    await asyncio.sleep(1)
    print(f"Worker {name} finished")
    
if __name__ == "__main__":
    loop1=asyncio.new_event_loop()
    loop2=asyncio.new_event_loop()
    t1 = threading.Thread(target=start_loop, args=(loop1,"A",))
    t2 = threading.Thread(target=start_loop, args=(loop2,"B",))
    t1.start()
    t2.start()
    asyncio.run_coroutine_threadsafe(worker("Main"), loop1)