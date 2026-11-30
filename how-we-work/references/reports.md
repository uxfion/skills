---
name: reports
description: "Showing results to someone: any page that presents the work (a report, a group-meeting page, a talk, a Word file, a page of questions) and the figures and comparison tables in it. The project's file holds the terms of its field, its display pipeline and its own places. A manuscript belongs to `papers`."
trigger: "before making anything that shows results to someone: a report; a Word file, slides or a talk page for people outside the project; a page of questions for them; and the figures in these."
---

# Reports

Every page that shows the work is held to one standard, whoever reads it: a report the user reads, the page the user presents at a group meeting, a technical report for a hospital, a talk, a Word file. All of them are presentation, with one aim: the matter made clear, put in order and shown well. The standard is the default. Where a page's use (spoken over at a meeting, or sent to be read alone) changes something, the rule says so where it stands: how much text and how a figure is explained, how much of the history of the work is shown, which parts of the frame a page has, the medium. A manuscript follows the papers reference of this skill, with *What the page claims*, *One voice* and *Words* from this one; its structure and its figures are the manuscript's own.

## The page answers its reader's questions

Before writing, design the structure and the line of argument from the questions this page answers for its reader. The questions are the reader's own. For a group meeting they are what the last meetings asked, each answered, so that the page discusses particular questions and not the work in general. For a hospital they are why the work is needed, what it does and how, its key techniques, its effect and what follows. Where nobody asked, the sections follow the topics of the work. When the request does not say whom the page is for and how it will be used (presented at a meeting, sent to be read alone, printed), ask in one line before starting; most requests say it (组会, 发给医院, a Word file).

An earlier report is a source of facts, never the outline, as the common block says of any old document: a page that copies an earlier one's shape comes out without a clear line of its own. Before writing, the outline can be put in the chat in a few lines, so that the user corrects its starting point before a page exists.

A page stands alone: the reader sees this page and none of the earlier ones, so it tells the whole. It states the task and shows its input, says what was done and on what data and how the data was selected, explains its terms and its key techniques until a reader meeting them for the first time follows, and carries its references.

Before a group meeting the results are settled first, and the time left goes to the page. What is not finished by then is shown for its direction: an effect or an improvement that points somewhere, a plan or an idea, best with a main figure beside it.

## The first screen shows the whole

