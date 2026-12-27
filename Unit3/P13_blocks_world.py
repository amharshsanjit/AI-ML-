"""Practical 13: Blocks World - represent states and check validity."""

def is_valid(on, blocks):
    """on maps each block to the block below it, or 'table'."""
    if set(on) != set(blocks):
        return False, "every block needs exactly one position"
    supports = [s for s in on.values() if s != "table"]
    if any(s not in blocks for s in supports):
        return False, "unknown support"
    if len(supports) != len(set(supports)):
        return False, "two blocks on the same block"
    for block in blocks:
        seen = set()
        while block != "table":
            if block in seen:
                return False, "cycle in stacking"
            seen.add(block)
            block = on[block]
    return True, "valid"

def clear(block, on):
    return block not in on.values()

def move(on, block, dest):
    if not clear(block, on) or (dest != "table" and (dest == block or not clear(dest, on))):
        raise ValueError(f"illegal move: {block} -> {dest}")
    return {**on, block: dest}

if __name__ == "__main__":
    blocks = ["A", "B", "C"]
    states = {
        "A on B, B on C": {"A": "B", "B": "C", "C": "table"},
        "A and C on B": {"A": "B", "C": "B", "B": "table"},
        "cycle": {"A": "B", "B": "A", "C": "table"},
    }
    for name, state in states.items():
        print(f"{name}: {is_valid(state, blocks)}")
    s = states["A on B, B on C"]
    print("clear(A):", clear("A", s), " clear(B):", clear("B", s))
    print("After moving A to table:", move(s, "A", "table"))
