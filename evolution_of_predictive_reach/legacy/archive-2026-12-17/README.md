# Predictive reach

Jared Lockhart · Research archive · 17 December 2026

Extract the whole ZIP before opening [START_HERE.html](START_HERE.html) in a browser. The index works offline. It links directly to the writeups, code and reference collections. Original citations and links inside the documents may still require internet access or the original Library account.

## Reading order

- [Research programme, version 6](01_Programme/the_evolution_of_predictive_reach.pdf) and [text edition](01_Programme/the_evolution_of_predictive_reach.md) give the current hypothesis. The charter, research log, assignment guide and reference index are in the same section.
- [Research log](01_Programme/Log_and_method/predictive_reach_research_log.pdf) records the joint reviews through assignment 02. Later work is filed separately under `03_Assignments`.
- [Literature review 06](03_Assignments/06_Literature/traces_and_prediction_06.pdf) is also available [as Markdown](03_Assignments/06_Literature/traces_and_prediction_06.md). Pages 9–10 are a proposed comparison for 07. There is no completed assignment 07 in this snapshot.
- For the bibliography use [the main collection](01_Programme/References/predictive_reach_references.bib) with [the assignment 06 supplement](03_Assignments/06_Literature/traces_and_prediction_06.bib). The spreadsheet and annotated guide sit beside the main collection.

## Archive layout

1. `01_Programme` holds the current research documents, reference collection, working agreement and log.
2. `02_Models` begins with the supplied July manuscript. Each subsequent investigation keeps its writeup beside the corresponding model, checks and available data. The frontier package includes the original coordination model in `original/`.
3. `03_Assignments` covers 01 through 06. The two first submissions have short filenames, `assignment_01a.pdf` and `assignment_01b.md`. The independent reports, reviews and runnable materials follow in numerical order.
4. `04_Earlier_editions` keeps the six prior programme editions in reading order along with the initial thesis, companion, log, guide and reference collection. The stand-alone charter is in section 01.
5. `05_Exploratory` contains selected additional model variants, checks and unique pilot runs. Treat them as exploratory. In particular, the early relay variants are separate from the independently reviewed audit in assignment 04. They have no formal verdict.

## Working with the code

The four existing ZIP kits have already been expanded with their original contents. Start with the README in each local kit. The three later kits appear as `materials/` inside the relevant assignment folder.

| Original package | Local instructions |
| --- | --- |
| predictive_frontier.zip | [Frontier README](02_Models/05_Predictive_frontier/README.md) |
| assignment_03_materials.zip | [Receiver README](03_Assignments/03_Financing/materials/README.md) |
| ladder_audit_04.zip | [Audit README](03_Assignments/04_Ladder_audit/materials/README.md) |
| marks_and_memory_05.zip | [Trace README](03_Assignments/05_Environmental_traces/materials/README.md) |

Use a working copy when running a simulation. Several scripts regenerate their output files. Run each from its own folder unless the local instructions specify otherwise. The main Python studies use Python 3 with packages such as NumPy and SciPy. Some figure scripts use Matplotlib, and the compiled models use C or C++. Dependency and version details vary by study. The starting code and some older notes refer to original locations. Use the index to find their archived counterparts.

## Scope and verification

This is a snapshot of the project files from this conversation, including the starting paper and the supplied model sources. It excludes third-party journal PDFs, private chat transcripts, raw build files, compiled executables and duplicate uploads. Copies required by a self-contained reproducibility kit remain in place. Earlier notes and numerical examples retain the claims and assumptions they had when written.

[FILES.csv](FILES.csv) records relative paths, sizes, origins and SHA-256 checksums for the archived files other than the inventory itself. Verification covers the archive, its links and the contents of the four source kits. It does not re-run the research.
