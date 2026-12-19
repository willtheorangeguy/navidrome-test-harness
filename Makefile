.PHONY: up seed test logs down reset verify
up seed test logs down reset verify:
	python harness.py $@
