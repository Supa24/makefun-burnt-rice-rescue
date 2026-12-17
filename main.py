"""Save the burnt rice: top layer only, bread pulls the smoke."""
import os
TEXT = (
    "1. Off the heat, don't stir: spoon only pale top rice into a warm bowl; "
    "leave the scorched bottom.\n"
    "2. Lay white bread on top, cover 10 minutes to pull out the burnt smell, then discard it.\n"
    "3. Fluff with a fork, let steam escape 2 minutes, serve fluffy and smoke-free."
)
assert 1 <= len(TEXT) <= 280 and TEXT.count("\n") == 2  # exactly three steps
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
