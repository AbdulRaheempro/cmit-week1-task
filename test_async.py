import asyncio


async def process_customer(name: str, delay: float) -> str:
    print(f"{name} processing started")

    await asyncio.sleep(delay)

    print(f"{name} processing completed")

    return f"{name} done"


async def main() -> None:
    results = await asyncio.gather(
        process_customer("Ali", 2),
        process_customer("Ahmed", 1),
        process_customer("Usman", 1.5),
    )

    print(results)


asyncio.run(main())