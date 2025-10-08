import asyncio

async def main():
    print("Hello, World!")
    g= gen()
    print(await g.__anext__())
    print(await g.__anext__())
    print("Goodbye, World!")
    
async def gen():
    yield await asyncio.sleep(1, result=1)
    yield await asyncio.sleep(1, result=2)
    yield await asyncio.sleep(1, result=3)
    

if __name__ == "__main__":
    asyncio.run(main())