"""Build the site. Standard library only:  python build.py
Texts are here, figures in data/figures.json (from the toolkit), papers in data/publications.json. Pages are written in place, so GitHub Pages serves the folder as it is."""
import html, json
from pathlib import Path

ROOT, SITE, UPDATED = Path(__file__).parent, "https://pooriamn.github.io/", "2026-12-31"
F, P = (json.loads((ROOT / "data" / f"{n}.json").read_text("utf-8")) for n in ("figures", "publications"))
KIT = "https://github.com/pooriamn/electrochem-toolkit"
ID = SITE + "#person"
SAME = ["https://github.com/pooriamn", "https://orcid.org/0000-0002-3049-3120", "https://scholar.google.com/citations?user=SaiB5-8AAAAJ", "https://uk.linkedin.com/in/pooriamn", "https://x.com/pooriamn", "https://www.instagram.com/pooriamn/", "https://stillmark.art/"]
PERSON = {"@type": "Person", "@id": ID, "name": "Pooria Moozarm Nia", "alternateName": ["Pooria Moozarm", "pooriamn"], "honorificPrefix": "Dr", "jobTitle": "Principal Scientist", "url": SITE,
          "description": "Principal Scientist and electrochemist in London. Energy materials, electrochemical engineering and scientific software.", "address": {"@type": "PostalAddress", "addressLocality": "London", "addressCountry": "GB"},
          "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0002-3049-3120"}, "sameAs": SAME,
          "knowsAbout": ["Electrochemistry", "Energy materials", "Electrochemical engineering", "Water electrolysis", "Redox flow batteries", "Corrosion", "Electrochemical impedance spectroscopy", "Scientific software", "Design of experiments"]}
NAV = [("work", "Work", "#work"), ("publications", "Papers", "publications/"), ("about", "About", "#about"), ("contact", "Contact", "#contact")]
e = html.escape


def page(path, title, desc, body, ld, here="", kind="website", image="og"):
    up = "../" * path.count("/")
    url = SITE + path
    crumbs = [{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE}, {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": url}]}] if path and path != "404.html" else []
    nav = "".join(f'<a href="{up or ("" if path == "" else "/")}{h}"{" aria-current=page" if k == here else ""}>{t}</a>' for k, t, h in NAV)
    robots = '<meta name="robots" content="noindex">' if path == "404.html" else f'<link rel="canonical" href="{url}">'
    if path == "404.html": up, nav = "/", "".join(f'<a href="/{h}">{t}</a>' for _, t, h in NAV)
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Pooria Moozarm Nia">
{robots}
<meta property="og:type" content="{kind}"><meta property="og:site_name" content="Pooria Moozarm Nia"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{e(title.split(' | ')[0])}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/{image}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title.split(' | ')[0])}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:creator" content="@pooriamn">
<meta name="theme-color" content="#f3f6f5" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0c171c" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml">
<link rel="preload" href="{up}assets/fonts/fira-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": [*ld, *crumbs]}, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<div class="w">
<header class="bar"><a class="me" href="{up or './'}">Pooria Moozarm Nia</a><nav aria-label="Main">{nav}</nav></header>
<main id="main">
{body}
</main>
<footer><span>Pooria Moozarm Nia, London</span><span>No cookies, no tracking. <a href="https://github.com/pooriamn/pooriamn.github.io">Source of this site</a></span></footer>
</div>
<script src="{up}assets/figures.js" data-figures="{up}data/figures.json" defer></script>
</body>
</html>
"""


def table(head, rows, caption, num=()):
    c = lambda i: ' class="n"' if i in num else ""
    return f'<div class="scroll" tabindex="0" role="region" aria-label="{e(caption)}"><table><caption>{e(caption)}</caption><thead><tr>{"".join(f"<th scope=col{c(i)}>{h}</th>" for i, h in enumerate(head))}</tr></thead><tbody>' + "".join("<tr>" + "".join(f"<th scope=row>{x}</th>" if i == 0 else f"<td{c(i)}>{x}</td>" for i, x in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table></div>"


def steps(*rows): return "".join(f'<section class="step"><h2>{h}</h2><div>{b}</div></section>' for h, b in rows)


def study(slug, title, lead, folder, rows, desc):
    ld = [{"@type": "TechArticle", "headline": title, "description": desc, "url": f"{SITE}{slug}/", "author": {"@id": ID}, "dateModified": UPDATED, "inLanguage": "en-GB", "image": f"{SITE}assets/og-{slug}.png", "isBasedOn": "https://doi.org/10.5281/zenodo.24407002"}, {"@type": "Person", "@id": ID, "name": "Pooria Moozarm Nia", "url": SITE}]
    code = f'<p><a href="{KIT}/tree/main/studies/{folder}">Code, figure and numbers on GitHub</a>. Cite the toolkit as <a href="https://doi.org/10.5281/zenodo.24407002">doi:10.5281/zenodo.24407002</a>.</p><pre tabindex="0" aria-label="Commands"><code>git clone {KIT}\ncd electrochem-toolkit\npython -m pip install ".[advanced]"\npython studies/{folder}/run.py</code></pre>'
    return page(f"{slug}/", f"{title} | Pooria Moozarm Nia", desc, f'<article><header><p class="tag">Simulated data, known answer</p><h1>{title}</h1><p>{lead}</p></header>{steps(*rows, ("Run it yourself", code))}</article>', ld, "work", "article", f"og-{slug}")


def home():
    cases = [("tafel/", "One sweep, six Tafel slopes", "The straightest-looking part of an uncorrected curve gave 232 mV per decade. The true value was 118."),
             ("corrosion/", "Corrosion rate from a polarisation scan", "The usual quick method gave between 0.49 and 1.52 times the true rate. Fitting the whole curve stayed within 4 percent."),
             ("flow-battery/", "How hard to pump a flow battery", "The efficiency of the cell hardly notices the flow. Count the pumps, and a best flow of about 115 mL per minute appears.")]
    lead = [x for x in P["papers"] if x["doi"] in ("10.1016/j.electacta.2018.11.109", "10.1149/2.0031810jes", "10.1016/j.jpowsour.2019.03.108", "10.1016/j.ijhydene.2019.10.030", "10.1016/j.ceramint.2018.03.275")]
    body = f"""<div class="hero"><div><h1>Pooria Moozarm Nia</h1><p class="role"><strong>Principal Scientist and electrochemist in London.</strong> I work on energy materials and electrochemical engineering, from electrodes to test rigs and scale-up, and I build the scientific software around them.</p></div>
