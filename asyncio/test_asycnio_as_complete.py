import asyncio
from asyncio import create_task, open_connection, as_completed



async def main():
    ipv4_connect = create_task(open_connection("54.206.120.0", 80))
    ipv6_connect = create_task(open_connection("54.206.120.0", 80))
    tasks = [ipv4_connect, ipv6_connect]
    
    for earliest_connect in as_completed(tasks):
        # earliest_connect 가 완료했습니다. 결과는 어웨이트하거나
        # earliest_connect.result() 를 호출해서 얻을 수 있습니다.
        reader, writer = await earliest_connect

        if earliest_connect is ipv6_connect:
            print("IPv6 connection established.")
        else:
            print("IPv4 connection established.")

if __name__ == "__main__":
    asyncio.run(main())