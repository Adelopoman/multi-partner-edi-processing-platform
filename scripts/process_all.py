from pathlib import Path

inbound = Path("../inbound")

for file in inbound.glob("*.edi"):

    print("Processing:", file.name)