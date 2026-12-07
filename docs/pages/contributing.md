(contributing)=
# Contributing to the Glossary

```{admonition} In brief
:class: tip

- Anyone can suggest a new term or a change to an existing one. You only need a free [GitHub account](https://github.com/signup).
- You fill in a short form. You don't need to edit any files or write any code.
- The advISO team reviews every suggestion with you before it is published.
```

The glossary is only as useful as the terms in it, and the people best placed to say where wet laboratory and bioinformatics language part ways are the people who work across that gap every day. If a term you use is missing, unclear or translates badly into bioinformatics, we'd like to hear about it.

```{raw} html
<div class="ct-actions">
  <a class="ct-action" href="https://github.com/advISO-project/advISO_glossary/issues/new?template=new-glossary-entry.md">
    <span class="ct-icon">+</span>
    <span class="ct-text"><b>Suggest a new term</b><span>A term that isn't in the glossary yet, with what it means in the laboratory and in bioinformatics.</span></span>
    <span class="ct-go">Open the form &rarr;</span>
  </a>
  <a class="ct-action" href="https://github.com/advISO-project/advISO_glossary/issues/new?template=change-an-existing-glossary-entry.md">
    <span class="ct-icon">&#9998;</span>
    <span class="ct-text"><b>Suggest a change</b><span>A correction, clearer wording, a better bioinformatics translation, or a new example for an existing entry.</span></span>
    <span class="ct-go">Open the form &rarr;</span>
  </a>
</div>
```

---

## Before you start

