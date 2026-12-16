import asyncio

async def fetch_data(id,delay):
    print("data fetching")
    await asyncio.sleep(delay)
    return {"id":id,"delay":delay}

async def main():
    print("starting...")
    results= await asyncio.gather(fetch_data(1,1),fetch_data(3,2),fetch_data(4,3))
    for result in results:
        print(f"result:{result}")

asyncio.run(main())