"""Record an assistant-operated simulated SQL workspace against a real MySQL lab."""
import os, json, time
from pathlib import Path
import mysql.connector
from playwright.sync_api import sync_playwright

OUT=Path("evidence"); OUT.mkdir(exist_ok=True)
db=mysql.connector.connect(host="127.0.0.1",user="root",password=os.environ["MYSQL_PWD"],database="fraud_portfolio")
queries=[
("Verify database engine and imported records","SELECT VERSION() AS mysql_version,\n       (SELECT COUNT(*) FROM accounts) AS accounts,\n       (SELECT COUNT(*) FROM transactions) AS transactions;"),
("Review transaction volumes and payment exposure","SELECT channel, COUNT(*) AS transactions,\n       SUM(amount_usd) AS total_amount\nFROM transactions\nGROUP BY channel\nORDER BY channel;"),
("Screen ACH and wire payments for high-value review","SELECT transaction_id, account_id, channel, amount_usd\nFROM transactions\nWHERE channel IN ('ACH', 'WIRE')\nORDER BY amount_usd DESC\nLIMIT 10;"),
("Check repeated payments: same account, payee and amount","SELECT account_id, channel, beneficiary_id, amount_usd,\n       COUNT(*) AS occurrences\nFROM transactions\nGROUP BY account_id, channel, beneficiary_id, amount_usd\nHAVING COUNT(*) > 1\nORDER BY occurrences DESC, account_id LIMIT 10;"),
("Investigate the selected account's recent transactions","SELECT transaction_id, timestamp_utc, channel,\n       amount_usd, beneficiary_id, country_code\nFROM transactions\nWHERE account_id = 'ACC-00710'\nORDER BY timestamp_utc DESC LIMIT 10;"),
("Retrieve the specific payment for manual review","SELECT transaction_id, account_id, channel, amount_usd,\n       beneficiary_id, country_code, timestamp_utc\nFROM transactions\nWHERE transaction_id = 'TXN-027706';")
]
HTML="""<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;background:#101827;color:#e1ebfa;font:20px Arial,sans-serif}header{height:75px;display:flex;align-items:center;gap:20px;padding:0 25px;border-bottom:1px solid #415471;background:#101b2d}.logo{background:#2456bd;color:white;padding:12px;border-radius:7px;font-weight:bold}header strong{font-size:25px}header small{margin-left:auto;color:#b4cbf0;font-size:16px}nav{height:47px;background:#1a293d;padding:12px 24px;color:#adbed8;word-spacing:18px;font-size:17px}.toolbar{height:72px;background:#22344c;border-bottom:1px solid #405672;display:flex;align-items:center;gap:14px;padding:0 24px}button{font:inherit;color:#edf3ff;background:#2e425d;border:1px solid #5a7293;border-radius:5px;padding:9px 16px;cursor:pointer}button:hover{background:#3d5c86}#run{background:#2456bd}#connection{margin-left:auto;color:#98e6b2;font-size:17px}.layout{display:grid;grid-template-columns:290px 1fr;height:calc(100vh - 258px)}aside{background:#17253a;padding:22px 18px;border-right:1px solid #405672}aside h3{font-size:15px;letter-spacing:1px;color:#a0b5d3}aside div{padding:12px;border-radius:5px;cursor:pointer}aside div:hover,aside .active{background:#284d80}aside p{font-size:17px;line-height:1.55;color:#b8c9e0;border-top:1px solid #405672;padding-top:20px}.main{display:flex;min-width:0;flex-direction:column}.tab{padding:12px 20px;background:#1d2e45;border-bottom:1px solid #405672;color:#b8d1ff;font-size:17px}.editor{height:320px;display:flex;background:#111c2c;flex-shrink:0}.gutter{width:63px;background:#162236;color:#7e94b1;padding:17px 15px;text-align:right;font:21px/34px monospace;white-space:pre}.editor textarea{background:transparent;border:0;outline:0;color:#a9d0ff;padding:17px 20px;font:21px/34px monospace;resize:none;width:100%;white-space:pre;tab-size:4}.bar{padding:11px 18px;background:#263952;border-top:1px solid #4d6382;display:flex;justify-content:space-between;font-size:17px}.grid{flex:1;overflow:auto;background:#142238}table{border-collapse:collapse;width:100%;font:17px/1.4 monospace;white-space:nowrap}th,td{padding:11px 12px;border-right:1px solid #344a64;border-bottom:1px solid #344a64;text-align:left}th{position:sticky;top:0;background:#2c415e;color:#cce1ff}tr:nth-child(even){background:#1b2e48}tr.selected{background:#2b528d}.empty{padding:23px;color:#a0b5d3}.status{height:40px;background:#1a2a41;padding:9px 18px;font-size:16px;color:#b4cef7}footer{height:64px;border-top:1px solid #405672;display:flex;align-items:center;gap:18px;padding:0 24px;background:#101b2d;font-size:19px}footer b{background:#2456bd;padding:8px 13px;border-radius:5px}footer small{margin-left:auto;color:#9cb3d6;font-size:15px}.cursor{position:fixed;pointer-events:none;z-index:99;width:25px;height:31px;filter:drop-shadow(2px 2px 2px #000);left:800px;top:140px}.modal{position:fixed;inset:0;background:#070d18bb;display:none;align-items:center;justify-content:center}.dialog{width:610px;background:#1d304a;padding:28px;border:1px solid #637eaa;border-radius:10px}.dialog h2{margin:0 0 16px}.dialog p{line-height:1.5;color:#c5d5ed}.case{display:none;position:fixed;right:30px;top:205px;width:660px;background:#1b2e48;border:1px solid #6785b3;border-radius:8px;padding:25px;box-shadow:0 10px 40px #000a}.case h2{margin-top:0}.case label{display:block;color:#b6ccec;margin:14px 0 8px}.case textarea,.case select{width:100%;background:#101d30;color:#e1ebfa;border:1px solid #5b7495;font:19px/1.5 Arial;padding:10px;border-radius:5px}.case textarea{height:220px;resize:none}.case small{display:block;color:#a9bedc;margin:12px 0}.case span{color:#98e6b2;margin-left:15px}
</style></head><body><header><div class="logo">SQL</div><strong>Banking Fraud Investigation Lab</strong><small>SIMULATED WORKSPACE · LIVE MYSQL 8.4 · SYNTHETIC DATA</small></header><nav>File Edit View Query Database Tools Help</nav><div class="toolbar"><button id="connect">Connect</button><button id="new">＋ New query</button><button id="run">▶ Execute SQL</button><button id="casebtn">Case notes</button><span id="connection">Not connected</span></div><div class="layout"><aside><h3>DATABASE EXPLORER</h3><div id="schema">▸ fraud_portfolio</div><section id="tables" hidden><div id="accounts">▦ accounts</div><div id="transactions">▦ transactions</div></section><p><b>Investigation scope</b><br>Fictional banking records only.<br><br>Screening indicators require human verification.</p></aside><div class="main"><div class="tab" id="tab">Query 1 · SQL editor</div><div class="editor"><div class="gutter" id="lines">1</div><textarea id="sql" spellcheck="false"></textarea></div><div class="bar"><b>Result grid</b><span id="count">No query executed</span></div><div class="grid" id="grid"><div class="empty">Connect to MySQL and execute a query.</div></div><div class="status" id="status">Ready</div></div></div><footer><b id="step">01 / 07</b><span id="caption">Connect to the isolated MySQL lab.</span><small>DIANCA JONES · PORTFOLIO LAB</small></footer><div class="modal" id="modal"><div class="dialog"><h2>Connect to database</h2><p>MySQL Community Server<br>GitHub Actions · isolated lab<br>Database: fraud_portfolio<br>Synthetic data only</p><button id="confirm">Connect</button></div></div><div class="case" id="case"><h2>Investigation record</h2><div>CASE-F001 · TXN-027706 · ACC-00710</div><label>Priority</label><select id="priority"><option>Unassigned</option><option>High — manual review</option></select><label>Evidence and recommended action</label><textarea id="notes"></textarea><small>Fictional review recommendation; no real account action.</small><button id="save">Save case</button><span id="saved"></span></div><svg class="cursor" id="cursor" viewBox="0 0 25 31"><path d="M2 1L2 26L8 20L14 29L18 27L13 17L24 17Z" fill="white" stroke="#101827" stroke-width="2"/></svg><script>
const el=x=>document.getElementById(x);let q=1,connected=false;document.addEventListener('mousemove',e=>{el('cursor').style.left=e.clientX+'px';el('cursor').style.top=e.clientY+'px'});el('sql').oninput=()=>el('lines').textContent=el('sql').value.split('\\n').map((x,i)=>i+1).join('\\n');el('connect').onclick=()=>el('modal').style.display='flex';el('confirm').onclick=async()=>{let v=await connectDB();connected=true;el('modal').style.display='none';el('connection').textContent='● Connected · MySQL '+v;el('schema').textContent='▾ fraud_portfolio';el('tables').hidden=false;el('status').textContent='Connected to live MySQL service'};el('transactions').onclick=()=>{el('transactions').classList.add('active');el('status').textContent='Selected transactions table'};el('new').onclick=()=>{q++;el('tab').textContent='Query '+q+' · SQL editor';el('sql').value='';el('lines').textContent='1';el('grid').innerHTML='<div class="empty">Ready for query.</div>';el('count').textContent='No query executed'};const esc=x=>String(x??'NULL').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');el('run').onclick=async()=>{if(!connected)return;el('status').textContent='Executing against MySQL…';el('count').textContent='Running query…';try{const r=await executeSQL(el('sql').value);el('grid').innerHTML='<table><thead><tr><th>#</th>'+r.cols.map(x=>'<th>'+esc(x)+'</th>').join('')+'</tr></thead><tbody>'+r.rows.map((row,i)=>'<tr><td>'+(i+1)+'</td>'+row.map(x=>'<td>'+esc(x)+'</td>').join('')+'</tr>').join('')+'</tbody></table>';el('grid').querySelectorAll('tbody tr').forEach(x=>x.onclick=()=>{el('grid').querySelectorAll('tr').forEach(y=>y.classList.remove('selected'));x.classList.add('selected')});el('count').textContent=r.rows.length+' row(s) · '+r.ms+' ms';el('status').textContent='✓ Query completed successfully · MySQL'}catch(e){el('status').textContent='Query failed: '+e}};el('casebtn').onclick=()=>el('case').style.display='block';el('save').onclick=async()=>{await saveRecord({priority:el('priority').value,notes:el('notes').value});el('saved').textContent='✓ Saved to evidence'};
</script></body></html>"""
results=[]
def execute(q):
    t=time.perf_counter()
    cur=db.cursor()
    cur.execute(q)
    cols=list(cur.column_names)
    rows=[[str(v) if v is not None else None for v in row] for row in cur.fetchall()]
    cur.close()
    r={"cols":cols,"rows":rows,"ms":round((time.perf_counter()-t)*1000,2)}
    results.append({"sql":q,**r})
    return r
