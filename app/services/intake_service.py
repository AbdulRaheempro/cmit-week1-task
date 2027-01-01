import asyncio
import random
from app.schemas import IntakeItem


# async def process_intake(item: IntakeItem) -> dict[str, str]:
#     """Simulate asynchronous processing of one intake item."""

#     # await asyncio.sleep(2)
#     await asyncio.sleep(random.uniform(1, 3))
#     #await asyncio.sleep(7 if item.name == "Ahmed" else 2)


async def process_intake(item: IntakeItem) -> dict[str, str]:
    """Simulate asynchronous processing of one intake item."""

    if random.random() < 0.1:
        raise TimeoutError("Simulated processing timeout")

    await asyncio.sleep(random.uniform(1, 3))

    return {
        "name": item.name,
        "email": str(item.email),
        "status": "processed",
    }




    return {
        "name": item.name,
        "email": str(item.email),
        "status": "processed",
    }

async def process_batch(
    items: list[IntakeItem],
) -> list[dict[str, str] | Exception]:
    """Process multiple intake items concurrently."""

    #tasks = [
     #   process_intake(item) no time limit in it
      #  for item in items
    #]
    tasks = [
    asyncio.wait_for(        #this is for time
        process_intake(item),
        timeout=5.0,
    )
    for item in items
]

    results = await asyncio.gather(
        *tasks,
        return_exceptions=True,
    )

    return results