<figure><svg class="plot" id="slope" role="img" aria-labelledby="slt"><title id="slt">Local Tafel slope against current density. The corrected line stays at 118 millivolts per decade; the measured one rises with current.</title></svg>
<div class="dial"><label for="ru">Resistance left in the data</label><input id="ru" type="range" min="0" max="3" step="0.1" value="2"><output id="ruo" for="ru">2.0 Ω cm²</output></div>
<figcaption id="slc">At 10 mA cm⁻² the measured slope reads 164 instead of 118 mV per decade. Calculated from Tafel kinetics with a resistance in series, not measured.</figcaption></figure></div>
<section class="band" id="work"><h2>Methods, tested on known answers</h2><p class="lead">Three studies from my open toolkit. All use simulated data, because only then is the right answer known.</p>
{"".join(f'<a class="case" href="{h}"><div><h3>{t}</h3><span class="kind">Simulated data, public code</span></div><p class="big">{b}</p></a>' for h, t, b in cases)}</section>
<section class="band two"><h2>Open software</h2><div><p><a href="https://pooriamn.github.io/electrochem-toolkit/">Electrochemical Engineering Toolkit</a> is a Python package for calculations I keep needing: impedance fitting, electrolyser and flow battery models, corrosion and Tafel analysis. The equations and assumptions are written down, and the results that matter have tests.</p><p>Two more studies ask <a href="{KIT}/tree/main/studies/eis-inverse">when impedance data justify a constant-phase element</a> and <a href="{KIT}/tree/main/studies/electrothermal-stack">where the heat goes in an electrolyser stack</a>. <a href="{KIT}">Source on GitHub</a>, version 0.5.0, MIT licence.</p></div></section>
<section class="band two" id="papers"><h2>Papers</h2><div>{table(["Paper", "Journal"], [[f'<a href="https://doi.org/{x["doi"]}">{e(x["title"])}</a>' + (" (first author)" if x["first"] else ""), f'{e(x["journal"])}, {x["year"]}'] for x in lead], "Selected papers")}<p style="margin-top:1rem"><a href="publications/">All papers, by subject</a></p></div></section>
<section class="band two" id="about"><h2>About</h2><div><p>I started in polymer engineering, with protective coatings and petrochemical operations, before a PhD in analytical chemistry. Since then I've worked for more than ten years on electrochemical energy: water electrolysis, flow batteries, fuel cells and storage, in universities and in industry.</p><p>My work connects things that often sit apart: the chemistry of an electrode, the rig that tests it, the analysis of the data and the plant it is meant for. I write software where a calculation or a record has to be right every time.</p><p>I photograph architecture, mostly in black and white. The pictures have a home of their own, <a href="https://stillmark.art/">Stillmark</a>.</p></div></section>
<section class="band two" id="contact"><h2>Contact</h2><div><p>I'm glad to talk about electrolysis, flow batteries, corrosion, impedance or lab software. LinkedIn is the quickest way to reach me.</p><ul class="links"><li><span>LinkedIn</span><a rel="me" href="https://uk.linkedin.com/in/pooriamn">in/pooriamn</a></li><li><span>GitHub</span><a rel="me" href="https://github.com/pooriamn">pooriamn</a></li><li><span>ORCID</span><a rel="me" href="https://orcid.org/0000-0002-3049-3120">0000-0002-3049-3120</a></li><li><span>Scholar</span><a rel="me" href="https://scholar.google.com/citations?user=SaiB5-8AAAAJ">Google Scholar</a></li></ul></div></section>"""
    ld = [{"@type": "ProfilePage", "url": SITE, "name": "Pooria Moozarm Nia", "dateModified": UPDATED, "inLanguage": "en-GB", "mainEntity": PERSON}, {"@type": "WebSite", "url": SITE, "name": "Pooria Moozarm Nia", "inLanguage": "en-GB"},
          {"@type": "SoftwareSourceCode", "name": "Electrochemical Engineering Toolkit", "codeRepository": KIT, "programmingLanguage": "Python", "version": "0.5.0", "license": "https://opensource.org/licenses/MIT", "identifier": "https://doi.org/10.5281/zenodo.24407002", "author": {"@id": ID}}]
    return page("", "Pooria Moozarm Nia | Principal Scientist and electrochemist, London", "Principal Scientist and electrochemist in London. Energy materials, water electrolysis, flow batteries, corrosion and scientific software, with studies you can check.", body, ld, "", "profile")


