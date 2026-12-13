PY ?= python
ARGS ?=

.PHONY: install test test-fast targets docker eval table clean

install:
	$(PY) -m pip install -e .

test:            ## MutaGen's own tests (includes slow end-to-end tests, ~1-2 min)
	$(PY) -m pytest tests -q

test-fast:
	$(PY) -m pytest tests -q -m "not slow"

targets:         ## clone the evaluation libraries at their pinned commits
	$(PY) scripts/fetch_targets.py

docker:          ## build the sandbox image (needs targets for test dependencies)
	docker build -t mutagen-sandbox:latest -f docker/Dockerfile .

eval: targets    ## the whole evaluation, from one command; needs an LLM key for suites 2-4
	$(PY) -m mutagen eval --targets targets.toml --root targets $(ARGS)

table:
	$(PY) -m mutagen table

clean:
	rm -rf .mutagen results
