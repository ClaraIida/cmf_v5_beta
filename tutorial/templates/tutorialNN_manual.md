# TutorialNN: <Title, as in the tutorial design>

<One sentence: what learners do, what is run, and what is compared.>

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
| [Reference figures](appendices/reference_figures/README.md) | what each figure should look like, to check your own |
| [Troubleshooting](appendices/tutorialNN_troubleshooting.md) | what to do if a script stops with a message, or your results look different |

Technical terms are explained in the [shared glossary](../glossary.md).

<One or two sentences from Section 6 of the tutorial design: what these results can and cannot show.>

In expected output, `...` marks lines left out or parts that differ on your computer, such as paths, user names, and times.

## 1. <Introduction and terminal set-up>

**<The question this section answers>**

<What learners need before starting, from Section 0 of the tutorial design, with links.>
At the repository root, set `cmf_root`:

```bash
pwd
cmf_root="$(pwd)"
```

`cmf_root` exists only in this terminal; set it again in a new one.

| Experiment (`PROJ`) | Script | What changes from <the first experiment> |
| --- | --- | --- |
| <name from Section 6 of the manual design> | `<script>` | <change> |

<!-- No Learning Check in the introduction. -->

## <n>. <Activity section: title naming what it holds>

**<The question this section answers>**

<Only the idea learners need for this step, hydrology first; one short paragraph.>

**Step 1 — <verb> <object>**

Open `<file>` in your text editor. On line <n>, change `<old>` to `<new>`.

**Step 2 — run the script**

Save the file, then run the script from the TutorialNN folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorialNN_<name_of_activity>
<command, copied from the run report>
```

<details>
<summary>Expected output</summary>

```text
<output copied from the evidence folder>
```

</details>

<br>

**Step 3 — read the output**

<What the script did, read from its output, with units.>

**Troubleshooting:** [<problem>](appendices/tutorialNN_troubleshooting.md#<anchor>)

### Learning Check

- [ ] I can <explain or decide something, naming the file, line, or output it uses>.

## <n>. <Figure section: title naming what it holds>

**<The question this figure answers>**

<One sentence: why this figure is shown.>

<img src="appendices/reference_figures/tutorialNN_fig<number>_<topic>.png" width="750" alt="Figure <n>: <what it shows>">

*Figure <n>. <Every panel, units, colour scale and line colours, period, and place.>*

Your own figure is `out/figures/<file>`; compare it with Figure <n>.

<One paragraph discussing what the run shows hydrologically, built only from this figure's findings.>

**Check the numbers — <topic>**

<One sentence: what the command prints, and from which file in out/analysis/.>

```bash
cd "${cmf_root}"
cd tutorial/tutorialNN_<name_of_activity>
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

<Why it is open, and what would settle it.>

</details>

### Learning Check

- [ ] I can <explain why …, using Figure <n> and <file or value>>.

## <last>. Summary and open questions

- <One line per thing learners did, starting with a verb.>

Open questions:

- <A complete question?> (Section <n>)
