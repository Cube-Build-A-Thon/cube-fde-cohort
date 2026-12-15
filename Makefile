# Targets assume a Unix-style shell. Windows support (native or WSL) is not decided yet.
.PHONY: check
check:
	python checks/repo_sanity.py
