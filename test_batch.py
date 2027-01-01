
import asyncio

from app.schemas import IntakeItem
from app.services.intake_service import process_batch


async def main() -> None:
    customers = [
        IntakeItem(
            name="Ali",
            email="ali@example.com",
            message="Need technical support",
        ),
        IntakeItem(
            name="Ahmed",
            email="ahmed@example.com",
            message="Need account assistance",
        ),
        IntakeItem(
            name="Usman",
            email="usman@example.com",
            message="Need product information",
        ),
    ]

    results = await process_batch(customers)

    for result in results:
        if isinstance(result, Exception):
            #print(f"FAILED: {result}")
            print(f"FAILED: {type(result).__name__}: {result}")
        else:
            print(result)


asyncio.run(main())
