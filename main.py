import os

ENTRY = """Kitchen Perfumery: La Vie Est Belle, Inspired-By (30 g)
An original beginner blend from its public notes only, not the proprietary formula. Use perfumery fragrance oils/absolutes; weigh on a 0.1 g scale.
Top: blackcurrant 0.6 g, pear 0.6 g
Heart: iris 0.8 g, jasmine 0.7 g, orange blossom 0.5 g
Base: praline 1.0 g, vanilla 0.8 g, patchouli 0.4 g, tonka bean 0.6 g
Perfumer's alcohol 24.0 g. Total 30.0 g (20% fragrance).
Mix: 1) In a clean glass bottle add base, then heart, then top; swirl 30 seconds. 2) Add alcohol, cap, shake gently 1 minute. 3) Label with the date.
Macerate: rest dark and cool 14 days, shaking daily; if still harsh, rest 7 more days, then test on paper.
Patch test: dab a drop on your inner elbow, wait 24 hours, and do not wear it if skin stings, itches or reddens.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
