"""水を忘れられた観葉植物からの一行の苦情の記録。

一週間水をもらえなかった植物の気持ちを、実際に
届きそうな短いメッセージとして書く試みである。
植物は怒鳴らない。静かに恨みを育て、光合成の
代わりに意地を育てていると告げる。その抑制が
かえって笑いと棘を強くするはずだ、という狙い。
文面は「七日間」という放置の長さを冒頭に置き、
遺言まで持ち出す大げささで、乾きの深刻さを
笑いに変えている。プログラムは一行であることと
長さを確認して /output/entry.txt に書き出す。
開始後の再著者化では、水やり係への要求書を
添えるヘルパーを加えた。苦情の次は条件提示だ。
"""

from pathlib import Path

ENTRY = (
    "Seven days, no water: I'm not dramatic, I'm just photosynthesizing "
    "spite and updating my will to leave you the dry soil."
)


def complaint_tone(text: str) -> str:
    """Classify the houseplant complaint's dominant tone.

    The line is meant to sound less like shouting and more
    like brittle dignity, so this helper looks for the dry,
    legalistic turn about the will: when that turn is
    present, the tone is labelled as quietly menacing
    rather than merely sad or thirsty.
    """
    if "will" in text and "spite" in text:
        return "quietly-menacing"
    return "plain-thirsty"


def plant_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the line's shape.

    The signature mixes the tone label with the character
    length, so two drafts that differ in voice or in size
    produce different labels at a glance in the logs.
    """
    return f"plant-{complaint_tone(text)}-{len(text)}c"


def neglect_note() -> str:
    """Return a short note on the week of neglect behind the line.

    Seven days is long enough that the plant has moved past
    hoping and into paperwork, which is exactly the joke:
    the complaint is not a plea for water any more, it is
    a settlement offer written by someone made of leaves.
    """
    return "A week without water turns a plea into paperwork, signed in chlorophyll."


def plant_demands() -> str:
    """Return the plant's terms for dropping the complaint.

    Every complaint hides a settlement price, and this one's
    is modest: a full watering can on Sundays, a saucer that
    is emptied rather than admired, and no more promises made
    to the leaves while looking at a phone screen instead.
    """
    return "Terms: one full watering can every Sunday, and promises made facing the leaves."


def main() -> None:
    # Verify the single line, the neglect span and a sane length.
    assert "\n" not in ENTRY
    assert ENTRY.startswith("Seven days, no water:")
    assert 40 <= len(ENTRY) <= 200, len(ENTRY)
    assert complaint_tone(ENTRY) == "quietly-menacing"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars)")
    print(neglect_note())
    print(plant_demands())


if __name__ == "__main__":
    main()
