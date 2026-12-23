import sys, tomllib
import xml.etree.ElementTree as ET
with open(sys.argv[1], "rb") as f:
    cfg = tomllib.load(f)
tree = ET.parse(cfg["junit_path"])
root = tree.getroot()
fails = int(root.attrib.get("failures", "0"))
time_s = float(root.attrib.get("time", "0"))
print(f"{cfg['junit_path']}\t{fails}\t{time_s:.2f}")
sys.exit(1 if fails > cfg.get("max_failures", 0) else 0)