# CV

Edit [cv.md](cv.md) to update the CV. Pandoc reads the Markdown and Typst renders the two-page A4 layout using [cv.typ](cv.typ).

## Requirements

Install [Pandoc](https://pandoc.org/installing.html) and the [Typst CLI](https://github.com/typst/typst#installation) for your platform. Check that `pandoc --version` and `typst --version` run from your terminal. For the reference typography, make Arial and Courier New available to Typst.

## Build the PDF

Run this command from the repository root.

```text
pandoc cv.md --from=commonmark --to=typst --template=cv.typ --pdf-engine=typst --output=output/pdf/davi-a-d-fabbro-cv.pdf
```

Open `output/pdf/davi-a-d-fabbro-cv.pdf`. Git ignores the generated PDF.
