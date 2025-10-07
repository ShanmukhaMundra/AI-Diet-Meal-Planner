from models import InventoryInput, InventoryResponse


class InventoryAgent:
    def __init__(self):
        pass

    def run(self, data: InventoryInput) -> InventoryResponse:
        # Deterministically filter out empty or whitespace-only items
        usable = [item.strip() for item in data.items if isinstance(item, str) and item.strip()]
        return InventoryResponse(
            usable_items=usable,
            message="Filtered usable items successfully."
        )