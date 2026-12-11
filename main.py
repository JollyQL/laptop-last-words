"""Write the dying laptop's last line to /output/entry.txt.

At 1% battery the laptop has exactly one breath left, and it spends it
on the two relationships that defined its life: the charger it loved,
and the unsaved file it is taking down with it.
"""

import os

LINE = "Tell my charger I loved her. Your unsaved file sends its regards."


def main():
    # The gate allows 1 to 120 characters; keep the last words inside it.
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
