## Other guides in this series

The glossary is part of the advISO Guide Series. Each guide covers a different part of accrediting bioinformatics services, and the glossary gives them a common language.

```{raw} html
<div class="asp">
  <div class="asp-head">
    <img src="_static/images/adviso_cube_mark.png" alt="">
    <span class="asp-wm"><span class="asp-adv">adv</span><span class="asp-iso">ISO</span></span>
    <span class="asp-sep"></span>
    <span class="asp-gs">Guide Series</span>
    <a class="asp-visit" href="https://adviso-guide-series.readthedocs.io/" target="_blank" rel="noopener">Visit the series &rarr;</a>
  </div>
  <div class="asp-pills">
    <a class="asp-pill" href="https://adviso-sop-guide.readthedocs.io/" target="_blank" rel="noopener"><span class="asp-dot" style="background:#65C27C"></span>SOP Writing Guide</a>
    <a class="asp-pill" href="https://adviso-audit-guide.readthedocs.io/" target="_blank" rel="noopener"><span class="asp-dot" style="background:#D7A035"></span>Audit Guide</a>
    <a class="asp-pill" href="https://adviso-competency-guide.readthedocs.io/" target="_blank" rel="noopener"><span class="asp-dot" style="background:#F4877F"></span>Competency Guide</a>
    <a class="asp-pill" href="https://adviso-validation-guide.readthedocs.io/" target="_blank" rel="noopener"><span class="asp-dot" style="background:#6EADFE"></span>Validation Guide</a>
    <span class="asp-pill asp-cur" aria-current="page"><span class="asp-dot" style="background:#C592EA"></span>Glossary of Terms <small>(this guide)</small></span>
      <span class="asp-pill asp-soon"><span class="asp-dot" style="background:#00C3CC"></span>Good Coding Practice <small>(coming soon)</small></span>
  </div>
  <div class="asp-stripe"><span style="background:#65C27C"></span><span style="background:#D7A035"></span><span style="background:#F4877F"></span><span style="background:#6EADFE"></span><span style="background:#C592EA"></span><span style="background:#00C3CC"></span></div>
</div>
<style>
.asp { background:#22324A; border-radius:14px; overflow:hidden; box-shadow:0 2px 6px rgba(0,0,0,.15); margin:8px 0 24px; }
.asp-head { display:flex; align-items:center; gap:12px; padding:16px 20px 6px; flex-wrap:wrap; }
.asp-head img { height:44px; width:auto; }
.asp-wm { font-size:28px; font-weight:600; letter-spacing:-.01em; line-height:1; }
.asp-adv { color:#fff; } .asp-iso { color:#82B1E0; }
.asp-sep { width:2px; height:32px; background:rgba(255,255,255,.75); }
.asp-gs { color:#fff; font-weight:700; font-size:20px; }
.rst-content a.asp-visit, a.asp-visit { margin-left:auto; color:#C9D4E2 !important; font-size:14px; text-decoration:none !important; border:1px solid rgba(255,255,255,.35); padding:5px 12px; border-radius:16px; }
a.asp-visit:hover { background:rgba(255,255,255,.1); }
.asp-pills { display:flex; flex-wrap:wrap; gap:8px; padding:12px 20px 18px; }
.rst-content .asp-pill, .asp-pill { display:flex; align-items:center; gap:8px; background:rgba(255,255,255,.08); color:#fff !important; text-decoration:none !important; font-size:14.5px; font-weight:600; padding:7px 14px; border-radius:18px; }
a.asp-pill:hover { background:rgba(255,255,255,.18); }
.asp-cur { background:rgba(255,255,255,.18) !important; }
.asp-cur small, .asp-soon small { font-weight:400; color:#C9D4E2; }
.asp-soon { opacity:.75; }
.asp-dot { width:10px; height:10px; border-radius:50%; flex:0 0 10px; }
.asp-stripe { display:flex; height:6px; } .asp-stripe span { flex:1; }
@media (max-width:560px) { .asp-visit { margin-left:0; } }
</style>
```

---

## About advISO

