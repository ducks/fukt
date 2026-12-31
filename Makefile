.PHONY: help setup format lint test operations-check check build clean release-check release probe transfer package
help:
	@echo 'operations-check (routine offline checks without archived trials)'
	@echo 'setup (check tools), format (regenerate views), lint, test, check, transfer (offline replay), package (portable handoff), probe (siblings), build, clean, release-check, release (local only)'
setup:
	@python3 -c "import sys; sys.exit(sys.version_info < (3, 11))"
	@git --version
format:
	python3 research/audit.py format
lint:
	python3 research/audit.py lint
test:
	python3 research/audit.py test
operations-check: setup lint test
	sha256sum --quiet -c evidence/m2/frozen.sha256
	sha256sum --quiet -c evidence/m2/returns.sha256
	sha256sum --quiet -c evidence/transfer/design.sha256
	sha256sum --quiet -c evidence/transfer/observations.sha256
	sha256sum --quiet -c research/operations/SHA256SUMS
check: operations-check transfer
transfer:
	sha256sum --quiet -c evidence/transfer/design.sha256
	sha256sum --quiet -c evidence/transfer/observations.sha256
	python3 experiments/transfer/replay.py
package: transfer
	@test ! -L build && test ! -L build/cost-coverage.tar.gz
	mkdir -p build
	tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner --mode=u+rwX,go+rX,go-w -czf build/cost-coverage.tar.gz -C packages $(addprefix cost-coverage/,HANDOFF.md README.md SHA256SUMS checkpoint.patch evidence/base.log evidence/checkpoint.log source.tar.gz zero.patch)
	sha256sum build/cost-coverage.tar.gz
probe:
	python3 experiments/probe.py
build: lint package
	python3 research/audit.py build
clean:
	@test ! -L build
	@python3 -c 'from pathlib import Path; Path("build/inventory.json").unlink(missing_ok=True); Path("build/cost-coverage.tar.gz").unlink(missing_ok=True)'
release-check: check build
	@test -s LICENSE && test -s FINDINGS-AND-NEXT-STEPS.md
	@python3 -c 'import json, pathlib; p=pathlib.Path; data=json.loads(p("build/inventory.json").read_text()); assert len(data)==4 and all(data[p(f).stem]==json.loads(p(f).read_text()) for f in ("inventory/projects.json","inventory/capabilities.json","inventory/interfaces.json","research/sources.json"))'
release: release-check
	@python3 -c 'from hashlib import sha256; print(sha256(open("build/inventory.json","rb").read()).hexdigest(), " build/inventory.json")'
