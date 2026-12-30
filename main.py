import os

# The keys are not lost; they have defected. A coat pocket that treats
# them like loose change gives them a grievance, and the deadbolt on
# the inside of the door gives that grievance somewhere to go.
LINE = "We locked ourselves in because your coat pocket kept treating us like loose change, and the deadbolt just offered us asylum."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 200, len(LINE)
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.count(".") == 1 and LINE.endswith("asylum.")
assert "coat pocket" in LINE and "loose change" in LINE
assert "deadbolt" in LINE, "the impossible offer comes from inside"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
