"""Seven-day desk-break plan entry.

Rubric used while drafting (from the published judge brief):
1. On subject: seven named days, one routine each, five minutes or less,
   no equipment, with stretches, eye rest, posture work and breathing.
2. Safety first: gentle ranges, no forcing, stop cues, no balance poses,
   no neck circles, no breath holds.
3. Specific: a workday time anchor, exact moves, seconds and repetitions.
4. Beginner-proof: plain words, seated or standing at the desk, short list.
5. Real desk strain: neck, shoulders, eyes, wrists, back, hips and legs.

Variants considered: (a) one identical routine repeated daily - safe but
not day-specific; (b) yoga-style flow - richer but riskier and harder cold;
(c) themed days with a shared eye/breathing close - specific, safe and easy
to follow. Variant (c) was chosen and tightened below.
"""

from pathlib import Path

PLAN = """7-Day Desk Reset, 5 min, no kit
Gentle, never force; stop if pain/numb/dizzy. Daily close: gaze 6m away 20s; breath in4/out6 x4; sit tall, feet flat.
Day1 10:30 Neck/shoulders: chin tucks 6x3s; ear-to-shoulder 20s/side; shoulder rolls 8 fwd + 8 back; hands behind back, open chest 30s.
Day2 11:00 Eyes/posture: gaze far 20s, blink slowly 10x, repeat; ears over shoulders, tall 30s; chin tucks 6x3s; blade squeezes 8x3s.
Day3 15:00 Back/hips: march 60s; hands on thighs, hinge hips back 6x; side bend 20s/side; calf raises 12x.
Day4 10:30 Wrists/chest: prayer stretch 20s; fingers-down wrist stretch 20s/side; finger spreads 10x; wide-arm chest opener 30s.
Day5 14:30 Legs: sit-to-stand 8x slow; ankle circles 8/way; step back, heel down, calf stretch 25s/side; heel-toe taps 20x.
Day6 11:30 Spine: seated cat-cow 6 slow; twist 20s/side; overhead side reach 20s/side; chin tucks 6x3s.
Day7 12:00 Reset: march 90s; chin tucks 6x3s; shoulder rolls 8/way; open chest 30s; calf raises 12x; posture 30s."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    main()
