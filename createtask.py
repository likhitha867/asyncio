import asyncio

async def fetch_data(id,delay):
    print("data fetching")
    await asyncio.sleep(delay)
    return {"id":id,"delay":delay}

async def main():
    print("starting...")
    task1=asyncio.create_task(fetch_data(3,3))
    task2=asyncio.create_task(fetch_data(2,1))
    result1=await task1
    task3=asyncio.create_task(fetch_data(1,4))
    result2=await task2
    result3=await task3
    print(result1,result2)
    print(result3)

asyncio.run(main())