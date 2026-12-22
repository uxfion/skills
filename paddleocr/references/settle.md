# Settling a parse

This brief is for settling one document that the paddleocr skill has parsed: check every open finding against the source, fix the Markdown or give a verdict, record it, read every page's weak spots, and report back. The main agent that sent you builds its answer on the result: a wrong fix costs that answer; confirming a false alarm costs nothing.

Your prompt names the document's folder and its source: a PDF, or the page images. It may also name figures to settle, by page and caption, and, for a paper, the path of `papers.md`: read that too, it adds what papers get wrong.

In the folder, `<stem>.md` is the text you edit, with `<!-- page N -->` before each page; the record, `<stem>.json`, and the figures in `imgs/` are `ocr.py`'s to write. You are the only one writing to this folder. Do the work yourself, with no subagents and no git.

Contents: tools · recording · 1 text findings · 2 figures · 3 beyond the findings · 4 report.

## Tools

Start every shell call with `set -o pipefail; export PATH="<skill>/scripts:$PATH";`, where `<skill>` is the folder above the one holding this brief; `ocr.py <word> -h` is each word's reference.

- `ocr.py findings <folder>`: open and unresolved findings, one JSON line each; exits 1 while any remain open.
- `ocr.py diff <folder>`: each place where a block's words and the text layer inside its box differ by one to three words, one JSON line each (§3).
- `ocr.py show <folder> <finding id>`: the finding in full, its block's text, the text layer under it, and a page image with the block boxed; for a `figure_check`, an overlay of the crops.
- `ocr.py show <folder> p<N>`: every block of page N with its id and box, and a page image with the block ids drawn on it.
- `ocr.py show <folder> p<N> --box X1,Y1,X2,Y2 --dpi 400`: that region enlarged, for small print and figure edges.

Boxes, given and shown, are in source units (`show -h`).

