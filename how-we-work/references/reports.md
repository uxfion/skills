---
name: reports
description: "Showing results to someone: any page that presents the work (a report, a group-meeting page, a talk, a Word file, a page of questions) and the figures and comparison tables in it. The project's file holds the terms of its field, its display pipeline and its own places. A manuscript belongs to `papers`."
trigger: "Making anything that shows results to someone: a report, a page, slides, a Word file, a page of questions for people outside the project, and the figures in these"
---

# Reports

A page is there to make the matter clear to its reader. One standard holds for all of them: a report the user reads, the page they present at a group meeting, a technical report for a hospital, a talk, a Word file. Where the page's use changes something (spoken over at a meeting, or read alone), the rule says so. A manuscript follows the papers reference, with *What the page claims* and *One voice* from this one. For a figure or a table asked for on its own, *Results are seen at a glance* and *Figures and tables* hold; it stays with what it shows, in the experiment's `preview/` or the report's `figures/`.

Contents: the reader's questions · what stands where · what the page claims · one voice · words · results at a glance · figures and tables · making the page · the folder · handing over, and after.

## The page answers its reader's questions

- **Structure and argument are designed from the reader's questions before anything is written.** For a group meeting they are what the last meetings asked, each answered. For a hospital: why the work is needed, what it does and how, its key techniques, its effect, what follows. Where nobody asked, the sections follow the topics of the work. When the request does not say whom the page is for and how it is used, ask in one line.
- **For a page of some size, or where the angle is open, the outline goes to the chat first,** in a few lines, so that the user corrects its starting point before a page exists.
- **An earlier report is a source of facts, never the outline.**
- **A page stands alone.** Its reader has seen none of the earlier ones: it states the task and shows its input, says what was done, on what data and how the data was selected, and carries its references.
- **Before a group meeting the results are settled first,** and the time left goes to the page. What is not finished is shown for its direction, a plan or an idea included, best with a figure beside it.

## What stands where

The parts in their order. Where you leave one out, have a reason you could give.

