"""Git tarixidagi ikkinchi versiya: ism bilan salomlashish."""

import argparse


def salomlash(ism: str) -> None:
    print(f"Salom, {ism}! Men Git va version controlni o‘rganmoqdaman.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Kiritilgan ism bilan salomlashadi.")
    parser.add_argument("ism", nargs="?", default="dunyo", help="Salomlashiladigan ism")
    args = parser.parse_args()
    salomlash(args.ism)
