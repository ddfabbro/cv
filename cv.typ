#set document(title: "Davi Araujo Dal Fabbro", author: "Davi Araujo Dal Fabbro")
#set page(paper: "a4", margin: (x: 46pt, top: 46pt, bottom: 46pt))
#set text(font: "Arial", size: 10.5pt, lang: "en")
#set par(leading: 5.15pt, spacing: 9pt)
#set list(marker: sym.circle.filled, indent: 18pt, body-indent: 11.5pt, spacing: 5.5pt)

#let in-header = state("cv-header", true)
#show heading.where(level: 1): it => block(
  below: 11pt,
  sticky: true,
  text(size: 20pt, weight: "regular", it.body),
)
#show heading.where(level: 2): it => {
  in-header.update(false)
  block(
    above: 16pt,
    below: 10pt,
    sticky: true,
    text(size: 12pt, weight: "bold", it.body),
  )
}
#show heading.where(level: 3): it => block(
  above: 12pt,
  below: 9pt,
  sticky: true,
  text(size: 11pt, weight: "bold", it.body),
)
#show strong: it => context {
  if in-header.get() {
    text(size: 11pt, fill: rgb("#666666"), it)
  } else {
    it
  }
}
#show linebreak: it => it + box(width: 0pt, height: 11.5pt)
#show link: it => underline(text(fill: rgb("#1155cc"), it))
#show raw.where(block: false): set text(font: "Courier New", size: 10.5pt)

$body$
