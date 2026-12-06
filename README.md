# CV

Edit [cv.md](cv.md) to update the CV. Pandoc reads the Markdown and Typst renders the two-page A4 layout using [cv.typ](cv.typ).

## Requirements

Install [Pandoc](https://pandoc.org/installing.html) and the [Typst CLI](https://github.com/typst/typst#installation) for your platform. Check that `pandoc --version` and `typst --version` run from your terminal. For the reference typography, make Arial and Courier New available to Typst.

## Build the PDF

Run this command from the repository root.

```text
pandoc cv.md --from=commonmark --to=typst --template=cv.typ --pdf-engine=typst --output=output/pdf/davi-cv.pdf
```

Open `output/pdf/davi-cv.pdf`. Git ignores the generated PDF.

## Website publishing

The [GitHub Actions workflow](.github/workflows/build-cv.yml) runs when `cv.md` or `cv.typ` changes on `main`. You can also run it manually from the Actions tab. It builds the PDF and commits it to [the website repository](https://github.com/ddfabbro/ddfabbro.github.io/blob/master/assets/davi-cv.pdf) when the file changes. GitHub Pages publishes that commit from `master`.

The workflow uses the `CV_SITE_DEPLOY_KEY` Actions secret. Its public key is registered as a write-enabled deploy key on `ddfabbro/ddfabbro.github.io`.