| Part | Where | What it holds |
|---|---|---|
| Navigation | a long page | a bar fixed at the top, one short name per section |
| Eyebrow (眉题), title | every page | topic · date · what the page is (组会汇报, 技术报告); the task or the question in one sentence |
| Scope | every page | the data; the model; how the comparison was run; whose readings the judgements are |
| First screen | every page | the result at once: one worked case with input, output and reference side by side, or the conclusion of the whole as one figure; three or four key numbers, each with what it measures. A result the user chose to show stands here |
| Answer table | a page answering questions put to it | a row per question: where it came from (the meeting, its date), the answer in one sentence, its section, its state (done, partly done, on hold) as a coloured chip |
| A section per question or topic | every page | below |
| Next step | every page | what comes next, with a figure of the route |
| Appendix | more than the argument needs | the other tables and cases; where the reader can use them, the scripts behind each figure and table, the experiment folders, the git revision (for a reader outside they stay in the folder's README) |
| References | where literature is cited | |

**Each section is carried by one main figure,** and can be understood from it without the text.

- The conclusion comes first, in the heading or directly below the question, with its number where it has one.
- The figure puts the images that show the effect and the numbers that measure it together, since a conclusion without its effect images does not stand. Its title is its conclusion; one colour stands for one group all through it; each panel says which direction is better; solid is done, dashed is under way or planned.
- The reader is told how to read it and what it shows: on a page spoken over, two short labelled lines, 「怎么看：」 and 「说明什么：」; in a document read alone, the caption.
- A method or a route drawn as a main figure shows each step by a real image where the step has one. A plain flow chart does not show at a glance.
- What a group meeting is to settle closes the section.

## What the page claims

- **A claim is no stronger than its evidence, and its boundary is said once,** short and neutral, where it bears: in the scope line, in a clause of what a figure shows ("one seed, n = 20: the direction only"), in a note under a table; a limit of the work stands beside the step that addresses it. Every true fact stays on the page, an unfavourable result included; a limit repeated through it reads as the page taking itself apart. States are named in neutral words: 已验证 / 部分验证 / 未实现 / 候选. What a result may claim is in the experiments reference.
- **Qualifications do not crowd out the figure.** Subsets, sensitivity analyses and lesser limits go into a fold under the figure they qualify, on a status page for the user too.
- **What was tried is shown as far as it answers the reader's questions.** At a meeting that is every direction since the last one, the failed ones with real images, the reason and the next step, and each decision with the question behind it and the options weighed; where the newest results fall short, the effects shown at earlier meetings are shown again. A document read alone is one finished whole, its design choices each with the reason; the history of attempts stays in the records.
- **Results are shown generously, with good examples.** A picked case is labelled as picked, and randomly drawn cases stand beside it where the page speaks of the average. Each kind of failure the reader should know of has its case.
- **A question for the user goes to them in the chat,** with the page as its evidence: a list of pending decisions at the end of a report goes unanswered. On a page made for going through decisions with them, each stands beside its evidence, with its background, options and recommendation.

## One voice

The presenter is the user, and the page does not set the user and the agent apart: whoever did a part, it is told as one author. How the agent checked its work, a working principle, an instruction of the user's and who decided what stay out. A step that is truly part of the method is told as the method's: a review of frames by eye becomes its quality control. A judgement made by looking is said as what it is (目视检查，未经医生复核). Experiment codes, decision and to-do ids, version labels and paths stand in the appendix, and only for a reader who can use them.

## Words

- **Plain words in an academic tone, and every term of the project's field explained where it first appears,** abbreviations included. The user knows machine learning and is not a specialist of the field; a reader from outside may need more.
- **How much text follows the use.** A page spoken over has few words, in short, clear sentences. A document read alone argues in full, its key techniques explained until they are easy to follow. Either way the argument runs in connected sentences: a page of bullet fragments reads as machine output.
- **Length follows the content,** neither long-winded nor clipped.
- **A quoted English sentence** is copied as it is, its Chinese on the line below.

## Results are seen at a glance

- **What is compared stands in one row:** input, result, reference for one case; the same case and view for several methods; a row per case, the same columns in each, for many cases.
- **One case, or one comparison group, fits one screen,** in a full-width grid. Thumbnails, one image per row, and a strip thousands of pixels wide all fail this. Secondary cases go into a fold, in the same layout.
- **Ours and the newest are marked,** in a figure as in a table. What was not run keeps its place, left empty.
- **Every image says what it is:** observed data, a model's output, a candidate, a human-confirmed reference. An interactive element says whether it shows real data or a prediction.
- **The reference is shown once per group,** overlaid on the input in a panel of its own, the other panels clean. A video carries a reference pane beside it.
- **The cases cover every category of the work,** with many of them at the end of the page. Where cases are judged one by one, each image carries its verdict in green (usable), amber (doubtful) or red (not usable).
- **A video is an mp4.** Where the medium cannot play one or turn a 3D model (Word, PDF), show more stills: several frames, views, cuts.

## Figures and tables

- **Every figure is opened, and a few frames of every video, before its caption is written.**
- **Text drawn into a figure is English** unless the user names Chinese; its script takes `--lang en|zh`. One exception: on a Chinese group-meeting page a schematic (a method overview, a route, a data flow) is drawn in Chinese, a plot of data in English.
- **A figure is drawn at its final size by its script** and not enlarged or resampled later. It has to look clear on the page: 300 dpi is enough for a printed report, and 600 throughout makes a Word file very large. Raster figures are PNG.
- **A flow chart runs left to right,** since a vertical one does not fit a screen. The figure alone should tell the logic behind it.
- **A comparison table** follows the common block's rule, with ranks per column; a reference row (the raw input, an upper bound) says so in its own first cell. On a page it is drawn as in a paper, three horizontal rules and no vertical lines or fill, the methods under the names their papers use and ours set apart.

## Making the page

**The text and the page are written by hand,** since they are the writer's own analysis; a script never outputs an HTML page. Scripts do what may have to be redone: figures, tables, numbers. They sit beside the page, run under uv and write their numbers to a file next to them, so that every number can be followed to a script and its output. A Word or PowerPoint file is built by a script from text written by hand.

**An HTML page** uses Tailwind from its CDN, and Mermaid from its CDN for the diagrams it draws reliably (structure, flow, sequence). `~/.agents/skills/how-we-work/assets/report-example.html` shows one way a group-meeting page has gone, with a style block that works: an example, not a mould.

- The background is white, always. No font family is set, only sizes and line heights: a named font missing on the reader's machine falls back to one that is hard to read.
- The look is that of a printable academic page, not of a slide deck or a product page: one restrained accent colour (deep teal or steel blue) for headings, rules and boxes, thin light-grey lines, space; the content some 1150 to 1440 px wide, body text 16 to 17 px, a main figure at full width. Callout boxes keep one meaning per colour: blue the answer, green how to read a figure, teal what is to be settled, amber a caution, red a warning. A grid image opens its full-size file on click, and a key region has enlarged crops beside it.
- Two faults seen to break a page; judge them against what the tools do now. A class named like a Tailwind utility (`.grid{@apply grid …}`; `.flex`, `.table`, `.hidden`, `.block`, `.container` too) makes the CDN compiler drop the whole style block. Mermaid needs quotes round node text with punctuation (`A["…"]`), writes a dotted edge's label `-.->|"…"|`, and fails on a semicolon in a sequence message.

**Other media.**

- A page that leaves the user's machine, or is shown in a talk, has to work where it is opened: it may carry its libraries as local copies. A long one shown in a talk may turn by screens.
- A Word or PowerPoint file is checked in the application its readers will open it with, which their machine already has.
- Questions for people outside (a supervisor, a clinician, a data provider) go on one page with pictures: an overview (the question, whom it is for, what it decides), then for each why it is asked, what each answer would change, the evidence images, and answers to choose from. Which questions are worth an expert's time is in the experiments reference. The page goes out through the user.

## The folder

A report lives at `reports/<YYYYMMDD>/<task>/`, opens from there with nothing from outside but the CDN, and reaches the user as an address their browser opens (from WSL: `file://wsl.localhost/<distribution>/<path>`), not an archive.

- Every image and video it shows is copied into its own `figures/`, grouped by task or case and linked relatively, with a README saying which path or script each came from. In git: the page, the scripts, small manifests.
- What is derived from a page lives in the same folder, with its build script. A converted file (Word, a talk page) keeps the page's order and argument, its captions and stills adapted to the medium; a page for another reader is written anew from the same results.
- A summary over a stretch of time is `reports/<the date it is written>/meeting-summary/`. It states its period and uses its own copies of the figures; the dates of the work come from the records.
- `reports/README.md` has a row per report: date, task, the question it answers, the core conclusion, the path. An index page over several reports shows for each the question, the finding, one or two typical images and a link.

## Handing over, and after

**Before handing over** comes the second round the block asks for: read the source through once, for tone as well as content, and check the page with the lightest thing that can show the fault: a search or a parse finds a missing file, an anchor with no target, a class that applies its own name, a row short of cells. Render once, at the very end and where a browser is already on the machine, only what the eye alone can judge: a new layout, a diagram, a scripted control. Say whether it was rendered. Nothing is installed for this. Whether the page looks good is the user's judgement.

**A page the user has seen is a snapshot.** What is wrong or new decides:

- **New findings** go into a new report; a page reworked as a whole is a new file beside the old one. A page they are still presenting from and want extended gets dated sections at its end, and what is there stays.
- **A section they want changed** opens with the date and the reason, and the old content goes into a fold.
- **A statement that never held** stays as written and is marked, in the fold where its section was corrected: a red box says that it is wrong and leads to the correction, and a box at the top of the page lists the corrections. A new page that corrects an old one says what it corrects. Everywhere else the false statement is taken out (the records reference, *Keeping records true*).
- **A page that a later one overtakes** gets a dated line at its top naming that page.
