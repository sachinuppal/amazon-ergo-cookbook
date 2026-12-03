"""Grade completed outputs and build a transparent local video results page."""
import html
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
MODELS=['amazon-ergo-1.0','gpt-6.2-astra','gpt-6.2-sol']
LABELS={'amazon-ergo-1.0':'Amazon Ergo 1.0','gpt-6.2-astra':'GPT-6.2 Astra','gpt-6.2-sol':'GPT-6.2 Sol'}
TASKS={'01-cart':('Fix the shopping cart','solution.py','grade_cart.py'),
       '02-ledger':('Reconcile the ledger','answer.json','grade_ledger.py'),
       '03-interface':('Build Launch Budget','index.html','grade_interface.cjs')}
smoke_path=ROOT/'ergo-smoke-console-key.json'
if not smoke_path.exists():smoke_path=ROOT/'ergo-smoke-after-activation.json'
if not smoke_path.exists():smoke_path=ROOT/'ergo-smoke-documented-route.json'
if not smoke_path.exists():smoke_path=ROOT/'ergo-smoke-after-upgrade.json'
if not smoke_path.exists():smoke_path=ROOT/'ergo-smoke-responses.json'
smoke=json.loads(smoke_path.read_text()) if smoke_path.exists() else None
ergo_access_failed=bool(smoke and not smoke.get('smoke_test_passed'))
ergo_note=('The owner completed the paid-plan upgrade with a US$20 monthly spend limit; AWS reports PAID / ACTIVE. The fresh Responses smoke test still returned HTTP 400 Operation not allowed, and model availability remains NOT_AUTHORIZED. Ergo has produced no benchmark output and has no quality score. Earlier failures remain preserved separately.' if ergo_access_failed and smoke_path.name=='ergo-smoke-after-upgrade.json' else 'Ergo access remains unverified. See the dated smoke-test records and current setup status; a successful sign-in or plan change alone does not prove model invocation.')
access_path=ROOT/'aws-advanced-access-check.json'
if access_path.exists():
    access=json.loads(access_path.read_text())
    if not access.get('advanced_features_activated'):
        ergo_note=('The console requested Advanced Features, but AWS documentation lists Bedrock as supported in the new experience. Activation is not an established remedy. Model authorization and usable quota require clarification; see SETUP-STATUS.md in the repository root. Historical console observations remain in aws-advanced-access-check.json.')
if ergo_access_failed and smoke_path.name=='ergo-smoke-documented-route.json':
    ergo_note=('The project is PAID / ACTIVE. A user-requested verification of the documented Responses route returned HTTP 400; that attempt’s error body was not captured. Fresh reads show NOT_AUTHORIZED and applied Ergo quota 0. AWS documentation and the console message require clarification; Advanced Features is not an established fix and remains inactive. Ergo has no benchmark output or quality score. See ergo-smoke-documented-route.json and the repository’s docs/test-ergo.md.')
if ergo_access_failed and smoke_path.name=='ergo-smoke-after-activation.json':
    ergo_note=('The owner activated Advanced Features and a fresh project session removed the Bedrock console gate. The post-activation Responses probe still returned HTTP 400; its error body was not captured. Model authorization remains NOT_AUTHORIZED and applied quota 0. The old plan API now returns ResourceNotFoundException, so earlier Paid / Active readings are historical. Ergo has no benchmark output or quality score. See ergo-smoke-after-activation.json and SETUP-STATUS.md in the repository root.')
if ergo_access_failed and smoke_path.name=='ergo-smoke-console-key.json':
    ergo_note=('A fresh console-generated short-term key returned HTTP 400 Operation not allowed. Ergo remains NOT_AUTHORIZED with applied quota 0. The authorized 100,000-token quota request was rejected against the default 10,000,000. A Basic Support case under Account Activation / Bedrock Allowlisting is submitted and Work in progress. No Ergo benchmark output or quality score exists. See ergo-smoke-console-key.json and SETUP-STATUS.md.')
