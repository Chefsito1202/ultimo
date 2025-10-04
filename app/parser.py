import re

def parse_message(text, conversion_lookup=None):
    results = []
    blocks = text.strip().split("\n\n")
    for block in blocks:
        current = {}
        for line in block.split("\n"):
            k, v = [p.strip() for p in line.split(":", 1)] if ":" in line else (None, None)
            if not k:
                continue
            lk = k.lower()
            if lk.startswith("fecha"):
                current["date"] = v
            elif lk.startswith("cliente"):
                current["client_name"] = v
            elif lk.startswith("producto"):
                m = re.match(r"(\d+)\s+(\w+)\s+(.+)", v)
                if m:
                    current["quantity"] = float(m.group(1))
                    current["unit"] = m.group(2)
                    current["product_name"] = m.group(3)
                else:
                    current["product_name"] = v
            elif lk.startswith("cantidad"):
                current["quantity"] = float(v)
            elif lk.startswith("unidad"):
                current["unit"] = v
            elif lk.startswith("precio unitario"):
                current["price_unit"] = float(v)
        if "quantity" in current and "price_unit" in current:
            current["total_price"] = current["quantity"] * current["price_unit"]
        results.append(current)
    return results