def tafel():
    T = F["tafel"]
    names = {"raw, 10–50 mA cm⁻²": "Raw data, 10 to 50 mA cm⁻²", "raw, 1–10 mA cm⁻²": "Raw data, 1 to 10 mA cm⁻²", "85 % iR compensated": "85 % compensated by the instrument", "iR corrected, Ru 5 % high": "Corrected afterwards, resistance 5 % too high", "Tafel slope plot plateau": "Plateau of the slope plot", "Butler–Volmer fit, Ru free": "Fit of the whole sweep"}
    fig = """<figure><svg class="plot" id="tafel" role="img" aria-labelledby="tt"><title id="tt">Tafel plot of the simulated sweep with the chosen window, the fitted line and the true line</title></svg>
<div class="dial"><label for="t0">Window starts at</label><input id="t0" type="range" min="-2" max="1.4" step="0.05" value="1"><output id="t0o" for="t0"></output><label for="t1">Width</label><input id="t1" type="range" min="0.3" max="1.5" step="0.1" value="0.7"><output id="t1o" for="t1"></output></div>
<p class="read needs" id="tout" aria-live="polite"></p>
<div class="filter" style="margin:1rem 0 0"><button type="button" data-set="1,0.7">10 to 50</button><button type="button" data-set="0,1">1 to 10</button><button type="button" data-set="-1,1">0.1 to 1</button></div>
<figcaption>Choose a window as you would on your own data. The line is a least-squares fit in your browser to the sweep that the study simulated.</figcaption></figure>"""
    return study("tafel", "One sweep, six Tafel slopes", "A Tafel slope is often quoted to the nearest millivolt and then used to argue for a mechanism. How much of it comes from the analysis?", "tafel-analysis", [
        ("Question", "<p>How far do common choices in the analysis move the slope, when the right answer is known?</p>"),
        ("Method", f"<p>One simulated hydrogen evolution sweep: Butler–Volmer kinetics with a true slope of {T['true_slope']} mV per decade, 2 Ω cm² of ohmic resistance, a charging current and 1 percent noise. The same sweep is analysed in six ways that appear in papers.</p>"),
        ("Try it", fig),
        ("Result", table(["Method", "Slope, mV/dec", "R² of the line"], [[names[m], f"{s:.0f}" if "plateau" not in m and "Butler" not in m else f"{s:.1f}", f"{r:.4f}".rstrip("0") if r else "no line"] for m, s, r in T["methods"]], "Six analyses of one sweep", (1, 2)) + "<p>R² gave no warning. The line with twice the true slope still had 0.989. A plot of the local slope shows the fault at once, because the uncorrected curve never settles.</p>"),
        ("What I would report", "<ul><li>the corrected slope plot and the current range of its plateau</li><li>how the resistance was measured, and the scan rate</li><li>no single number when there is no plateau</li></ul>"),
        ("Where it stops", '<div class="limits"><p>The reaction has a single step and the slope is constant. Real hydrogen evolution on nickel has coverage effects, bubbles and a catalyst that can change during the sweep. A slope that moves with potential can then be real.</p></div>')],
        "A simulated hydrogen evolution sweep analysed six ways. The best-looking straight line doubled the Tafel slope, with R² of 0.989.")


