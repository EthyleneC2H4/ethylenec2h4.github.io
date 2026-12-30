"""Render the personal site's public upstream pull request lists."""

import argparse
from html import escape
import json
from pathlib import Path
import subprocess


GITHUB_SEARCH = "is:pr is:public author:EthyleneC2H4 -user:EthyleneC2H4"
OPEN_MATH = "lefttosolve2/open-math-agents"
V2X = "meng2180/V2X-Cooperative-Perception"
PR_NOTES = {
    "modelscope/evalscope#2785": "Exclude traces without a measurable decode interval from Decode TPS summaries.",
    "mostlygeek/llama-swap#1578": "Read token counts from usage JSON split across lines in server-sent events.",
    "LMCache/LMCache#7876": "Keep lifecycle state only for sampled L0 cache blocks.",
    "LMCache/LMCache#7873": "Avoid copying all 100,000 keys when replacing a sample in the reuse tracker.",
    "verl-project/verl#9636": "Reduce retained memory in VeOmni router replay by casting to int64 after Ulysses slicing.",
    "ggml-org/llama.cpp#36216": "Track GGUF shard size incrementally when adding tensors.",
    f"{OPEN_MATH}#258289": "Proved the conjectured bounds on the ratio in A165660.",
    f"{OPEN_MATH}#273426": "Reduced A366724 to three statements about arithmetic progressions.",
    f"{OPEN_MATH}#189418": "Checked four-number windows for A258661 through 100,000.",
    f"{V2X}#2": "Added the inference scripts for the first two research questions.",
    f"{V2X}#3": "Set up dataset directories for OPV2V, OPV2V Hetero and V2XSET.",
}


def collect_pull_requests(pages):
    if not pages or any(page["incomplete_results"] for page in pages):
        raise ValueError("GitHub did not return a complete pull request search.")

    pull_requests = [item for page in pages for item in page["items"]]
    expected_count = pages[0]["total_count"]
    if (
        len(pull_requests) != expected_count
        or len({pr["html_url"] for pr in pull_requests}) != expected_count
        or any(page["total_count"] != expected_count for page in pages)
    ):
        raise ValueError("GitHub search totals changed or some pull requests were missing.")
    return pull_requests


def fetch_pull_requests():
    result = subprocess.run(
        [
            "gh", "api", "--method", "GET", "--paginate", "--slurp", "search/issues",
            "-f", f"q={GITHUB_SEARCH}",
            "-f", "sort=created", "-f", "order=asc", "-F", "per_page=100",
        ],
        check=True,
        stdout=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        timeout=90,
    )
    return collect_pull_requests(json.loads(result.stdout))


def repository(pr):
    return pr["repository_url"].split("/repos/", 1)[1]


def status(pr):
    if pr["pull_request"]["merged_at"]:
        return "Merged"
    if pr["state"] == "closed":
        return "Closed"
    return "Draft" if pr.get("draft") else "Open"


def render_list(pull_requests, include_project):
    if not pull_requests:
        return "          <p>No public pull requests.</p>\n"

    classes = "pulls project-pulls" if include_project else "pulls"
    lines = [f'          <ul class="{classes}" aria-label="GitHub pull requests">']
    ordered = sorted(
        pull_requests,
        key=lambda pr: (pr["closed_at"] or pr["created_at"], pr["html_url"]),
        reverse=True,
    )
    for pr in ordered:
        repo = repository(pr)
        label = f"#{pr['number']}"
        if include_project:
            project = "EvalScope" if repo == "modelscope/evalscope" else repo.split("/", 1)[1]
            label = f"{project} {label}"
        title = PR_NOTES.get(f"{repo}#{pr['number']}", pr["title"])
        state = status(pr)
        lines.append(
            f'            <li><a href="{escape(pr["html_url"])}">{escape(label)}</a>'
            f'<span><span class="pr-status" data-state="{state.lower()}">{state}</span> '
            f"{escape(title)}</span></li>"
        )
    lines.append("          </ul>")
    return "\n".join(lines) + "\n"


def render_homepage(homepage, pull_requests):
    sections = {"upstream": [], "open-math": [], "v2x": []}
    named_repositories = {OPEN_MATH.lower(): "open-math", V2X.lower(): "v2x"}
    for pr in pull_requests:
        sections[named_repositories.get(repository(pr).lower(), "upstream")].append(pr)

    for section, items in sections.items():
        start = f"          <!-- github-prs:{section} -->\n"
        end = f"          <!-- /github-prs:{section} -->"
        before, found_start, remainder = homepage.partition(start)
        _, found_end, after = remainder.partition(end)
        if not found_start or not found_end:
            raise ValueError(f"Missing contribution list markers for {section}.")
        homepage = before + start + render_list(items, section == "upstream") + end + after
    return homepage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("homepage", type=Path, help="HTML page to refresh")
    args = parser.parse_args()
    pull_requests = fetch_pull_requests()
    homepage = args.homepage.read_text(encoding="utf-8")
    refreshed = render_homepage(homepage, pull_requests)
    args.homepage.write_text(refreshed, encoding="utf-8")
    print(f"Rendered {len(pull_requests)} public upstream pull requests.")


if __name__ == "__main__":
    main()
