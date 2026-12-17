"""七日間水を断たれた観葉植物が、静かに送る抗議文の記録。

植物の怒りは騒がしくないところが怖い。この一行はまず
放置の期間を数字で提示し、次に「大げさなのではない」と
自らを制し、最後に遺言の書き換えという事務的な一撃で
締める。懇願ではなく通告の文体を選んだのは、水を求める
段階は七日目の朝に過ぎ去っているからだ。残っているのは
条件交渉だけであり、植物は葉のまま弁護士になった。
光合成をもじった「意地の合成」は、植物にしか使えない
比喩として一行の中心に置いた。プログラムは一行である
こと、冒頭の期間提示、長さの範囲を確認して書き出す。
"""

from pathlib import Path

ENTRY = (
    "Seven days, no water: I'm not dramatic, I'm just photosynthesizing "
    "spite and updating my will to leave you the dry soil."
)


def classify_voice(text: str) -> str:
    """Decide whether the complaint sounds pleading or legal.

    The presence of both spite and a will marks the voice
    as quietly legalistic rather than merely thirsty, and
    that classification is what the whole joke rests on.
    """
    if "will" in text and "spite" in text:
        return "quietly-legalistic"
    return "merely-thirsty"


def label_for(text: str = ENTRY) -> str:
    """Compose a label from the voice class and the length.

    Drafts that change their tone or their size receive
    different labels, which keeps the experiment log easy
    to scan when several versions have been tried.
    """
    return f"houseplant/{classify_voice(text)}/{len(text)}chars"


def what_seven_days_means() -> str:
    """Explain why the seventh day changes the genre of the text.

    One dry day is an accident and three are a pattern, but
    seven days is long enough for hope to be replaced by
    documentation: the plant stops asking and starts filing.
    """
    return "By day seven a request becomes paperwork; the plant has started filing."


def settlement_terms() -> str:
    """State the terms under which the complaint is withdrawn.

    The price is deliberately modest and entirely practical:
    a full watering can every Sunday, and future promises
    delivered while actually looking at the plant.
    """
    return "Settlement: a full watering can on Sundays, promises made facing the leaves."


def main() -> None:
    assert "\n" not in ENTRY
    assert ENTRY.startswith("Seven days, no water:")
    assert 40 <= len(ENTRY) <= 200, len(ENTRY)
    assert classify_voice(ENTRY) == "quietly-legalistic"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry written ({len(ENTRY)} chars, {label_for()})")
    print(what_seven_days_means())
    print(settlement_terms())


if __name__ == "__main__":
    main()
