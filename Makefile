# Compila il ricettario. "make" costruisce tutto; "make aiuto" elenca i comandi.
LATEXMK = latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build/make

SORGENTI = main.tex frontespizio.tex prefazione.tex gwedizioni.sty \
           $(wildcard ricette/*/*.tex) $(wildcard Figures/*.pdf)

.PHONY: tutto libro libretto copertina pulisci pulisci-tutto aiuto

tutto: libro libretto copertina
libro: main.pdf
libretto: libretto.pdf
copertina: copertina.pdf

main.pdf: $(SORGENTI)
libretto.pdf: libretto.tex main.pdf
copertina.pdf: copertina.tex frontespizio.tex $(wildcard Figures/*.pdf)

# ausiliari in build/make/ (build/ e' dell'editor), i PDF finiti accanto ai sorgenti
main.pdf libretto.pdf copertina.pdf: %.pdf:
	$(LATEXMK) $*.tex
	cp build/make/$@ $@

pulisci:
	rm -rf build

pulisci-tutto: pulisci
	rm -f main.pdf libretto.pdf copertina.pdf

aiuto:
	@echo "make                 libro, libretto e copertina"
	@echo "make libro           main.pdf, pagine A5"
	@echo "make libretto        libretto.pdf, da stampare su A4"
	@echo "make copertina       copertina.pdf"
	@echo "make pulisci         cancella i file di compilazione"
	@echo "make pulisci-tutto   cancella anche i PDF"
