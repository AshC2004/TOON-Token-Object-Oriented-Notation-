# Reproducible token/char compression probe for TOON.
# Measures what the format actually saves on real files — no hand-picked numbers.
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from toon import TOONConverter

SAMPLES = {
    "small_function": '''def calculate_total(items: List[Item]) -> float:
    """Calculate total price of items."""
    total = 0.0
    for item in items:
        total += item.price * item.quantity
    return total
''',
    "class_with_methods": '''class OrderProcessor:
    """Processes customer orders through validation and fulfillment."""

    def __init__(self, config: dict):
        self.config = config
        self.processed = 0

    def validate(self, order: dict) -> bool:
        """Check order has required fields."""
        return "items" in order and "customer" in order

    def process(self, order: dict) -> dict:
        """Validate and fulfill one order."""
        if not self.validate(order):
            raise ValueError("invalid order")
        self.processed += 1
        return {"status": "ok", "id": self.processed}
''',
}


def main() -> None:
    converter = TOONConverter()
    total_src = total_out = 0
    for name, src in SAMPLES.items():
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
            f.write(src)
            path = Path(f.name)
        out = converter.convert_file(path).to_toon()
        path.unlink()
        saved = 100 * (1 - len(out) / len(src))
        total_src += len(src)
        total_out += len(out)
        print(f"{name}: {len(src)} chars -> {len(out)} chars ({saved:.1f}% smaller)")
    print(f"total: {total_src} -> {total_out} chars "
          f"({100 * (1 - total_out / total_src):.1f}% smaller, character heuristic not tokenizer)")
    print("NOTE: TOON is a lossy structural summary — bodies/assignments are dropped, "
          "so 'compression' here includes deleted information. Not a semantic-preserving codec.")


if __name__ == "__main__":
    main()