advISO provides a modular framework and training resources to help medical laboratories achieve [ISO 15189](https://www.iso.org/standard/76677.html) and [ISO/IEC 17025](https://www.iso.org/standard/66912.html) accreditation for bioinformatics, with a particular focus on laboratories in low- and middle-income countries. All of its resources are free, and can be used on their own or as part of a laboratory's wider accreditation process.

```{raw} html
<div class="aa-grp">
  <div class="aa-g aa-one">
    <div class="aa-gl">Led by</div>
    <div class="aa-tiles">
      <a class="aa-tile" href="https://www.cardiff.ac.uk/" target="_blank" rel="noopener" title="Cardiff University"><img src="_static/images/partners/cardiff.png" alt="Cardiff University"></a>
    </div>
  </div>
  <div class="aa-g aa-four">
    <div class="aa-gl">In collaboration with</div>
    <div class="aa-tiles">
      <a class="aa-tile" href="https://phw.nhs.wales/" target="_blank" rel="noopener" title="Public Health Wales"><img src="_static/images/partners/phw.png" alt="Public Health Wales"></a>
      <a class="aa-tile" href="https://www.sanger.ac.uk/" target="_blank" rel="noopener" title="Wellcome Sanger Institute"><img src="_static/images/partners/sanger.png" alt="Wellcome Sanger Institute"></a>
      <a class="aa-tile" href="https://www.sanbi.ac.za/" target="_blank" rel="noopener" title="South African National Bioinformatics Institute"><img src="_static/images/partners/sanbi.png" alt="South African National Bioinformatics Institute"></a>
      <a class="aa-tile" href="https://www.uwc.ac.za" target="_blank" rel="noopener" title="University of the Western Cape"><img src="_static/images/partners/uwc.png" alt="University of the Western Cape"></a>
    </div>
  </div>
  <div class="aa-g aa-one">
    <div class="aa-gl">Funded by</div>
    <div class="aa-tiles">
      <a class="aa-tile" href="https://wellcome.org/" target="_blank" rel="noopener" title="Wellcome"><img src="_static/images/partners/wellcome.png" alt="Wellcome"></a>
    </div>
  </div>
</div>
<style>
.aa-grp { display:flex; gap:16px; margin:8px 0 16px; }
.aa-one { flex:1; } .aa-four { flex:4; }
.aa-gl { font-size:12px; font-weight:700; text-transform:uppercase; letter-spacing:.05em; color:#555D6A; margin-bottom:6px; }
.aa-tiles { display:flex; gap:8px; }
.rst-content a.aa-tile, a.aa-tile { flex:1; display:flex; align-items:center; justify-content:center; background:#fff; border:1px solid #E1E4E8; border-radius:8px; height:72px; padding:8px; }
a.aa-tile:hover { border-color:#2980B9; }
.rst-content .aa-tile img, .aa-tile img { max-height:52px; max-width:100%; object-fit:contain; margin:0; }
@media (max-width:720px) { .aa-grp { flex-wrap:wrap; } .aa-four { flex:1 1 100%; order:3; } .aa-one { flex:1 1 40%; } }
</style>
```

```{raw} html
<div class="aa-fund">
  <div class="aa-fund-t">
    <b>Funded by Wellcome</b> <span class="aa-ref">228162/Z/23/Z</span>
    <span class="aa-proj">ISO in a Box: Developing a framework to enable the development of end-to-end genomics-based ISO 15189 and ISO 17025 accredited services, anywhere in the world</span>
  </div>
  <a class="aa-more" href="https://www.cardiff.ac.uk/adviso-bioinformatics-accreditation" target="_blank" rel="noopener">About advISO &rarr;</a>
</div>
<style>
.aa-fund { display:flex; gap:16px; align-items:center; background:#F3F5F7; border:1px solid #E1E4E8; border-radius:10px; padding:14px 18px; margin:0 0 24px; }
.aa-fund-t { flex:1; font-size:14px; line-height:1.5; color:#404040; }
.aa-fund-t b { color:#14171C; }
.aa-ref { display:inline-block; font:600 11.5px SFMono-Regular, Menlo, Consolas, monospace; background:#fff; border:1px solid #D5DAE1; border-radius:4px; padding:1px 6px; margin-left:6px; color:#404040; }
.aa-proj { display:block; color:#555D6A; font-style:italic; font-size:13.5px; margin-top:2px; }
.rst-content a.aa-more, a.aa-more { white-space:nowrap; border:1px solid #2980B9; border-radius:6px; padding:7px 12px; font-weight:600; font-size:14px; text-decoration:none !important; }
a.aa-more:hover { background:#2980B9; color:#fff !important; }
@media (max-width:560px) { .aa-fund { flex-direction:column; align-items:flex-start; } }
</style>
```