- **Search the {ref}`glossary <glossary>`.** The search box covers definitions and examples as well as term names, so a term may already be covered under a different name.
- **Check the [open issues](https://github.com/advISO-project/advISO_glossary/issues).** If someone has already suggested the term or change, add a comment to their issue rather than opening a new one.
- **Don't worry about getting it perfect.** A rough suggestion with a clear reason is more useful than no suggestion. The team will help with the wording.

---

## What makes a good entry

Each entry in the glossary has the same parts, and the forms ask for each of them. You don't need to fill in every one.

```{raw} html
<div class="ct-parts">
  <div class="ct-part ct-lab"><b>In the laboratory (ISO)</b><span>A definition of one or two sentences, as the term is used in ISO 15189 or a related standard, with the clause where you can. Add one sentence using the term in a wet laboratory setting.</span></div>
  <div class="ct-part ct-bio"><b>In bioinformatics</b><span>What the term means for pipelines, data and software, in a short paragraph at most. Say so if the laboratory definition applies as written, or if there is no direct equivalent. Add one sentence using the term in a bioinformatics setting.</span></div>
  <div class="ct-part ct-conf"><b>Common confusion</b><span>Optional. How the term is often misunderstood, or which other term it gets mixed up with.</span></div>
  <div class="ct-part"><b>Ontology references</b><span>Optional. Matching terms in published ontologies such as MeSH, NCIt or OBI.</span></div>
</div>
```

### Writing guidance

```{raw} html
<div class="ct-dodont">
  <div class="ct-do"><p class="ct-h">Do</p><ul>
    <li>Write in your own words, and cite the clause the meaning comes from.</li>
    <li>Keep definitions short and plain.</li>
    <li>Set examples in the <a href="introduction.html#case-study">Pathogen Exemplar</a> service where you can, so they fit with the rest of the glossary.</li>
    <li>Say where the laboratory idea does not carry across to bioinformatics. That is often the most useful part of an entry.</li>
  </ul></div>
  <div class="ct-dont"><p class="ct-h">Don't</p><ul>
    <li>Copy definitions from ISO standards, which are under copyright.</li>
    <li>Include patient details, real sample identifiers or anything else confidential.</li>
    <li>Name or quote your own laboratory's internal documents.</li>
  </ul></div>
</div>
```

---

## What happens next

```{raw} html
<ol class="ct-steps">
  <li><b>You open an issue</b><span>Your suggestion appears in the glossary's <a href="https://github.com/advISO-project/advISO_glossary/issues">issue list</a>, where anyone can see it and comment.</span></li>
  <li><b>The advISO team reviews it</b><span>We may ask questions or suggest changes to the wording in the issue comments.</span></li>
  <li><b>The entry is added or updated</b><span>Once the wording is agreed, the change is made to the glossary.</span></li>
  <li><b>It is published in the next release</b><span>The issue is closed and linked to the release that includes the change, and contributors are acknowledged on the <a href="contributors.html">Contributors</a> page.</span></li>
</ol>
```

---

## Other ways to help

- **Comment on open issues.** A view from another laboratory, or from the other side of the wet laboratory and bioinformatics divide, helps us get the wording right.
- **Report a problem with the site**, such as a broken link or a page that doesn't display properly, by [opening an issue](https://github.com/advISO-project/advISO_glossary/issues/new/choose).
- **Use the glossary in your own work.** It is shared under a [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) licence, so you can adapt it for your laboratory, with attribution.

Thank you for helping to make ISO 15189 terms clearer for everyone who works across the laboratory and bioinformatics.

```{raw} html
<style>
.ct-actions { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:16px 0 22px; }
.rst-content a.ct-action, a.ct-action { display:flex; flex-direction:column; gap:8px; border:1px solid #CFE0DE; border-radius:12px; padding:16px 18px; background:#ECF3F2; color:inherit !important; text-decoration:none !important; transition:transform .15s, box-shadow .15s; }
a.ct-action:hover { transform:translateY(-2px); box-shadow:0 6px 14px rgba(0,0,0,.12); }
.ct-icon { width:34px; height:34px; border-radius:50%; background:#5E8E8A; color:#fff; font-weight:700; font-size:20px; display:flex; align-items:center; justify-content:center; }
.ct-text b { display:block; font-size:110%; color:#14171C; margin-bottom:2px; }
.ct-text span { color:#404040; font-size:95%; }
.ct-go { margin-top:auto; font-weight:600; color:#476E6A; }
.ct-parts { display:flex; flex-direction:column; gap:8px; margin:12px 0 18px; }
.ct-part { border:1px solid #E1E4E8; border-left:4px solid #C9CED6; border-radius:8px; padding:10px 14px; background:#fff; }
.ct-part b { display:block; color:#14171C; margin-bottom:2px; }
.ct-part span { color:#404040; font-size:95%; }
.ct-lab { background:#F5F7FA; border-left-color:#7A8494; }
.ct-bio { background:#F1F7F6; border-left-color:#5E8E8A; }
.ct-conf { background:#FFF8EB; border-color:#F1DFB8; border-left-color:#D99A1E; }
.ct-dodont { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:12px 0 18px; }
.ct-do, .ct-dont { border-radius:8px; padding:10px 14px 4px; border:1px solid #E1E4E8; background:#fff; }
.ct-do { border-top:4px solid #2E8A5B; }
.ct-dont { border-top:4px solid #B42D3A; }
.ct-h { font-weight:700; margin:0 0 6px !important; }
.ct-do .ct-h { color:#2E8A5B; }
.ct-dont .ct-h { color:#B42D3A; }
.rst-content .ct-dodont ul li { font-size:95%; margin-bottom:4px; }
.rst-content ol.ct-steps, ol.ct-steps { list-style:none !important; margin:12px 0 18px !important; padding:0 !important; counter-reset:ct; }
.rst-content ol.ct-steps li, ol.ct-steps li { counter-increment:ct; position:relative; padding:0 0 14px 48px !important; margin:0 !important; list-style:none !important; }
ol.ct-steps li::before { content:counter(ct); position:absolute; left:0; top:0; width:32px; height:32px; border-radius:50%; background:#5E8E8A; color:#fff; font-weight:700; display:flex; align-items:center; justify-content:center; }
ol.ct-steps li:not(:last-child)::after { content:""; position:absolute; left:15px; top:34px; bottom:2px; width:2px; background:#CFE0DE; }
ol.ct-steps b { display:block; color:#14171C; }
ol.ct-steps span { color:#404040; font-size:95%; }
@media (max-width:720px) { .ct-actions, .ct-dodont { grid-template-columns:1fr; } }
</style>
```
