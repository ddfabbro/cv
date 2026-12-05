# CV

Edit [cv.md](cv.md) to update the CV. Pandoc reads the Markdown and Typst renders the two-page A4 layout using [cv.typ](cv.typ).

## Install on Windows

Install [Pandoc](https://pandoc.org/installing.html#windows) and [Typst](https://github.com/typst/typst#installation) with WinGet.

```powershell
winget install --source winget --exact --id JohnMacFarlane.Pandoc
winget install --source winget --exact --id Typst.Typst
```

Open a new PowerShell window so both commands are on your PATH. The template uses Arial and Courier New.

## Build the PDF

From the repository root, run the following commands after editing the CV.

```powershell
New-Item -ItemType Directory -Force output/pdf | Out-Null
pandoc cv.md --from=commonmark --to=typst --template=cv.typ --pdf-engine=typst --output=output/pdf/davi-a-d-fabbro-cv.pdf
```

Open `output/pdf/davi-a-d-fabbro-cv.pdf`. Git ignores the generated PDF.