rows=[]
for task,(title,filename,grader) in TASKS.items():
    for model in MODELS:
        p=ROOT/'results'/model/task
        row=dict(model=model,model_label=LABELS[model],task=task,title=title,status='pending',passed=None,total=None)
        if model=='amazon-ergo-1.0' and ergo_access_failed:
            row['status']='not_run_access_error'
        if (p/'run.json').exists():
            run=json.loads((p/'run.json').read_text())
            row.update(status=run['status'],usage=run.get('usage'))
            if isinstance(run.get('elapsed_seconds'),(int,float)):
                row['elapsed_seconds']=run['elapsed_seconds']
            if run['status']=='completed':
                if not (p/'grade.json').exists():
                    command=([sys.executable,'-I'] if grader.endswith('.py') else ['node'])
                    command += [str(ROOT/'scripts'/grader),str(p/filename)]
                    checked=subprocess.run(command,capture_output=True,text=True,timeout=90)
                    if checked.returncode:
                        row.update(status='grading_error',error=checked.stderr[-1200:])
                    else:
                        (p/'grade.json').write_text(checked.stdout)
                if (p/'grade.json').exists():
                    grade=json.loads((p/'grade.json').read_text())
                    row.update(passed=grade['passed'],total=grade['total'],failures=[c for c in grade['checks'] if not c['passed']])
        rows.append(row)

ergo_rows=[r for r in rows if r['model']=='amazon-ergo-1.0']
if any(r['status']=='completed' for r in ergo_rows):
    ergo_note=f"Ergo produced {sum(r['status']=='completed' for r in ergo_rows)} completed benchmark outputs. The table reports each task separately; earlier access failures are historical. See run.json beside each output for exact model, transport, settings and usage."

(ROOT/'results-summary.json').write_text(json.dumps(rows,indent=2))
md=['# Recorded comparison results','',
    'One response per model/task; no repair turns. Setup/access failures are not quality scores.','',
    '| Task | Model | Checks passed | Elapsed seconds |','| --- | --- | ---: | ---: |']
for r in rows:
    score=f"{r['passed']}/{r['total']}" if r['passed'] is not None else r['status']
    md.append(f"| {r['title']} | {r['model_label']} | {score} | {r.get('elapsed_seconds','—')} |")
md += ['', 'Scores measure the automated requirements only. Interface appearance should be judged separately from the screenshots and live interaction. Different transports, client overhead, retries, caching and provider load prevent these timings from establishing model-speed rankings. A single sample cannot establish reliability or a general winner.', '',
       ergo_note, '',
       '## Interpretation','',
       'Astra and Sol tied on the cart and ledger checks. Astra’s interface contains duplicate DOM IDs (spent, filter, reset) shared by SVG symbols and interactive elements. Its JavaScript targets the symbols, leaving the visible spent value blank and the ledger empty. Many failed checks cascade from this root cause; they are not 17 independent defects. The original generated output is preserved.', '',
       'Sol passed all measured functional checks. Visual inspection still found its total-spent number wrapping onto a second line at 390px width. Functional test success does not establish visual polish.', '',
       'The mobile-initial.png screenshots use fresh browser storage. mobile.png records the state after the interaction test sequence; Astra’s broken reset means that state differs from its initial state.', '',
       '## Notable failures','']
for r in rows:
    for f in r.get('failures',[]):
        md.append(f"- {r['model_label']} / {r['title']}: {f['name']} — {f.get('detail',json.dumps(f.get('actual')))}")
(ROOT/'RESULTS.md').write_text('\n'.join(md)+'\n')

