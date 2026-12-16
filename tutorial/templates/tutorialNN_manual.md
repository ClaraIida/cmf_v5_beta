# TutorialNN: <Title, as in the tutorial design>

In this tutorial you <make or change something specific>, run <what, for which period>, and compare <what> in <how many figures or which outputs>.
<!-- One concise, specific sentence (guide Section 5, "Titles and layout"). -->

By the end of TutorialNN you will be able to:

- <One short sentence starting with a verb, about one thing.>
<!-- One bullet per learning outcome in the tutorial design; no semicolons. -->

Contents:

1. [<Section 1 title>](#1-<anchor>)
2. [<Section 2 title>](#2-<anchor>)

## Appendices

These are in `appendices/`.

| Appendix | Read it when you want to know… |
| --- | --- |
| [Scripts](appendices/tutorialNN_scripts.md) | which script does each step, and what it reads and writes |
| [Reference figures](appendices/tutorialNN_reference_figures.md) | what a figure should look like, if yours is missing or looks different |
<!-- The only mention of the reference figures in the manual. Never show or link them in a section. -->
| [Troubleshooting](appendices/tutorialNN_troubleshooting.md) | what to do if a script stops with a message, or your results look different |

Technical terms are explained in the [shared glossary](../glossary.md).

All results are **simulated**. <One sentence from Section 6 of the tutorial design: what these results can and cannot show.>

In expected output, `...` marks lines left out or parts that differ on your computer, such as paths, user names, and times.

## 1. <Introduction and terminal set-up>

**<The question this section answers>**

<What learners need before starting, from Section 0 of the tutorial design, with links.>
At the repository root, set `cmf_root` and `tNN`, the tutorial folder:

```bash
pwd
cmf_root="$(pwd)"
tNN="${cmf_root}/tutorial/tutorialNN_<name_of_activity>"
source .venv/bin/activate
```
<!-- Keep the last line only if the tutorial runs Python scripts. -->

`cmf_root` and `tNN` exist only in this terminal; set them again in a new one.

| Experiment (`PROJ`) | Script | What changes from <the first experiment> |
| --- | --- | --- |
| <name from Section 6 of the manual design> | `<script>` | <change> |

<!-- No Learning Check in the introduction. -->

## <n>. <Activity section: title naming what it holds>

<!-- A do section has no bold question: its title says what learners do. -->

<Only the idea learners need for this step, hydrology first; one short paragraph.>

<One sentence: what the diagram shows and why it is needed.>

<img src="appendices/reference_figures/tutorialNN_diagram<number>_<topic>.svg" width="<viewBox width>" alt="<what the diagram shows>">

*Figure <number>. <Short phrase naming the diagram, then only what the diagram itself does not show.>*

<!-- Only where Section 5 of the manual design plans a diagram for this section. -->

**Step 1 — <verb> <object>**

Open `<file>`, in the TutorialNN folder, in your text editor. On line <n>, change `<old>` to `<new>`.

<!-- Two or more edits: replace the sentence above with a Required: list in script order.

**Required:**

1. Line <n>, <what it is>:

   ```sh
   <new line>
   ```
-->

**Step 2 — run the script**

Save the file, then run the script from the TutorialNN folder:

```bash
cd "${tNN}"
<command, copied from the run report>
```

<details>
<summary>Expected output</summary>

```text
<output copied from the evidence folder>
```

</details>

<br>

<One or two sentences: what the script did, read from its output, with units.>

**Troubleshooting:** [<problem>](appendices/tutorialNN_troubleshooting.md#<anchor>)

### Learning Check

- [ ] I can <explain or decide something, naming the file, line, or output it uses>.

## <n>. <Figure section: title naming what it holds>

**<The question this figure answers>**

<One sentence: why this figure is shown.>

<img src="out/figures/<file>.png" width="<drawn width in inches × 72, or 100%>" alt="Figure <n>: <what it shows>">

*Figure <n>. <Short phrase naming the figure.> <Only what the figure does not show itself: how the colour scale is set (shared, own, capped, percentiles), what blank cells are, what the order of rows or panels means.>*

<One paragraph discussing what the run shows hydrologically, as a research paper discusses its figures, built only from this figure's findings. Two paragraphs only for the figure the tutorial is about.>

**Check the numbers — <topic>**

<One sentence: what the command prints, and from which file in out/analysis/.>

```bash
cd "${tNN}"
<command, copied from the run report>
```

- <A complete question about the printed values?>
- <A second question, if needed?>

<details>
<summary>Check your answer</summary>

```text
<output copied from the evidence folder>
```

<Answer in one or two sentences, with units.>

</details>

<br>

**Open question — <topic>**

<A question the run cannot settle, from Section 6 of the tutorial design or a finding.>

<details>
<summary>Think about it, then open</summary>

<The reasoning, then one plain sentence on what the run cannot settle ("This run does not show …").>

</details>

### Learning Check

- [ ] I can <explain why …, using Figure <n> and <file or value>>.

<!-- Exercise kinds, each a bold label on its own line: Check the result — topic;
     Find …; Check the numbers — topic; Think about it — topic; Open question — topic.
     All use the same shape as above; an open question uses "Think about it, then
     open" as the summary line. Leave out the <br> line when a heading follows. -->

## <last>. Summary and open questions

**<The summary question?>**

| Output | What <the change> did | Figure |
| --- | --- | --- |
| <output> | <what happened to the water, with units> | <n> |

<One sentence answering the opening question.>

Open questions:

- <A complete question?> (Section <n>)

<One sentence of limits, from Section 6 of the tutorial design.>

<!-- Only if the researcher has checked the paper: -->
Further reading: <reference>: <what it explains>.

Back to the [top](#<title-anchor>).
