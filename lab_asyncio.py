import asyncio

async def task_wait(name, time_to_sleep):
    print(f"เริ่มงาน {name} (รอ {time_to_sleep} วินาที)")
    await asyncio.sleep(time_to_sleep)
    print(f"งาน {name} สำเร็จ!")

async def main():
    print("--- ทดสอบ Asyncio ---")
    await asyncio.gather(
        task_wait("A", 3),
        task_wait("B", 1),
        task_wait("C", 2)
    )

if __name__ == "__main__":
    asyncio.run(main())