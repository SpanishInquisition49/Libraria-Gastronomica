# Libraria Gastronomica

*Per palati sopraffini.* Un piccolo ricettario per cucinare sotto la brace ed in
padella, per sette commensali, edito da G.W. Edizioni.

Il libro è in formato A5, in stile antico, composto in LaTeX con il pacchetto
[`cuisine`](https://ctan.org/pkg/cuisine).

## Compilazione

Serve una distribuzione TeX Live con `pdflatex` e, fra gli altri, i pacchetti
`cuisine`, `imfellEnglish`, `ebgaramond`, `pgfornament`, `lettrine` e `pdfpages`.

```sh
pdflatex main.tex       # il libro, una pagina A5 per foglio
pdflatex main.tex       # seconda passata, per la tavola e le cornici
pdflatex libretto.tex   # la versione da stampare, su fogli A4
```

## Stampa e rilegatura

1. Stampare `libretto.pdf` fronte/retro, capovolgendo sul **lato corto**, al
   **100%** (senza "adatta alla pagina").
2. Tenere i fogli nell'ordine di uscita, piegarli insieme a metà.
3. Cucire o pinzare sulla piega.

## Struttura

| Percorso | Contenuto |
|---|---|
| `main.tex` | ordine delle sezioni e delle ricette |
| `frontespizio.tex` | titolo, sottotitolo, edizione e anno |
| `prefazione.tex` | la *Praefatio* |
| `ricette/` | una cartella per sezione, un file per ricetta |
| `gwedizioni.sty` | tutto lo stile editoriale |
| `libretto.tex` | disposizione delle pagine per la stampa |
| `Figures/` | marchio della casa editrice |
| `gwfell-*`, `fonts/` | carattere con cifre leggibili, e lo script che lo genera |

## Modificare il libro

**Nuova ricetta.** Creare il file nella cartella della sezione, numerato secondo
la posizione (`001-`, `002-`, …, da capo in ogni sezione), e aggiungere il
relativo `\input` in `main.tex`:

```latex
\begin{recipe}{Titolo}{Per sette commensali}{Preparazione 10 min}

\ingredient[200]{g}{ingrediente}

\freeform
\procedimento
\lettrine{M}{escolate} ogni cosa con cura.

\end{recipe}
```

**Nuova edizione.** Cambiare `\edizione` e `\annodistampa` in `frontespizio.tex`.

**Numero di pagine.** Deve restare un multiplo di 4, e `signature` in
`libretto.tex` deve essere uguale al totale (ora 16).

**Carattere.** IM Fell English, con le sole cifre prese da EB Garamond. Per
rigenerare i file `gwfell-*`: `python3 -I fonts/genera-font.py`.

## Licenza

Testi, stile e script sono distribuiti con licenza
[Creative Commons Attribuzione - Non commerciale - Condividi allo stesso modo
4.0](LICENSE) (CC BY-NC-SA 4.0), attribuzione a *G.W. Edizioni*. L'uso
commerciale non è consentito.

Fanno eccezione:

- il marchio e il ritratto di G.W. Edizioni in `Figures/`, **tutti i diritti
  riservati**;
- i file `gwfell-*`, derivati dalle metriche di IM Fell English ed EB Garamond,
  che seguono la [SIL Open Font License](https://openfontlicense.org).
