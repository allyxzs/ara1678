.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1678 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1678 demo
grafico:
	./bin/ara1678 grafico assets/grafico.svg
serve:
	./bin/ara1678 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1678 grafico .grafico-check.svg
	diff assets/grafico.svg .grafico-check.svg
	rm -f .grafico-check.svg
	./bin/ara1678 demo > /dev/null
	./bin/ara1678 analyze exemplo/items.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