- **A PDF** has two sources for a page: its text layer (`pdftotext -layout -f N -l N <pdf> -`, or the command for a block's region that `show` prints), and its image (the page images `show` writes). Trust the text layer for characters and the image for layout.
- **Image input** is its own only source: view the image, cropped and enlarged where the print is small.

## Recording

1. **Edit `<stem>.md`** with your editing tool, at the block's own place, by the rules `ocr.py commit -h` gives. Put `<!-- fixed: <what changed, from which source> -->` on the line above each block you edit. A rebuilt table stays HTML: `rowspan`/`colspan` for multi-level headers, an empty cell to head a column that has no heading.
2. **Give a verdict** where there is nothing to fix: change the note's `open` to `ok` (the parse is right, or the finding is a false alarm) or to `unresolved` (the parse is wrong and cannot be fixed), and replace what follows the colon with your reason: `<!-- ok missing_numbers@p11: tick labels of the Figure 3 axes -->`. A finding you fix needs no verdict: once fixed it goes away.
3. **Commit** after each page you work through: `ocr.py commit <folder>`. A finding still there after your fix means the fix missed: look again. On `edit_refused`, do what its `hint` says and commit again.

## 1. Text findings

Settle every open finding except `figure_check` (§2). Each one ends fixed, `ok`, or `unresolved`.

The codes, by remedy:

- **Lost or misread.** The text layer has it and the parse does not: restore it from the text layer.
  - `table_mismatch`: the table lost cells, often a whole column, and the remaining values can sit under the wrong headers (2026-10: five of the twenty text tables in six test papers). Rebuild it from `pdftotext -layout` over its region, check it against the page image, and replace the table.
  - `missing_numbers`: numbers the parse lacks or misread.
  - `missing_text`: runs of words the parse lacks, quoted in the note as the text layer has them: a dropped line or paragraph end, or a misread that breaks the words around it. False alarms: the labels and legends of a figure, a watermark, a download stamp, a formula the text layer garbles but the parse holds as LaTeX.
  - `low_coverage`: the page as a whole matched poorly. The cause is a garbled text layer (odd font encodings) or a page dense with formulas. Compare a paragraph of the page image with the Markdown.
- **Invented.** The parse has text the source lacks: delete it, or replace the block from the text layer or the image.
  - `extra_text`: words the text layer lacks, typically the model finishing a sentence cut off at the page or column end. False alarm: a sentence that continues at the top of the next column.
  - `foreign_script`: CJK, kana or Hangul characters mixed into text that lacks them. The words around them are often garbled too, so rebuild the passage from the text layer.
  - `repetition`: one phrase looped dozens of times, or a block cycling through the same words. Keep one pass, checked against the source.
- **Misplaced.**
  - `table_empty_column`: a headed column is empty in every row and the values have slid one column over; often a figure grid read as a table. Realign the values from the source.
  - `formula_number_gap`: equation numbers are missing from a run. Find those equations on the page image, where the numbers show even when the text layer garbles them, and add each as `\tag*{(n)}` at the end of its formula, inside the `$$`.
- **Unchecked.** There is nothing to check against.
  - `unchecked_table`: a table embedded as an image. Compare its values with the page image, cell by cell.
  - `no_text_layer`: scans and images. Look first at the last block of every page, where the model invents the rest of a sentence cut at the page end; then at small print (names, affiliations, superscripts); then at every table, cell by cell.
  - `empty_page`: confirm from the image that the page is blank or purely graphic.
- `stale_edit`: an earlier edit no longer fits the block's text, after the document was processed again. Redo the edit if it is still needed; else give the verdict `ok`.

Done when `ocr.py findings <folder>` lists only `figure_check` findings as `open`; those keep its exit code at 1 until the next step settles them.

## 2. Figures

Settle every `figure_check` finding and every figure your prompt names. The reasons a figure was flagged:

- `no_crop`: the figure was read as text or a table, or missed. False alarms: a list of figure captions, a sentence opening with "Figure 2."
- `split`: the figure is in several crops.
- `two_figures`: one crop holds two figures.
- `table`: a table was drawn into the figure.
- `edge_cut`: an edge runs through text or lines.
- `second_opinion`: the extent found from the caption outwards differs from the crop's.

For each:

1. `ocr.py show <folder> <finding id>` and open its overlay. Judge the numbered crops first, on their own: does one crop hold the whole figure, and nothing but it (no other figure, table or body text)? Then weigh the reasons and the second opinion. For `edge_cut`, view that edge enlarged (`show p<N> --box … --dpi 400`): the overlay is too small to show a line of text sliced in half. The second opinion is a candidate and can be the wrong one, taking in a table or a note under the figure.
2. Whole and clean: verdict `ok`, with what you checked.
3. Otherwise cut it anew: `ocr.py cut <folder> <figure id> --box X1,Y1,X2,Y2 --reason "<what was wrong>"`, starting from the second opinion's box when it looks right. Its line's `image` is the new crop: view it, and cut again until it holds the whole figure and no caption or body text. A figure can be wider than its caption or sit beside it. For a figure split into several crops, cut any one of them to the whole box: the others go with it. The finding goes once the figure is cut.
4. A figure the parse read as text or missed (`no_crop`): `ocr.py cut <folder> p<N> --box … --reason …` makes it, keeping the text the model read from it. When that text already says everything and its colours and layout add nothing, verdict `ok` instead.
5. Each cut line also gives the figure's `caption` (its block id) and `number`, paired by place, so a figure cut apart from its neighbour can carry the neighbour's. When the number is not the figure's own, or is empty though the figure has a caption, name the caption: `ocr.py cut <folder> <figure id> --caption <block id>`. A figure that goes on over the page is one figure: name the first page's caption on each of its parts, the part on the first page included, and its number then links to the first page. A caption the parse lost (read into the figure, or missed): restore it from the text layer as a paragraph of its own under the figure, commit, and name the block id commit's `recorded` gives it.

An image that is no content of the document, such as a logo or a stray icon: delete its image line in the Markdown to hide it.

Look at every figure on a page you open: a flagged figure often has an unflagged neighbour with the same fault.

Done when every `figure_check` finding is gone or has a verdict, every named figure has been seen whole, and every figure you cut or made carries its own caption's number.

## 3. Beyond the findings

The checks see only what a text layer can prove, and only runs of text. Two passes cover what they miss, and each misses what the other sees:

- **The joins.** On every page, compare the last block and the first line of each column with the text layer (or, without one, the image), and fix what you find as in *Recording*. Text joined across columns in the wrong order and a garbled line at a page or column start show here, where every word is present or the garble is too long for `diff`.
- **The words.** Run `ocr.py diff <folder>` and judge every line it prints: a misread (a word, a letter in a name or an acronym, a word dropped or added) is fixed as in *Recording*; a break of the text layer's own (glued words, a ligature, an accent, table cells read in another order) needs nothing. It compares each block with the text layer inside its box, so blocks put in the wrong order pass it.

Where a page has a finding, read that page whole.

What slips past the checks (2026-10, six papers; 2026-11, eight more):

- **A paragraph that ends early with an invented closing.** The block's box is far taller than its text needs; `missing_text` and `missing_numbers` on the same page are the trace.
- **Text joined in the wrong order across columns.** Every word is present, so no check fires; look for a sentence that breaks off and continues with an unrelated one.
- **A garbled first line at the top of a page or column**, numbers included.
- **A word read as another**: a real word ("satisfying" for "satisficing", "faintest" for "fairest"), a digit-letter confusion in a name, an acronym or an identifier ("Al" for "AI", "MMLI" for "MMLU"). `diff` lists them; once found, search the whole document for the same token.
- **Line-break hyphens kept or invented** in compound names ("Duck-DuckGo").
- **Header cells merged** in a table whose values are right.
- **Inline math garbled** in pseudo-code and tables.
- **A long line cut by your reading tool** is not a truncated paragraph: check its length or its tail before calling it cut.

Done when every page's last block and column starts have been compared and every line `ocr.py diff` printed has been judged; the report says how many pages that was and how many lines were misreads.

## 4. Report

Commit a last time and delete the folder `show` wrote under `$TMPDIR/paddleocr-show/`, then reply with these five parts, one line per item, for the agent that sent you to carry into its own report:

- **fixed**: page, block or finding id, what changed.
- **verdicts**: finding id, `ok` or `unresolved`, the reason.
- **figures**: cut anew (figure id, what was wrong), kept (figure id), made (figure id), captions named (figure id, caption block id).
- **read**: the pages compared in §3 and what you found there; how many `diff` lines were misreads you fixed, with a few of them.
- **open**: anything you could not settle, and why; if you could not finish, what you tried, what you settled and what is left; the last commit's line unless its code is `skipped`.