def corrosion():
    C, M = F["corrosion"], [("Tafel extrapolation", "Tafel extrapolation"), ("LPR, B = 26 mV", "Polarisation resistance, B = 26 mV"), ("LPR, B from Tafel fit", "Polarisation resistance, B from the scan"), ("mixed-potential fit", "Fit of the whole curve")]
    fig = '<figure><svg class="plot" id="corr" role="img" aria-labelledby="ct"><title id="ct">Estimated corrosion rate divided by the true rate for four methods in three cases. The numbers are in the table.</title></svg><p class="needs"></p><figcaption>Circle: deaerated acid. Square: aerated chloride. Diamond: the same chloride in poorly conducting water. The thick line is the true rate. Half and double lie equally far from it.</figcaption></figure>'
    return study("corrosion", "Corrosion rate from a polarisation scan", "The scan takes twenty minutes and the software gives a rate in seconds. Most of the error comes in at that last step.", "corrosion", [
        ("Question", "<p>When can Tafel extrapolation and polarisation resistance be trusted on carbon steel?</p>"),
        ("Method", f"<p>Simulated scans of three cases with a known corrosion current: deaerated acid ({C['true']['A']} µA cm⁻²), aerated chloride ({C['true']['B']} µA cm⁻²), and the same chloride with 800 Ω cm² of solution resistance. Four common estimates are made from each scan.</p>"),
        ("Result", fig + table(["Estimate divided by the true rate", "Acid", "Aerated", "Low conductivity"], [[t, *(f"{C['ratio'][k][m]:.2f}" for k in "ABC")] for m, t in M], "The same numbers", (1, 2, 3)) + "<p>In aerated water the steel corrodes about as fast as oxygen can reach it. A straight line through that branch has no kinetic meaning, and the fitted slope of more than a volt per decade gives it away.</p><p>The 1.17 in the last column looks acceptable, but it comes from two errors that partly cancel. I would not rely on it.</p>"),
        ("What helps", "<ul><li>measure the solution resistance and take it off before using the formula</li><li>check whether the cathodic branch is limited by transport</li><li>fit the whole curve when either is in doubt</li></ul>"),
        ("Where it stops", '<div class="limits"><p>Uniform corrosion only. Pitting, films, galvanic contact and changes over days are not in the model. The study makes no comparison with mass loss on real steel.</p></div>')],
        "Four ways to read a corrosion rate from simulated polarisation scans of carbon steel. The quick method was off by up to a factor of two.")


def flow():
    B = F["flow"]
    d = B["fade"]
    fig = f"""<figure><svg class="plot" id="flow" role="img" aria-labelledby="ft"><title id="ft">Net energy per cycle against flow. It rises to a maximum near 115 millilitres per minute and falls as the pumps take over.</title></svg>
<div class="dial"><label for="fq">Flow</label><input id="fq" type="range" min="0" max="{len(B['sweep']) - 1}" step="1" value="3"><output id="fqo" for="fq"></output></div><p class="read needs" id="fout" aria-live="polite"></p><figcaption>Calculated for a 100 cm² all-vanadium cell at 100 mA cm⁻².</figcaption></figure>
<details><summary>All points as a table</summary>{table(["Flow, mL/min", "Cell efficiency, %", "Net energy, Wh"], [[f"{a:.0f}", f"{b:.1f}", f"{c:.2f}"] for a, b, c in B["sweep"]], "Flow, efficiency and net energy", (1, 2))}</details>"""
    return study("flow-battery", "How hard to pump a flow battery", "Two questions come up whenever a flow cell goes on test. How much electrolyte should we pump, and is the lost capacity coming back?", "flow-battery", [
        ("Question", "<p>Which flow gives the most useful energy, and when does remixing the tanks restore the capacity?</p>"),
        ("Method", "<p>A model with one well-mixed volume on each side, simple enough to check each term by hand. It counts kinetics, mass transfer, pumping, crossover and, if wanted, hydrogen evolution. The worked example is all-vanadium; the chemistry can be exchanged.</p>"),
        ("Best flow", fig + "<p>The efficiency of the cell hardly changes over the whole range. Judged by that number alone, there would be no reason to choose one flow over another.</p>"),
        ("Does it come back?", table(["Case", "Cycle 1", "Cycle 80", "After remixing"], [["Crossover only", *(f"{d['crossover only'][k]:.2f}" for k in ("cycle1_Ah", "cycle80_Ah", "after_remix_Ah"))], ["Crossover and 0.2 % hydrogen", *(f"{d['crossover + 0.2 % H2'][k]:.2f}" for k in ("cycle1_Ah", "cycle80_Ah", "after_remix_Ah"))]], "Discharge capacity in Ah", (1, 2, 3)) + "<p>With crossover alone, the material is only in the wrong tank, and remixing brings all of it back. A little hydrogen evolution changes that. The fade looks slower at first, and remixing then makes the capacity worse. Such a cell needs its oxidation state corrected as well.</p>"),
        ("Where it stops", '<div class="limits"><p>No gradients along the electrode, no water transfer, no temperature effect on diffusion and no plating. The constants are illustrative and not fitted to a certain membrane.</p></div>')],
        "A flow battery model that counts the pumps: best net energy near 115 mL per minute, and why remixing sometimes makes the capacity worse.")


