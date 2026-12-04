
import json
import os
import subprocess
import sys

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

import warmup


def git_commit_count(file_path: str | None = None) -> int:
    """Return the number of commits in HEAD, optionally filtered by file_path."""

    cmd = ["git", "rev-list", "--count", "HEAD"]

    if file_path:
        cmd += ["--", file_path]

    try:
        output = subprocess.check_output(
            cmd,
            stderr=subprocess.DEVNULL
        ).decode().strip()

        return int(output)

    except (subprocess.CalledProcessError, ValueError, OSError):
        return 0


results = []
total_score = 0

# 1. Check student.json (2 pts)

student_id = "UNKNOWN"
full_name = "UNKNOWN"

try:
    with open("student.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    student_id = str(data.get("student_id", "")).strip()
    full_name = str(data.get("full_name", "")).strip()

    if (
        student_id
        and "REPLACE" not in student_id
        and full_name
        and "REPLACE" not in full_name
    ):
        results.append(
            ("Student Info (`student.json`)", 2, 2, "Pass")
        )
        total_score += 2
    else:
        results.append(
            ("Student Info (`student.json`)", 0, 2,
             "Placeholder not updated")
        )

except (OSError, json.JSONDecodeError, AttributeError) as e:
    results.append(
        ("Student Info (`student.json`)", 0, 2,
         f"Invalid student information: {e}")
    )


# 2. Check sum_even (3 pts)

try:
    assert warmup.sum_even([1, 2, 3, 4, 5, 6]) == 12
    assert warmup.sum_even([1, 3, 5]) == 0
    assert warmup.sum_even([]) == 0
    assert warmup.sum_even([-2, 0, 4]) == 2

    results.append(
        ("`sum_even()` Function", 3, 3, "Pass")
    )
    total_score += 3

except Exception as e:
    results.append(
        ("`sum_even()` Function", 0, 3,
         f"Failed test cases: {type(e).__name__}: {e}")
    )


# 3. Check BankAccount class (3 pts)

try:
    acc = warmup.BankAccount("Alice", 100.0)

    assert acc.get_balance() == 100.0

    assert acc.deposit(50.0) is True
    assert acc.get_balance() == 150.0

    assert acc.deposit(-10.0) is False
    assert acc.deposit(0) is False

    assert acc.withdraw(40.0) is True
    assert acc.get_balance() == 110.0

    assert acc.withdraw(200.0) is False
    assert acc.withdraw(-5.0) is False
    assert acc.get_balance() == 110.0

    results.append(
        ("`BankAccount` Class", 3, 3, "Pass")
    )
    total_score += 3

except Exception as e:
    results.append(
        ("`BankAccount` Class", 0, 3,
         f"Failed test cases: {type(e).__name__}: {e}")
    )


# 4. Check Incremental Commits (2 pts)

commit_count = git_commit_count()
student_json_commits = git_commit_count("student.json")
warmup_commits = git_commit_count("warmup.py")

if (
    commit_count >= 4
    and student_json_commits >= 2
    and warmup_commits >= 3
):
    results.append((
        "Incremental Commits Audit",
        2,
        2,
        f"Pass ({commit_count} total; "
        f"student.json: {student_json_commits - 1} edit, "
        f"warmup.py: {warmup_commits - 1} edits)"
    ))
    total_score += 2

else:
    reasons = []

    if commit_count < 4:
        reasons.append(
            f"total commits={commit_count} (need >=4)"
        )

    if student_json_commits < 2:
        reasons.append(
            "student.json not committed separately"
        )

    if warmup_commits < 3:
        reasons.append(
            f"warmup.py edits={max(0, warmup_commits - 1)} "
            "(need >=2)"
        )

    results.append((
        "Incremental Commits Audit",
        0,
        2,
        "Failed: " + ", ".join(reasons)
    ))


# 5. Build Markdown Scorecard

lines = [
    "## Algorithms and Data Structures — Assignment 0 Scorecard",
    f"**Student:** `{student_id}` — {full_name}",
    "",
    "| Rubric Item | Score | Status |",
    "| :--- | :---: | :--- |",
]

for name, pts, max_pts, status in results:
    lines.append(
        f"| {name} | {pts} / {max_pts} | {status} |"
    )

lines.append(
    f"| **Total** | **{total_score} / 10** | |"
)

with open("summary.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")


# 6. Build JSON payload

payload = {
    "student_id": student_id,
    "full_name": full_name,
    "github_user": os.environ.get("GITHUB_ACTOR", "unknown"),
    "repo_url": (
        f"https://github.com/"
        f"{os.environ.get('GITHUB_REPOSITORY', '')}"
    ),
    "commits": commit_count,
    "score": total_score,
    "integrity_hash": os.environ.get("INTEGRITY_HASH", ""),
}

with open("payload.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, indent=4)


# 7. Exit if assignment is not fully completed

if total_score < 10:
    sys.exit(1)
