"""Create an empty rebuttal project from the templates bundled with the skill."""

import argparse
from pathlib import Path
from shutil import copyfile


ASSETS = Path(__file__).resolve().parents[1] / "assets"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("venue", choices=("arr", "tois"))
    parser.add_argument("directory", type=Path, help="New project directory")
    parser.add_argument("--reviewers", type=int, help="Number of ARR reviewer drafts")
    args = parser.parse_args()
    if args.reviewers is not None and (args.venue != "arr" or args.reviewers < 1):
        parser.error("--reviewers takes a positive count for an ARR project")
    if args.directory.exists():
        parser.error("Choose a new directory. For an existing project, copy only the templates you need.")

    templates = {"evidence/concerns.md": "evidence-map.md"}
    if args.venue == "arr":
        templates["drafts/overall.md"] = "arr-overall.md"
        for index in range(1, (args.reviewers or 1) + 1):
            templates[f"drafts/reviewer-{index}.md"] = "arr-reviewer.md"
    else:
        templates["drafts/response-letter.md"] = "tois-response.md"

    for source in templates.values():
        if not (ASSETS / source).is_file():
            parser.error(f"Missing bundled template: {source}")
    args.directory.mkdir(parents=True)
    folders = ["inputs", "evidence", "drafts", "submission"]
    if args.venue == "tois":
        folders.append("revised-manuscript")
    for folder in folders:
        (args.directory / folder).mkdir()
    for destination, source in templates.items():
        copyfile(ASSETS / source, args.directory / destination)
    print(f"Created {args.venue.upper()} workspace in {args.directory}")


if __name__ == "__main__":
    main()
