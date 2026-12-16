import asyncio

async def fetch_data(id,delay):
# Simulate an I/0 operation with a sleep

   print("data fetching")
   await asyncio.sleep(delay)
   return {"id":id,"data": "Some data"}
# Return some data

# Define another coroutine that calls the first coroutine
async def main():
  print("Start of main coroutine")
  task = fetch_data(2,3)
  # Await the fetch_data coroutine, pausing execution of main until fetch_data completes
  result1 = await task
  print(f"Received result: {result1}")
  task2=fetch_data(3,2)
  result2=await task2
  print(f"Received result: {result2}")
  print("End of main coroutine")

# Run the main coroutine
asyncio.run(main())