.PHONY: all paper check
all: paper check

paper:
	latexmk -pdf -halt-on-error -interaction=nonstopmode main.tex
	cp main.pdf Sigmoid-Verification.pdf

check:
	python3 checks/identities.py
