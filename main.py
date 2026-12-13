"""A thank-you note for the feedback sandwich."""

import pathlib


class UnsentMessage:
    bread = "Thanks for the feedback sandwich —"
    filling = (
        "the filling was 'my nephew starts Monday in the job you applied for,'"
    )
    crust = "but honestly, the bread was lovely."

    def render(self) -> str:
        return f"{self.bread} {self.filling} {self.crust}"


def main() -> None:
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(UnsentMessage().render(), encoding="utf-8")


if __name__ == "__main__":
    main()