def connect():
    c=db.cursor();c.execute("SELECT VERSION()");v=c.fetchone()[0];c.close();return v
def save(record):
    (OUT/"walkthrough_case.json").write_text(json.dumps(record,indent=2))
def step(page,n,caption):
    page.evaluate("([n,t])=>{document.getElementById('step').textContent=String(n).padStart(2,'0')+' / 07';document.getElementById('caption').textContent=t}",[n,caption])
def click(page,sel):
    b=page.locator(sel).bounding_box()
    page.mouse.move(b["x"]+b["width"]/2,b["y"]+b["height"]/2,steps=20)
    page.wait_for_timeout(300)
    page.mouse.click(b["x"]+b["width"]/2,b["y"]+b["height"]/2)
    page.wait_for_timeout(350)
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,args=["--no-sandbox"])
    ctx=browser.new_context(viewport={"width":1920,"height":1080},record_video_dir=str(OUT/"recording"),record_video_size={"width":1920,"height":1080})
    page=ctx.new_page()
    page.expose_function("connectDB",connect)
    page.expose_function("executeSQL",execute)
    page.expose_function("saveRecord",save)
    page.set_content(HTML)
    page.wait_for_timeout(3000)
    click(page,"#connect");page.wait_for_timeout(2000);click(page,"#confirm")
    page.wait_for_function("document.getElementById('connection').textContent.includes('MySQL')")
    click(page,"#transactions")
    for i,(caption,query) in enumerate(queries):
        step(page,i+1,caption)
        if i: click(page,"#new")
        click(page,"#sql")
        page.locator("#sql").press_sequentially(query,delay=45)
        page.wait_for_timeout(1600)
        click(page,"#run")
        page.wait_for_function("document.getElementById('status').textContent.includes('completed successfully')")
        if i in (2,3,5): click(page,"#grid tbody tr:first-child")
        page.wait_for_timeout(6000)
    assert len(results)==6
    assert results[0]["rows"][0][1:]==["2500","50000"]
    step(page,7,"Document evidence and recommend manual review.")
    click(page,"#casebtn");click(page,"#priority")
    page.locator("#priority").select_option(label="High — manual review")
    click(page,"#notes")
    note="High-value wire of USD 778,982.90 identified. Review account history and validate beneficiary and payment authorization. Repeated payment indicators require separate review. Escalate for manual investigation; no confirmed fraud decision."
    page.locator("#notes").press_sequentially(note,delay=38)
    click(page,"#save")
    page.wait_for_function("document.getElementById('saved').textContent.includes('Saved')")
    page.wait_for_timeout(7000)
    video=page.video
    ctx.close()
    video.save_as(str(OUT/"mysql_walkthrough.webm"))
    browser.close()
(OUT/"walkthrough_queries.json").write_text(json.dumps(results,indent=2))
db.close()
print("Recorded six actual MySQL queries and saved the simulated case.")
