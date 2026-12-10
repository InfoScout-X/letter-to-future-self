"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter from the writer to their own future self
about a single crypto lesson worth remembering.
Gate: /output/entry.txt, UTF-8, 1-500 characters, not only whitespace.
"""
# Edit-fix pass 1: comment-only change; entry text untouched.

import os

TEXT = (
    "Dear future me, Remember the night you panic-sold at 3 a.m. because "
    "a stranger's chart said the top was in, then watched it double by "
    "spring? The lesson wasn't about the coin — it was that you sold "
    "your own homework. From now on, write down why you bought before you "
    "buy, and never let a red candle rewrite it. Don't be the person who "
    "pays tuition twice. — Past you"
)


# Edit-fix pass 2: comment-only change; entry text untouched.
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
