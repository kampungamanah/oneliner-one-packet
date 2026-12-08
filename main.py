"""One Packet, One Genius Upgrade.

Writes a single vivid sentence (at most 180 characters) naming the
upgrade that lifts a packet of instant noodles to a restaurant bowl.
The trick is body: a little bloomed gelatin gives thin packet broth
the glossy, lip-coating cling of a long-simmered tonkotsu, so the
soup coats every strand instead of pooling underneath it.
"""

import os

ENTRY = (
    "Whisk a teaspoon of bloomed gelatin into the steaming, savoury "
    "broth so it turns glossy and lip-coating, clinging to each "
    "springy noodle like tonkotsu simmered all day."
)


def main() -> None:
    # Gate checks, mirrored locally: one sentence, inside the cap.
    assert ENTRY.endswith(".") and ENTRY.count(". ") == 0
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters -> {path}")


if __name__ == "__main__":
    main()
