# CV

Edit [cv.md](cv.md) to update the CV. The PDF build uses the two-page A4 layout of the reference CV, with Arial typography, indented bullets, and clickable links.

## Build the PDF

On Windows, open PowerShell in this repository. You need `uv` on your PATH and the standard Windows Arial fonts. The first build may download Python and the pinned dependencies.

```powershell
uv run --script build_cv.py
```

Open `output/pdf/davi-a-d-fabbro-cv.pdf`. Run the same command after each edit. The PDF is generated locally and ignored by Git. The reference PDF is only a design sample and is not required for the build.
