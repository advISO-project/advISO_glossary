(introduction)=
# Introduction

```{admonition} In brief
:class: tip

- ISO 15189 was written for the wet laboratory, so many of its terms describe instruments, reagents and specimens rather than pipelines, data and software.
- When a service runs end to end across several teams, each team needs to understand these terms in the same way.
- The glossary gives each term a definition, a bioinformatics translation and examples from Pathogen Exemplar, the worked example used across the series.
```

## Why a glossary of terms?

In clinical and public health laboratories, the language of bioinformatics often differs from that of the wet laboratory. Wet laboratory terms describe physical procedures, instruments and biological materials, while bioinformatics works with computational workflows, data and software. Standards such as [ISO 15189](https://www.iso.org/standard/76677.html) were written with the wet laboratory in mind, so their terms do not always carry across directly.

This matters most where the work of different teams meets. A genomics service is end to end: a sample is received, sequenced, analysed and reported by different teams, each relying on the work of the one before. If those teams use the same word to mean different things, such as a *control*, a *calibration* or a *validated* change, the gap can go unnoticed until an assessor asks, or a result is wrong. The Pathogen Exemplar worked example below shows where these handoffs fall in a typical service.

The glossary sets out how each term is used in ISO 15189 and the related standards, and what it means for bioinformatics, so that wet laboratory staff, bioinformaticians, clinical scientists and quality teams can work from the same understanding.

---

(case-study)=

## The Pathogen Exemplar worked example

```{raw} html
<div class="wx">
  <div class="wx-h"><span class="wx-tag">Worked example</span><span>Used throughout this glossary</span></div>
  <div class="wx-top">
    <img src="../_static/images/exemplar_logo.svg" alt="Pathogen Exemplar: an advISO worked example" class="wx-logo">
    <p class="wx-lead">A fictional pathogen, and the whole-genome sequencing service a regional laboratory sets up to track its drug-resistant strains.</p>
  </div>
  <div class="wx-story">
    <p>A few years ago, a pathogen known as Pathogen Exemplar began causing outbreaks of serious infection across the region. Strains resistant to the first-line treatment soon began to spread, and existing resistance testing took weeks. The regional laboratory was asked to set up <b>Exemplar sequencing</b>, a whole-genome sequencing service that predicts resistance within days and assigns each sample to a lineage.</p>
  </div>
  <dl class="wx-facts">
    <div><dt>The test</dt><dd>Whole-genome sequencing for resistance prediction and lineage assignment</dd></div>
    <div><dt>Platform</dt><dd>Illumina MiSeq i100</dd></div>
    <div><dt>Laboratory</dt><dd>Clinical pathogen genomics, accredited to ISO 15189</dd></div>
    <div><dt>Teams</dt><dd>Sample reception, wet laboratory, bioinformatics, clinical scientists</dd></div>
    <div><dt>Sample journey</dt><dd>Ten steps, from request to report</dd></div>
    <div><dt>In this glossary</dt><dd>Examples of each term in use, in the laboratory and in bioinformatics</dd></div>
  </dl>
  <p class="wx-note"><span class="wx-fic">Fictional</span>Pathogen Exemplar and the Exemplar sequencing service are not real. They are the worked example used across the advISO Guide Series, and the examples in this glossary are drawn from it.</p>
</div>
```

### One sample, four teams

Exemplar sequencing is an end-to-end service. A single sample passes through ten steps on its way from the clinician's request to the clinical report, and responsibility for those steps is shared between four teams (Figure 1):

```{raw} html
<div class="cs-teams">
  <div class="cs-team" style="--c:#7A3E9D"><b>Sample reception</b><span>Receives requests and samples, checks them against the acceptance criteria and registers them in LIMS.</span></div>
  <div class="cs-team" style="--c:#2E8A5B"><b>Wet laboratory</b><span>Extracts nucleic acid, prepares sequencing libraries, and runs the sequencer.</span></div>
  <div class="cs-team" style="--c:#1D6492"><b>Bioinformatics</b><span>Receives the sequence data, runs the analysis pipeline, checks results QC and stores the data.</span></div>
  <div class="cs-team" style="--c:#C25A16"><b>Clinical scientists</b><span>Interpret the results, and prepare and authorise the clinical report.</span></div>
</div>
```

```{figure} ../_static/images/exemplar_sample_journey.svg
:align: center
:width: 100%
:alt: Swimlane diagram of the ten Exemplar sequencing steps across sample reception, the wet laboratory, bioinformatics and clinical scientists, grouped into pre-examination, examination and post-examination phases.

*Figure 1:* The Exemplar sequencing sample journey. Each step is coloured by the team that owns it, and each change of column is a handoff from one team to another.
```

---

### Why the teams need a shared language

Every handoff in Figure 1 is a point where one team relies on another's work, and on understanding what the other team means. [ISO 15189](https://www.iso.org/standard/76677.html) applies to the whole journey, but its vocabulary comes from the wet laboratory. The same words then mean different things on either side of a handoff:

```{raw} html
<div class="cs-qs">
  <div class="cs-q"><p class="cs-say">"Were the controls OK?"</p><p>In the wet laboratory, the positive control and no-template control show that library preparation worked and nothing was contaminated. In bioinformatics, the same two controls are analysed alongside the samples: the positive control must give its known lineage and resistance profile, and the no-template control must fail on depth. Both teams need to agree what "passed" means.</p><p class="cs-see">See <a href="glossary.html#controls_positivenegative">Controls (positive/negative)</a></p></div>
  <div class="cs-q"><p class="cs-say">"Which lot was it run with?"</p><p>The wet laboratory records reagent lots so any run can be traced to the materials used. Bioinformatics has no reagents, but needs the same traceability: the pipeline release, software versions and reference resources used for each run.</p><p class="cs-see">See <a href="glossary.html#reagent_lot">Reagent lot</a> and <a href="glossary.html#traceability">Traceability</a></p></div>
  <div class="cs-q"><p class="cs-say">"Is the new version validated?"</p><p>A new library preparation kit and a new pipeline release both need checking before patient samples, but not always in the same way. The clinical scientists who rely on the results need to know whether the change was validated or verified, and what that showed.</p><p class="cs-see">See <a href="glossary.html#validation">Validation</a> and <a href="glossary.html#verification">Verification</a></p></div>
  <div class="cs-q"><p class="cs-say">"When was it last calibrated?"</p><p>An assessor can ask the same question of a thermocycler and of a pipeline. The wet laboratory answers with a calibration record. Bioinformatics answers by showing how the pipeline's results were checked against a reference and its parameters fixed.</p><p class="cs-see">See <a href="glossary.html#calibration">Calibration</a></p></div>
</div>
```

---

### Terms along the journey

These are some of the terms that come up at each stage of the journey. Each one links to its entry in the glossary.

```{raw} html
<div class="cs-steps">
  <div class="cs-step" style="--c:#7A3E9D"><div class="cs-sh"><b>EX-01 Request and sample receipt</b><span>Sample reception</span></div><div class="cs-pills"><a class="cs-pill" href="glossary.html#samplespecimen">Sample/specimen</a><a class="cs-pill" href="glossary.html#sample_quality">Sample quality</a><a class="cs-pill" href="glossary.html#acceptability_criteria">Acceptability criteria</a><a class="cs-pill" href="glossary.html#traceability">Traceability</a></div></div>
  <div class="cs-step" style="--c:#2E8A5B"><div class="cs-sh"><b>EX-02 to EX-04 Extraction, library preparation, sequencing</b><span>Wet laboratory</span></div><div class="cs-pills"><a class="cs-pill" href="glossary.html#reagent_lot">Reagent lot</a><a class="cs-pill" href="glossary.html#controls_positivenegative">Controls</a><a class="cs-pill" href="glossary.html#contamination">Contamination</a><a class="cs-pill" href="glossary.html#equipment">Equipment</a><a class="cs-pill" href="glossary.html#calibration">Calibration</a><a class="cs-pill" href="glossary.html#preventive_maintenance">Preventive maintenance</a></div></div>
  <div class="cs-step" style="--c:#1D6492"><div class="cs-sh"><b>EX-05 and EX-06 Data receipt, analysis and QC</b><span>Bioinformatics</span></div><div class="cs-pills"><a class="cs-pill" href="glossary.html#quality_control">Quality control</a><a class="cs-pill" href="glossary.html#result_validity">Result validity</a><a class="cs-pill" href="glossary.html#measurement_uncertainty">Measurement uncertainty</a><a class="cs-pill" href="glossary.html#validation">Validation</a><a class="cs-pill" href="glossary.html#verification">Verification</a><a class="cs-pill" href="glossary.html#change_control">Change control</a></div></div>
  <div class="cs-step" style="--c:#C25A16"><div class="cs-sh"><b>EX-07 and EX-08 Interpretation and authorisation</b><span>Clinical scientists</span></div><div class="cs-pills"><a class="cs-pill" href="glossary.html#clinical_decision_limits">Clinical decision limits</a><a class="cs-pill" href="glossary.html#review">Review</a><a class="cs-pill" href="glossary.html#authorisation">Authorisation</a><a class="cs-pill" href="glossary.html#reporting">Reporting</a></div></div>
  <div class="cs-step" style="--c:#5B6472"><div class="cs-sh"><b>EX-09 and EX-10 Report release, storage and archival</b><span>Sample reception, bioinformatics</span></div><div class="cs-pills"><a class="cs-pill" href="glossary.html#requirement_for_reports">Requirement for reports</a><a class="cs-pill" href="glossary.html#storage_space">Storage space</a><a class="cs-pill" href="glossary.html#traceability">Traceability</a></div></div>
  <div class="cs-step" style="--c:#774E94"><div class="cs-sh"><b>All steps</b><span>Quality team</span></div><div class="cs-pills"><a class="cs-pill" href="glossary.html#document_control">Document control</a><a class="cs-pill" href="glossary.html#nonconformance">Non-conformance</a><a class="cs-pill" href="glossary.html#internal_audit">Internal audit</a><a class="cs-pill" href="glossary.html#competence_record">Competence record</a></div></div>
</div>
```

The [advISO SOP Writing Guide](https://adviso-sop-guide.readthedocs.io/en/latest/pages/sop_guide/case_studies.html) describes the Exemplar sequencing laboratory and its sample journey in more detail, with six example SOPs written for it, each available as a PDF.

---

## How each entry is laid out

Each term in the {ref}`glossary <glossary>` shows its name and a one-line summary. Open it to see the parts below, in this order:

```{raw} html
<div class="in-anat">
  <div class="in-part in-lab"><b>In the laboratory (ISO)</b><span>What the term means in ISO 15189 and the related standards, with the source where there is one, and an example of the term in use in the wet laboratory.</span></div>
  <div class="in-part in-bio"><b>In bioinformatics</b><span>What the term means for bioinformatics, including where the laboratory idea does not carry across directly, with an example of its own. Where the laboratory definition applies as written, the entry is marked <em class="in-same">Same meaning in bioinformatics</em>.</span></div>
  <div class="in-part in-conf"><b>Common confusion</b><span>Where there is one, a note on how the term is often misunderstood or mixed up with another.</span></div>
  <div class="in-part in-refs"><b>Ontology and link</b><span>Where available, links to the matching terms in published ontologies such as MeSH and NCIt, and a button to copy a link to the entry.</span></div>
</div>
<style>
.in-anat { display:flex; flex-direction:column; gap:8px; margin:12px 0 18px; }
.in-part { border:1px solid #E1E4E8; border-left:4px solid #C9CED6; border-radius:8px; padding:10px 14px; background:#fff; }
.in-part b { display:block; color:#14171C; margin-bottom:2px; }
.in-part span { color:#404040; font-size:95%; }
.in-lab { background:#F5F7FA; border-left-color:#7A8494; }
.in-bio { background:#F1F7F6; border-left-color:#4E8A85; }
.in-conf { background:#F9F2FF; border-color:#E6D9F2; border-left-color:#774E94; }
.in-same { font-style:normal; font-size:12px; font-weight:600; padding:1px 7px; border-radius:10px; background:#ECF3F2; color:#3F6965; border:1px solid #CFE0DE; white-space:nowrap; }
</style>
```

Use the search box at the top of the glossary to search definitions and examples as well as term names, or jump to a letter with the A–Z bar.

The examples in each entry are drawn from the {ref}`Pathogen Exemplar worked example <case-study>` above. Entries marked <span class="gl-badge gl-badge-ws">Pilot Site Workshop</span> include definitions contributed by participants at the advISO October 2026 Pilot Site Workshop.

```{raw} html
<style>
.cs-teams { display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:12px 0 18px; }
.cs-team { border:1px solid #E1E4E8; border-top:4px solid var(--c); border-radius:8px; padding:10px 14px; background:#fff; }
.cs-team b { display:block; color:var(--c); margin-bottom:2px; }
.cs-team span { color:#404040; font-size:95%; }
.cs-qs { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:12px 0 18px; }
.cs-q { border:1px solid #E1E4E8; border-left:4px solid #774E94; border-radius:8px; padding:12px 16px; background:#fff; }
.cs-q p { margin:0 0 8px !important; font-size:95%; }
.cs-say { font-weight:700; color:#14171C; font-size:105% !important; }
.cs-see { color:#555D6A; margin:0 !important; font-size:90% !important; }
.cs-steps { margin:12px 0 18px; }
.cs-step { display:flex; gap:14px; align-items:flex-start; border-left:4px solid var(--c); background:#fff; border-radius:6px; padding:10px 14px; margin-bottom:8px; box-shadow:0 0 0 1px #E1E4E8 inset; }
.cs-sh { flex:0 0 230px; }
.cs-sh b { display:block; color:#14171C; font-size:95%; }
.cs-sh span { color:var(--c); font-size:90%; font-weight:600; }
.cs-pills { display:flex; flex-wrap:wrap; gap:6px; }
.rst-content a.cs-pill, a.cs-pill { background:#F9F2FF; color:#5E3D76 !important; border-radius:14px; padding:3px 11px; font-size:90%; text-decoration:none !important; }
a.cs-pill:hover { background:#774E94; color:#fff !important; }
@media (max-width:720px) { .cs-teams, .cs-qs { grid-template-columns:1fr; } .cs-step { flex-direction:column; gap:6px; } .cs-sh { flex:none; } }
</style>
```