def publications():
    papers = P["papers"]
    n, conf, first = sum(x["kind"] == "journal" for x in papers), sum(x["kind"] == "conference" for x in papers), sum(x["first"] for x in papers)
    topics = [t for t in ("Flow batteries and membranes", "Corrosion and coatings", "Electrode materials and catalysis", "Sensors", "Other materials") if any(x["topic"] == t for x in papers)]
    years = sorted({x["year"] for x in papers}, reverse=True)
    row = lambda x: f'<li data-t="{x["topic"]}"><a href="https://doi.org/{e(x["doi"])}">{e(x["title"])}</a><span>{e(x["journal"])}{", first author" if x["first"] else ""}{", conference paper" if x["kind"] == "conference" else ""}</span></li>'
    body = f"""<article><header><h1>Papers</h1><p>{n} journal papers and {conf} conference paper, {min(years)} to {max(years)}. First author of {first}.</p></header>
<div class="filter" role="group" aria-label="Subject" hidden><button type="button" data-t="" aria-pressed="true">All</button>{"".join(f'<button type="button" data-t="{t}" aria-pressed="false">{t}</button>' for t in topics)}</div>
<p id="count" aria-live="polite">{len(papers)} papers</p>
<div class="pubs">{"".join(f'<section><h2>{y}</h2><ul>{"".join(row(x) for x in papers if x["year"] == y)}</ul></section>' for y in years)}</div>
<p style="margin:2.5rem 0">Checked against a citation index on 31 December 2026. <a href="https://scholar.google.com/citations?user=SaiB5-8AAAAJ">Google Scholar</a> and <a href="https://orcid.org/0000-0002-3049-3120">ORCID</a> have the current lists.</p></article>"""
    ld = [{"@type": "CollectionPage", "name": "Papers by Pooria Moozarm Nia", "url": SITE + "publications/", "about": {"@id": ID}, "hasPart": [{"@type": "ScholarlyArticle", "headline": x["title"], "sameAs": "https://doi.org/" + x["doi"], "datePublished": str(x["year"]), "isPartOf": {"@type": "Periodical", "name": x["journal"]}} for x in papers]}, {"@type": "Person", "@id": ID, "name": "Pooria Moozarm Nia", "url": SITE}]
    return page("publications/", "Papers | Pooria Moozarm Nia", f"{n} journal papers by Pooria Moozarm Nia on flow batteries, membranes, corrosion, coatings, electrode materials and sensors.", body, ld, "publications")


def main():
    pages = {"index.html": home(), "tafel/index.html": tafel(), "corrosion/index.html": corrosion(), "flow-battery/index.html": flow(), "publications/index.html": publications(),
             "404.html": page("404.html", "Page not found | Pooria Moozarm Nia", "This page does not exist.", '<article><header><h1>This page does not exist</h1><p><a href="/">Go to the start page</a></p></header></article>', [])}
    for name, text in pages.items():
        (ROOT / name).parent.mkdir(exist_ok=True)
        (ROOT / name).write_text(text, "utf-8")
    urls = [SITE + n.removesuffix("index.html") for n in pages if n != "404.html"] + [SITE + "electrochem-toolkit/"]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc>" + (f"<lastmod>{UPDATED}</lastmod>" if "toolkit" not in u else "") + "</url>\n" for u in urls) + "</urlset>\n", "utf-8")
    print(len(pages), "pages")


if __name__ == "__main__": main()
