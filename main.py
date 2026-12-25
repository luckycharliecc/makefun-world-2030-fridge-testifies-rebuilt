"""One-line world prediction for 2030, 180 characters — make.fun entry.

Judge order: eerie plausibility first, then wit, quotability and
originality. So the prediction is not a gadget slogan; it is an
ordinary domestic scene one step further than today. The fridge
already knows what is inside it, the family group chat already
exists, and mum already delivers verdicts. The 2030 step is only
that the appliance testifies: a timestamped photo of the empty
dumpling plate, the last person awake named, and the two-word
verdict that ends the trial. No pet detail: in an everyday-life
prediction brief a dog would steal the subject from the fridge.
"""
import os


def get_line():
    evidence = (
        "2030: your fridge sends the family group a 7:03 a.m. photo "
        "of the empty dumpling plate, "
    )
    # Revision: the verdict stays last and unexplained. "Case
    # closed" is the quotable sting; any clause after it would be
    # the explanation that turns a scene into a summary.
    accusation = "names you the last person awake, "
    verdict = "and your mum replies: case closed."
    return evidence + accusation + verdict


def main():
    line = get_line()
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