cards=[]
for task,(title,_,_) in TASKS.items():
    cells=[]
    for r in [x for x in rows if x['task']==task]:
        status_labels={'not_run_access_error':'Not run','request_failed':'Request failed','incomplete':'Incomplete','invalid_output':'Invalid output','grading_error':'Grading error','started':'Unfinished'}
        score=f"{r['passed']}<span>/{r['total']}</span>" if r['passed'] is not None else status_labels.get(r['status'],'Pending')
        time=f"{r['elapsed_seconds']:.1f}s observed" if 'elapsed_seconds' in r else ('Smoke test: access unresolved' if r['status']=='not_run_access_error' else 'Awaiting model access')
        image=''
        pic=ROOT/'results'/r['model']/task/'desktop.png'
        if pic.exists():
            rel=pic.relative_to(ROOT).as_posix()
            mobile=rel.replace('desktop.png','mobile-initial.png' if (pic.parent/'mobile-initial.png').exists() else 'mobile.png')
            image=f'<a href="{rel}"><img src="{rel}" alt="{html.escape(r["model_label"])} desktop output"></a><p><a href="{mobile}">Mobile screenshot</a> · <a href="results/{r["model"]}/{task}/index.html">Open app</a></p>'
        details=''.join(f'<li>{html.escape(f["name"])}</li>' for f in r.get('failures',[]))
        if task=='03-interface' and r['model']=='gpt-6.2-astra' and r['passed'] is not None:
            details='<li>Duplicate SVG/control IDs break the visible total, filtering and reset. Several failures share this cause.</li>'
        if task=='03-interface' and r['model']=='gpt-6.2-sol' and r['passed'] is not None:
            details='<li>All measured functional checks passed. Mobile visual issue: the spent number wraps.</li>'
        if not details and r['passed'] is not None:details='<li>All measured requirements passed.</li>'
        cells.append(f'<article><h3>{r["model_label"]}</h3><div class="score">{score}</div><p>{time}</p>{image}<ul>{details}</ul></article>')
    prompt=(ROOT/'prompts'/f'{task}.txt').read_text()
    cards.append(f'<section><div class="eyebrow">EXPERIMENT {task[:2]}</div><h2>{title}</h2><div class="grid">{"".join(cells)}</div><details><summary>Exact prompt</summary><pre>{html.escape(prompt)}</pre></details></section>')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Three models. Three practical tests.</title>
<style>body{margin:0;background:#f4f2eb;color:#192924;font:16px/1.6 system-ui,sans-serif}main{max-width:1400px;margin:auto;padding:48px 32px}h1{font-size:clamp(40px,6vw,76px);line-height:1.03;letter-spacing:-3px;max-width:900px;margin:14px 0 26px}h2{font-size:32px;letter-spacing:-1px;margin:8px 0 24px}h3{font-size:21px;margin:0 0 12px}.intro{max-width:850px;color:#52615a}.eyebrow{font-size:12px;letter-spacing:2px;font-weight:700;color:#347c57}section{margin-top:64px;border-top:1px solid #cbd3ca;padding-top:30px}.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}article{background:#fff;border:1px solid #d8ded6;border-radius:18px;padding:24px;overflow:hidden}.score{font-size:52px;font-weight:750;line-height:1.2}.score span{font-size:25px;color:#8a968e}article p{font-size:14px;color:#627168}img{display:block;width:100%;border:1px solid #ddd;border-radius:8px}a{color:#216442}details{margin-top:20px}summary{cursor:pointer}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:24px;background:#e9ece5;border-radius:12px;font:13px/1.6 monospace}.notice{background:#e3eadc;padding:20px 24px;border-radius:12px;max-width:900px;margin-top:26px}footer{margin-top:60px;font-size:13px;color:#627168}@media(max-width:850px){main{padding:24px 18px}.grid{grid-template-columns:1fr}h1{letter-spacing:-1px}}</style>
<main><div class="eyebrow">CODEX MODEL LAB · 03 DECEMBER 2026</div><h1>Three models.<br>Three practical tests.</h1><p class="intro">Exact prompts, recorded outputs and independent functional checks. One response each. No tool use. No repair turns. A small demonstration, not a universal model ranking.</p><div class="notice">Ergo is pending routing permission and successful model access. AWS sign-in succeeded; inference access is a separate check. Pending is not a performance score.</div>'''+''.join(cards)+'''<footer>Latency includes client and service overhead. Do not interpret these single observations as controlled speed measurements. API token costs and subscription usage are not directly comparable. <a href="README.md">Methodology</a> · <a href="RESULTS.md">Results</a></footer></main></html>'''
page=page.replace('Ergo is pending routing permission and successful model access. AWS sign-in succeeded; inference access is a separate check. Pending is not a performance score.',html.escape(ergo_note))
(ROOT/'comparison.html').write_text(page)
print(json.dumps(rows,indent=2))
