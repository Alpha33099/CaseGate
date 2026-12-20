# CaseGate

Catch new filename collisions before someone clones your project on a case-insensitive disk. Adopt the check on a legacy repository without blocking unrelated changes.

## Try it

From the repository root with Git 2.40+ and Python 3.9+, run the following after staging changes.

    python3 casegate.py --base HEAD

For a full scan omit the base. For a branch comparison use the merge base with the target branch. The included GitHub Actions workflow checks the proposed merge against the pull request base on Ubuntu. Run the tests with `python3 -m unittest`.

## Example

Suppose HEAD already tracks Foo and foo. Staging FOO returns the following JSON and exit code 1.

    [{"paths":["FOO","Foo","foo"],"introduced":["FOO"]}]

The original pair alone passes with --base HEAD. A fresh pair reports both spellings. Rename or consolidate conflicting paths, stage the change and rerun. Exit 0 means no flagged groups and 2 means an execution or usage error.

## Scope

Reads Git metadata only. Checks files and directory prefixes using Unicode case folding and NFC normalization. This heuristic can over-report and does not model every filesystem rule. Untracked files, unstaged edits and submodule contents are outside the scan. Use a resolved index. No automatic renames.

## Motivation

Clone reports in [formal-papers](https://github.com/google-deepmind/formal-papers/issues/1) and [aprender](https://github.com/paiml/aprender/issues/1038) illustrate the problem. [action-case-checker](https://github.com/credfeto/action-case-checker) also detects case differences. CaseGate focuses on local staged changes and incremental adoption.
