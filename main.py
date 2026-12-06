# What Your Rice Cooker Has Been Waiting to Say (<=140 chars).
#
# Candidates, each on a different premise:
# 1. Keep-warm betrayal: "I kept your rice warm for six hours while you
#    ordered noodles. Six. I counted. It's all I do."
# 2. Washed only for guests: "You only wash my pot when guests are
#    coming; the rest of the year I am just a warm place where rice goes
#    to be forgotten."
# 3. The diet cycle: "Every January you promise brown rice and smaller
#    portions; by February I'm back to white rice at midnight, saying
#    nothing."
# 4. Lid-lifting: "Stop lifting my lid to check if I'm done. You've done
#    it 3,000 times; I have never once finished early out of encouragement."
# 5. The knuckle measure: "You measure water with your knuckle, ignore
#    the line printed inside me, then blame me for the texture. I labelled
#    myself for a reason."
#
# Winner: #1. It is unmistakably the machine's voice — patient, literal,
# keeping count — built on one specific counter-top detail (six hours on
# keep-warm, betrayed by takeaway noodles), and the turn is saved for the
# last four words. Reads aloud in three beats: charge, count, confession —
# the shortest line here, and every word is doing grievance work.

import os

ENTRY = (
    "I kept your rice warm for six hours while you ordered noodles. "
    "Six. I counted. It's all I do."
)


def main():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