Before the first section the reader sees what the work is and where it stands: the task in one sentence, and the result at once. The result is one worked case from the input to the output and its reference, the input, the method and the output side by side, or the conclusion of the whole as one figure; three or four key numbers may stand beside it, each with a line saying what it measures. A result chosen as the one to show stands at the front. A page answering questions someone put to it (a meeting's) follows with its answer table: one row per question, with where the question came from (the meeting and its date), the answer in one sentence, its section, and its state (done, partly done, on hold) as a coloured chip.

## Each section is carried by its main figure

Each question, or each topic, has one main figure. A section goes:

1. The heading states the section's conclusion, with its number where it has one, or asks its question with the conclusion directly below.
2. The answer, in a sentence or two.
3. The main figure: the section can be understood from it without the text.
4. Under it, how to read it (the panels, the colours, the marks) and what it shows (the conclusion, and how far it reaches). On a page spoken over at a meeting these are two short labelled lines, 「怎么看：」 and 「说明什么：」; in a document read alone, the figure's caption says both. A figure without them leaves the reader not knowing what it means.
5. The supporting figures and tables, numbered. Detail the argument does not need goes into a fold or the appendix.
6. What the group meeting is to settle, where the page is presented at one, closes the section.

A main figure carries its conclusion as its title. It puts the images that show the effect and the numbers that measure it into one figure: a conclusion stated without its effect images does not stand. One colour stands for one group all through it; a reference is marked as a reference and is not ranked; each panel says which direction is better. States are drawn in: solid for what is done or evaluated, dashed for what is under way or planned. A method or a route drawn as a main figure shows each step by a real image where the step has one, with the steps the section is about set off by a tint, since a plain flow chart does not show at a glance what a main figure does.

## The frame

These are the parts of a page, in their order; a page has them by default, each where its second column says. Where you leave one out, have a reason you could give.

| Part | Where | What it holds |
|---|---|---|
| Navigation | A long page | A bar fixed at the top with one short name per section |
| Eyebrow (眉题), title | Every page | Topic · date · what the page is (组会汇报, 技术报告); the task or the question in one sentence |
| Scope | Every page | The data, and whether it also served to choose the method; the model; how the comparison was run; whose readings the judgements are. In a line or on the key-number cards; on a meeting page also how the page reads ("each section gives its answer first, then the main figure and the numbers") |
| First screen | Every page | The result at once (*The first screen shows the whole*) |
| Answer table | A page answering questions someone put to it, as a meeting's | One row per question (*The first screen shows the whole*) |
| One section per question | Every page | A small label above the heading names it (§1 · Q1, or the topic); then as *Each section is carried by its main figure* says |
| Next step | Every page | What comes next, with a figure of the route |
| Appendix | More than the argument needs | The other tables and cases; the longer account, as a second page in the same folder, where one is wanted |
| References, files | References where cited; files where the reader can use them | The literature cited; the scripts behind each figure and table, the experiment folders, the git revision |

## What the page claims

- **A claim is worded no more strongly than its evidence, and its boundary is said once, short and neutral, where it bears:** the scope line for the page as a whole, a clause in what a figure shows ("one seed, n = 20: the direction only"), a note under a table, and the limits of the work, checked against the scope in `docs/goal.md` and this work's own, each beside the step that addresses it. A conclusion carries its state; a starting vocabulary, to extend where a case needs another word: 已验证 / 部分验证 / 未实现 / 候选. Verdict words are neutral (良好 / 待复核). Every true fact stays on the page, placed and worded as part of the work; a boundary repeated through a page reads as the page taking itself apart.
- **What was tried is shown as far as it answers the reader's questions.** At a meeting that is every direction tried since the last one, the failed ones with real images, the reason and the next step, and each decision with the question it answered and the options weighed; where the newest results fall short, the effects shown at earlier meetings are shown again. In a document sent to be read alone it is the settled work, its design choices each with the reason, and the history of attempts stays in the project's records: the document is one finished whole, not a pile of experiments and attempts.
- **Results are shown generously, with good examples:** more figures do no harm, the effect has to be seen, and the examples are well chosen. A picked case is labelled as picked; where the page speaks of the average, randomly drawn cases stand beside the picked ones. What picked cases may be taken to show is in the experiments reference of this skill (*What a result may claim*). Among the cases shown, each kind of failure the reader should know of has its case.
- **A question for the user goes to the user in the chat,** with the page as its evidence, the way the common block describes. A list of pending decisions at the end of a report goes unanswered.

## One voice

The page presents the work as the user's: the presenter is the user, and the page does not set the user and the agent apart. Whoever did a part (a script, the agent, the user) is told as one author. The working process stays out of the argument: how the agent checked its work, a working principle, an instruction of the user's, who decided what. A step that is truly part of the method stays, told as the method's step. An example: a section on how the agent reviewed frames by eye is retold as the method's quality control, describing what the method checks, and its figure stays. A judgement made by looking is said as what it is (目视检查，未经医生复核), not as an expert's reading. Experiment codes, decision and to-do ids (D47, B7), version labels and file paths stand in the files part of the appendix, where the reader can use them.

## Words

- **Plain words, and every term of the project's field explained where it first appears,** all through the page, an abbreviation included; the tone is academic and the language plain. The user knows machine learning and is not a specialist of the project's field, so machine-learning basics need no explaining and the field's terms do. Which field that is belongs to the project's own text; a reader from outside may need more.
- **How much text follows the page's use.** A page the user speaks over at a meeting has few words: the main points in short, clear sentences, since nobody reads long passages while a talk goes on. A document sent to be read alone argues in full, its key techniques explained until they are easy to follow. Either way the words argue in connected sentences; tables and short labelled lines carry comparisons and lists. A page of bullet fragments reads as machine output: bullets and numbering are used where they are needed and kept out of an argument.
- **Length follows the content:** neither long-winded nor clipped, built around the key points; a page count mentioned on the way is a scale, as the common block says of any loosely given number.
- **A quoted English sentence** is copied as it is, with its Chinese on the line below.

## Results are seen at a glance

Where an effect is shown, it is seen at a glance: what is compared stands together, not in separate blocks. What must hold:

- **What is compared sits in one row.** For one case: input, result, reference, in that order. For methods: the same case and the same view, side by side. For many cases: one row per case, the same columns in every row.
- **One case, or one comparison group, fits one screen**. Use a full-width grid. Three layouts fail this: thumbnails (nobody clicks into them), one image per row so that a case takes several screens, and a single strip thousands of pixels wide. Secondary cases go into a fold, in the same layout.
- **Ours and the newest are marked,** in a figure as in a table: the reader tells at a glance which methods are ours, and which of our versions is the newest. What was not run keeps its row, column or panel, left empty: a row left out reads as a bad result.
- **Every image says what kind of thing it is:** observed data, a model's output, a candidate, a human-confirmed reference. The kinds keep separate labels, and an interactive element says whether it shows real data or a prediction.
- **The reference is shown, once per group.** A result without its reference cannot be judged, and a reference drawn over every image hides the images. So: one panel per group with the reference overlaid on the input, the other panels clean. A video carries a reference pane beside it.
- **The cases shown cover every category** the work covers, with many cases at the end of the page.
- **Where cases are judged one by one** (is this output usable?), each case image carries its verdict, coloured green (usable), amber (doubtful) or red (not usable), and the group's conclusion stands in its last cell.
- **A video is shown as mp4,** which plays in the page and on the user's machine. Where the medium cannot play video or turn a 3D model (Word, PDF), show more stills: several frames, several views, several cuts.

## Figures

- **Every figure is looked at before its caption is written.** Open each figure you place, sample a few frames of each video, and write down what you see before saying what the figure shows or giving a verdict: without looking, nobody knows whether it is right.
- **Text inside a figure is English by default** (the common block's rule): its script takes the language option, and a page gets Chinese figures when the user names Chinese for it. Inside means drawn into the image: axes, legends, annotations, labels. The caption and the text around the figure are in the page's language. More specific than the block: on a group-meeting page in Chinese, a schematic (a method overview, a technical route, a data flow) is drawn in Chinese and a plot of data in English, unless the user says otherwise.
- **A figure is drawn at its final size and print resolution by the script that draws it,** and stays as drawn, with no enlarging or resampling later in the document tool. The measure is that it looks clear on the page, not that nothing is lost. Every figure at 600 dpi makes a Word file very large; 300 dpi is enough for a printed report. That gives the scale, and the measure decides.
- **Raster figures on a page or in a Word file are saved as PNG,** since JPG is compressed. The figure format of a manuscript is the manuscript's own matter.
- **A flow chart runs left to right,** since a vertical one does not fit a page and cannot be seen whole. The user's test for any schematic or flow chart is that the figure alone tells the logic and the principle behind it.

## Comparison tables

The rule for a table that compares methods or runs by numbers is in the common block, and holds in the chat as in a file. This section is its form.

- The header of each numeric column carries its direction: ↑ higher is better, ↓ lower is better.
- Ranks are per column, among the ranked rows: ¹ is the best in that column's direction, and the cell ranked ¹ is also bold.
- A reference row (the raw input, an upper bound) says in its first cell that it is a reference, and carries neither rank nor bold.
- On a page, a table is drawn as in a paper, with three horizontal rules (top, under the header, bottom) and no vertical lines or fill: the methods carry the names their papers use, and ours stand apart from the compared ones (*Results are seen at a glance*).

An example:

| Method | PSNR ↑ | LPIPS ↓ | Dice ↑ |
|---|---|---|---|
| Input (reference, not ranked) | 24.10 | 0.310 | 0.712 |
| Method A | 27.32³ | 0.214² | 0.846³ |
| Method B | 28.05² | 0.221³ | **0.871¹** |
| Ours | **28.91¹** | **0.187¹** | 0.866² |

What a result may claim, a result on a small sample included, is in the experiments reference of this skill.

## Text by hand, scripts for what is redone

The text and the page are written by hand. Scripts do only what may have to be redone: cutting and assembling figures, building tables, computing numbers. They sit beside the page, run under uv, and write their numbers to a file next to them. An HTML page itself is never the output of a script (a Word or PowerPoint file is built by a script from text written by hand and kept beside it). The reason: the text is the writer's own analysis and synthesis, which does not repeat.

Every number on a page can be followed to a script and its output file, and the page says which.

## Making the page

The user's standing choices for an HTML page:

- **Tailwind and Mermaid from a CDN.** Mermaid draws the diagrams it renders reliably: structure diagrams, flow charts, sequence diagrams. Layout and style come from Tailwind (`https://cdn.tailwindcss.com`), with a few semantic classes of your own defined by `@apply` inside `<style type="text/tailwindcss">`, as in the example below.
- **Set no font family of your own** (no `font-family`, no `font:` shorthand); set sizes and line heights only. A named font that is missing on the reader's machine falls back to one that is hard to read; the default font is the one wanted.

### The look

The look is described here in words, so that it need not be pointed out again. One thing in it is the user's rule: the background is white, always. The rest describes the pages the user named as the look they want; its numbers are measurements of those pages and give the scale, not targets.

It is a printable academic technical page, not a slide deck and not a product page. One restrained accent colour (a deep teal or steel blue) marks headings, rules and boxes; the rest is thin light-grey lines and space. The content is about 1150 to 1440 px wide, paragraphs at most about 1240 px, body text 16 to 17 px with line height 1.7 to 1.8; a main figure takes the full width. The label above each heading is small and in the accent colour; states are small coloured chips. Callout boxes, tinted with a coloured bar on the left, keep one meaning per colour: blue the answer, green how to read a figure, teal what is to be settled, amber a caution, red a warning. A grid image opens its full-size file on click, and a key region has a pair of enlarged crops beside it. Folds and controls may disappear in print; the conclusions and the figures remain.

### One section, complete

An example: the head of a group-meeting page with its style block, the answer table, and one section. That is one way such a page has gone, not a mould. The style block was rendered on 2026-11-30 with the build the CDN served that day.

```html
<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>组会汇报 · 铸件气孔分割 · 2026-11-10</title>
<script src="https://cdn.tailwindcss.com"></script>
<style type="text/tailwindcss">
  @layer base {
    h1 { @apply mt-2 text-3xl font-semibold leading-snug; }
    h2 { @apply mt-1 border-b border-gray-200 pb-2 text-2xl font-semibold; }
    p  { @apply my-3; }
    table { @apply my-4 w-full border-collapse border-y-2 border-gray-800 text-left; }
    th, td { @apply px-3 py-2 align-top; }
    th { @apply border-b border-gray-800 font-semibold; }
  }
  @layer components {
    .topbar  { @apply sticky top-0 flex gap-5 border-b border-gray-200 bg-white py-2 text-sm; }
    .eyebrow { @apply mt-6 text-sm font-semibold text-teal-700; }
    .scope   { @apply text-sm text-gray-600; }
    .kicker  { @apply mt-12 text-sm font-semibold text-teal-700; }
    .answer  { @apply my-4 border-l-4 border-sky-600 bg-sky-50 px-4 py-2; }
    .howto   { @apply my-4 border-l-4 border-green-600 bg-green-50 px-4 py-2 text-sm; }
    .settle  { @apply my-4 border-l-4 border-teal-600 bg-teal-50 px-4 py-2; }
    .chip    { @apply rounded px-2 py-0.5 text-xs; }
    .s-done  { @apply bg-green-100 text-green-800; }
    .s-wait  { @apply bg-gray-100 text-gray-600; }
  }
</style>
</head>
<body class="mx-auto max-w-screen-xl bg-white px-6 pb-8 text-base leading-7 text-gray-900">

<nav class="topbar"><b>组会 · 11-10</b><a href="#q1">漏分</a><a href="#q2">换相机</a><a href="#next">下一步</a></nav>
<p class="eyebrow">组会汇报 · 铸件气孔分割 · 2026 年 11 月 10 日</p>
<h1>从铸件表面照片里分出气孔，1 mm 以下的也不漏</h1>
<p class="scope">14 例照片来自同一台相机，其中 6 例也用于挑选损失权重；对照人工标注逐例目视检查，未经质检员复核。
  每节先给答案，再给主图和数字。</p>

<p class="kicker">回答一览</p>
<table>
  <tr><th>问题（哪次会）</th><th>一句话答案</th><th>节</th><th>状态</th></tr>
  <tr><td>Q1 小气孔为什么总被漏掉？（10-27）</td><td>Dice 损失对小目标不敏感；加上边界损失，漏分从 5 例降到 2 例</td>
      <td><a href="#q1">§1</a></td><td><span class="chip s-done">做到</span></td></tr>
  <tr><td>Q2 换一台相机还行吗？（10-27）</td><td>还没有第二台相机的数据</td>
      <td><a href="#q2">§2</a></td><td><span class="chip s-wait">等数据</span></td></tr>
</table>

<p class="kicker" id="q1">§1 · Q1 小气孔为什么总被漏掉？</p>
<h2>换成边界损失后，漏分从 5 例降到 2 例</h2>
<div class="answer"><b>答案：</b>漏分来自损失函数，不是数据量。只用 Dice 损失时，漏掉一个小气孔几乎不扣分；
  加上边界损失、其余设置不变，漏分少了 3 例。剩下的 2 例，气孔都小于 1 mm。</div>
<figure><img src="figures/q1_main.png" alt="Q1: four cases as input, old output, new output, reference; missed pores per loss"></figure>
<div class="howto"><b>怎么看：</b>左边每行一例：原图、只用 Dice、加边界损失、人工标注（叠在原图上），红圈是小气孔；
  右边是 14 例里漏分的例数。<br><b>说明什么：</b>新损失补上了 3 例漏分；14 例中 6 例参与了调权重，换相机后是否成立还要检验。</div>
<table>
  <caption>表 1-1 · 两种损失在 14 例上的结果（同一评分脚本 <code>eval_dice.py</code>）</caption>
  <tr><th>损失</th><th>Dice ↑</th><th>漏分例数 ↓</th></tr>
  <tr><td>只用 Dice</td><td>0.846²</td><td>5²</td></tr>
  <tr><td>Dice + 边界</td><td><b>0.871¹</b></td><td><b>2¹</b></td></tr>
</table>
<div class="settle"><b>组会要定的：</b>剩下 2 例的气孔都小于 1 mm：先提高输入分辨率，还是先补这类样本？</div>

</body>
</html>
```

### What the tools were seen to do

Dated hints; judge each against what the tools do now.

- **A semantic class that carries a Tailwind utility's name breaks the page** (seen 2026-09-24; seen again 2026-11-10). `.grid{@apply grid …}` is a circular `@apply`: the CDN compiler drops the whole style block, base styles included, and every image stacks vertically at full size: the page becomes unreadable. The same goes for `.flex`, `.table`, `.hidden`, `.block`, `.container`. Names that have worked: `.fig` for an image grid, `.cols2`, `.cols3` and so on for its columns. A search of the style block for a class that applies its own name finds the fault before the user does.
- **Mermaid rejects some text unless it is quoted** (seen 2026-09-24). Node text with punctuation needs double quotes (`A["…"]`), a dotted edge's label is written `-.->|"…"|`, and a semicolon inside a sequence message breaks the parse. Look at each rendered diagram.

## By medium

- **A page shown in a talk** has to work where it is shown, so it may carry its own stylesheet and local copies of its libraries instead of the CDN ones, and a long one may turn by screens; video and interaction go in where they show the result better.
- **Word and PowerPoint files** are built by a script kept in the report's folder, and checked in the application their readers will open them with. Nothing is installed for the check: the machine their readers use already has the application.
- **Questions for people outside** (a supervisor, a clinician, a data provider) are gathered as they come up and, before the meeting, put on one page with pictures, so that each question is shown with its images. The form that has been used: an overview table (the question, whom it is for, what it decides), then for each question why it is asked, what each answer would change, the evidence images, and fixed answers to choose from. Which questions are worth an expert's time, and what is tried before asking, is in the experiments reference of this skill. Like everything that goes to people outside, the page goes through the user (the common block).

## The folder holds everything the page needs

A report lives at `reports/<YYYYMMDD>/<task>/` (the layout reference of this skill has the whole table of places). The page opens from there with nothing from outside the folder, and reaches the user as a path, not as an archive.

- Every image and video the page shows is copied into the report's own `figures/`, grouped by task or case, and linked relatively, as files and not as base64 inside the page. A README in `figures/` says which path or script each file came from.
- A version derived from a page (a Word file, a talk page, a page for another reader) lives in that report's folder, with its build script and a note on how it is built. It gets no folder of its own.
- In git: the page, the scripts and small manifests. For images, videos and models made from patient data, the common block's guardrail on patient data holds.
- **A summary over a stretch of time** (before a group meeting) is a report like any other: its task folder is `reports/<the date it is written>/meeting-summary/`. It states the period it covers and uses its own copies of the figures. The dates of the work come from the records; a folder's date is not the date of its content.

## Checking and handing over

Before handing over: read the source through once, for tone as well as content, and open the figures you made.

Check the page with the lightest thing that can show the fault. A search or a parse of the source finds most faults without reading the page through: an image or a link whose file is missing, an anchor with no target, a class that applies its own name (*What the tools were seen to do*), a table row short of cells. Rendering is for what only the eye can judge, such as a layout not seen before, a diagram or a scripted control: once, before the final hand-over, where a browser is already on the machine. A page that needs no such judgement is not rendered. Say at hand-over whether it was. Install nothing for this, whatever the installer. Here this document is narrower than the common block's rule on installs. Whether the page reads well and looks good is the user's judgement.

Then give the user the path; the page reaches them in the chat the way the common block has any long document reach them.

## After hand-over

- **A page the user has seen is a snapshot.** New findings go into a new report in a new task folder, and a reworked version is made as a new file while the old one stays. The exception is a page the user is still presenting from and wants extended: new material is appended as dated sections and what is there stays untouched. A page for another reader (a hospital, a committee) is likewise written anew from the same results, in the same folder.
- **A page that a later one overtakes** stays as written and gets the dated line at its top that the common block gives any superseded document, naming the page that replaces it.
- **A statement on a page the user has seen that turns out never to have held** stays as written and is marked: a red box beside it says that it is wrong and links to the page that corrects it, a box at the top of the old page lists its corrections, and the new page says what it corrects. Everywhere else the false statement is taken out (the records reference of this skill, *Keeping records true*).
- **When the user asks for a change inside an old page,** the old content goes into a fold and the section opens with the date and the reason.
- **Each report gets a row in `reports/README.md`:** date, task, the question it answers, the core conclusion, the path. Where an index page stands over several reports (a day's `index.html`), it shows per task the question answered, the core finding, one or two typical images and a link into the report, so that the user can tell which folder did what.
