#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas"]
# ///
# Export the public subset of the data to the website repo

import shutil
from pathlib import Path

import pandas as pd

SITE_DATA = Path("../tomwhite.github.com/data")

# Only these columns are used by the public pages
PUBLIC_COLUMNS = ["name", "description", "homepage", "html_url", "logo_url", "topics", "date"]

if __name__ == "__main__":
    SITE_DATA.mkdir(parents=True, exist_ok=True)

    projects = pd.read_csv("data/projects-db.csv", dtype=str)
    projects = projects[projects["published"] == "Y"][PUBLIC_COLUMNS]
    projects = projects.sort_values(by=["date", "name"], ascending=[False, True])
    projects.to_csv(SITE_DATA / "projects.csv", index=False)

    for f in ["git-commits-work.csv", "projects-lang.csv"]:
        shutil.copy(Path("data") / f, SITE_DATA / f)

    print(f"Exported {len(projects)} published projects to {SITE_DATA}")
