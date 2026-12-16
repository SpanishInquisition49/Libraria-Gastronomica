# Libraria Gastronomica

*Per palati sopraffini.* Un piccolo ricettario per cucinare sotto la brace ed in
padella, per sette commensali, edito da G.W. Edizioni.

Il libro è in formato A5, in stile antico, composto in LaTeX con il pacchetto
[`cuisine`](https://ctan.org/pkg/cuisine).

## Compilazione

Serve una distribuzione TeX Live con `pdflatex` e, fra gli altri, i pacchetti
`cuisine`, `imfellEnglish`, `ebgaramond`, `pgfornament`, `lettrine` e `pdfpages`.

```sh
make             # libro, libretto e copertina
make libro       # solo main.pdf
make pulisci     # cancella i file di compilazione
```

`make aiuto` elenca tutti i comandi. Serve `latexmk`.

## Stampa e rilegatura

1. Stampare `libretto.pdf` fronte/retro, capovolgendo sul **lato corto**, al
   **100%** (senza "adatta alla pagina").
2. Tenere i fogli nell'ordine di uscita, piegarli insieme a metà.
3. Cucire o pinzare sulla piega.

La copertina (`copertina.pdf`) è un foglio A4 a sé: stamparla su cartoncino, su
una sola facciata, piegarla a metà attorno al libretto e cucire insieme.

## Struttura

| Percorso | Contenuto |
|---|---|
| `Makefile` | comandi di compilazione |
| `main.tex` | ordine delle sezioni e delle ricette |
| `frontespizio.tex` | titolo, sottotitolo, edizione e anno |
| `prefazione.tex` | la *Praefatio* |
| `ricette/` | una cartella per sezione, un file per ricetta |
| `gwedizioni.sty` | tutto lo stile editoriale |
| `libretto.tex` | disposizione delle pagine per la stampa |
| `copertina.tex` | prima e quarta di copertina |
| `Figures/` | marchio della casa editrice |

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

**Caratteri.** IM Fell English per il testo, EB Garamond per i numeri. Quantità,
pagine e tavola sono automatiche; nel testo delle ricette i numeri vanno scritti
`\cifre{45}`.

## Licenza

Testi, stile e script sono distribuiti con licenza
[Creative Commons Attribuzione - Non commerciale - Condividi allo stesso modo
4.0](LICENSE) (CC BY-NC-SA 4.0), attribuzione a *G.W. Edizioni*. L'uso
commerciale non è consentito.

Fanno eccezione:

- il marchio e il ritratto di G.W. Edizioni in `Figures/`, **tutti i diritti
  riservati**.
