# -*- coding: utf-8 -*-
"""يبني تقريراً عربياً جاهزاً للإدارة (صفحتان) من ملف الأرقام الشهرية.

التشغيل:
    python build_report.py
الناتج:
    report.html  (افتحه في المتصفح أو اطبعه PDF من المتصفح)
"""
import csv

ROWS = list(csv.DictReader(open("report_monthly.csv", encoding="utf-8")))
MONTHS = {"2026-01": "يناير", "2026-02": "فبراير", "2026-03": "مارس",
          "2026-04": "أبريل", "2026-05": "مايو", "2026-06": "يونيو"}

for row in ROWS:
    row["name"] = MONTHS[row["الشهر"]]
    row["rec"] = float(row["المستلم_طن"])
    row["pack"] = float(row["المعبأ_طن"])
    row["rej"] = float(row["المرفوض_طن"])
    row["pct"] = float(row["نسبة_التعبئة"])

total_rec = sum(r["rec"] for r in ROWS)
total_pack = sum(r["pack"] for r in ROWS)
total_rej = sum(r["rej"] for r in ROWS)
pack_pct = total_pack / total_rec * 100
peak = max(ROWS, key=lambda r: r["rec"])
low = min(ROWS, key=lambda r: r["rec"])
peak_share = peak["rec"] / total_rec * 100
best_pct = max(ROWS, key=lambda r: r["pct"])
worst_pct = min(ROWS, key=lambda r: r["pct"])
gain_per_point = total_rec / 100

table_rows = "".join(
    f"<tr><td>{r['name']}</td><td>{r['rec']:,.0f}</td><td>{r['pack']:,.0f}</td>"
    f"<td>{r['rej']:,.0f}</td><td>{r['pct']:.1f}%</td></tr>" for r in ROWS)

html = f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>تقرير موسمي — ملخص إداري</title>
<style>
  @page {{ size: A4; margin: 0; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:#eef1f4; font-family:"Noto Sans Arabic","Segoe UI",Tahoma,Arial,sans-serif; color:#1b2430; }}
  .page {{ width:210mm; height:297mm; background:#fff; padding:16mm 16mm 12mm; margin:0 auto 8mm; position:relative; }}
  .top {{ display:flex; justify-content:space-between; align-items:flex-start; border-bottom:2px solid #1f6f5c; padding-bottom:8px; margin-bottom:14px; }}
  .top h1 {{ margin:0; font-size:23px; }}
  .top .sub {{ margin:3px 0 0; color:#6b7785; font-size:12.5px; }}
  .tag {{ background:#eef4f1; color:#1f6f5c; border:1px solid #d6e5de; border-radius:999px; padding:3px 11px; font-size:11px; white-space:nowrap; }}
  h2 {{ font-size:15.5px; margin:16px 0 7px; padding-right:9px; border-right:4px solid #1f6f5c; }}
  p, li {{ font-size:12.5px; line-height:1.85; }}
  ul {{ margin:0; padding-right:17px; }}
  .kpis {{ display:flex; gap:9px; margin:12px 0 6px; }}
  .kpi {{ flex:1; border:1px solid #e6eaef; border-radius:9px; padding:9px 11px; background:#fbfcfd; }}
  .kpi .l {{ font-size:11px; color:#6b7785; }}
  .kpi .v {{ font-size:19px; font-weight:700; margin-top:1px; }}
  .kpi .n {{ font-size:10.5px; color:#8b96a2; }}
  img {{ width:100%; border:1px solid #e6eaef; border-radius:9px; margin-top:6px; }}
  table {{ width:100%; border-collapse:collapse; margin-top:6px; font-size:12px; }}
  th, td {{ border-bottom:1px solid #e6eaef; padding:6px 7px; text-align:right; }}
  th {{ background:#f5f7f9; color:#41505f; font-weight:700; }}
  .rec {{ background:#f2f8f5; border:1px solid #d6e5de; border-radius:9px; padding:11px 13px; margin-top:10px; }}
  .rec b {{ color:#1f6f5c; }}
  .foot {{ position:absolute; bottom:9mm; right:16mm; left:16mm; border-top:1px solid #e6eaef; padding-top:6px; color:#9aa5b1; font-size:10.5px; display:flex; justify-content:space-between; }}
</style></head><body>

<div class="page">
  <div class="top">
    <div>
      <h1>تقرير موسمي — ملخص إداري</h1>
      <p class="sub">المستلم والمعبأ والمرفوض · موسم 2026 · ستة أشهر</p>
    </div>
    <div class="tag">نسخة تجريبية</div>
  </div>

  <h2>الملخص التنفيذي</h2>
  <ul>
    <li>إجمالي المستلم خلال الموسم <b>{total_rec:,.0f} طن</b>، اتعاب منها <b>{total_pack:,.0f} طن</b> بنسبة تعبئة <b>{pack_pct:.1f}%</b>، والمرفوض <b>{total_rej:,.0f} طن</b> ({total_rej/total_rec*100:.1f}% من المستلم).</li>
    <li>الحمل مش متوزّع بالتساوي: <b>{peak['name']}</b> لوحده استقبل <b>{peak['rec']:,.0f} طن</b>، يعني <b>{peak_share:.1f}%</b> من الموسم كله في شهر واحد، وأقل شهر هو <b>{low['name']}</b> بـ<b>{low['rec']:,.0f} طن</b>.</li>
    <li>نسبة التعبئة شبه ثابتة طول الموسم: من <b>{worst_pct['pct']:.1f}%</b> في {worst_pct['name']} إلى <b>{best_pct['pct']:.1f}%</b> في {best_pct['name']}. الفرق صغير، فالمشكلة مش في شهر معيّن.</li>
  </ul>

  <div class="kpis">
    <div class="kpi"><div class="l">المستلم</div><div class="v">{total_rec:,.0f}</div><div class="n">طن</div></div>
    <div class="kpi"><div class="l">المعبأ</div><div class="v">{total_pack:,.0f}</div><div class="n">طن</div></div>
    <div class="kpi"><div class="l">نسبة التعبئة</div><div class="v">{pack_pct:.1f}%</div><div class="n">من المستلم</div></div>
    <div class="kpi"><div class="l">المرفوض</div><div class="v">{total_rej:,.0f}</div><div class="n">طن</div></div>
  </div>

  <h2>الأرقام في صورة واحدة</h2>
  <img src="chart-executive.svg" alt="الموسم شهرياً: المستلم مقابل المعبأ">

  <h2>نطاق التقرير</h2>
  <div class="rec" style="background:#f7f9fb;border-color:#e6eaef">
    <p style="margin:0">
    <b>المصدر:</b> ملف شهري واحد مجمّع من ثلاثة مواقع وأربعة أصناف.<br>
    <b>الفترة:</b> ستة أشهر من موسم 2026.<br>
    <b>مستوى التفصيل:</b> أرقام شهرية جاهزة للقرار، والتفصيل الأسبوعي في اللوحة التفاعلية.
    </p>
  </div>

  <div class="foot"><span>تقرير موسمي — ملخص إداري</span><span>صفحة 1 من 2</span></div>
</div>

<div class="page">
  <div class="top">
    <div>
      <h1>قراءة الأرقام والتوصية</h1>
      <p class="sub">نفس الموسم، التفاصيل والخطوة الجاية</p>
    </div>
    <div class="tag">نسخة تجريبية</div>
  </div>

  <h2>قراءة الأرقام</h2>
  <ul>
    <li>كل نقطة مئوية في نسبة التعبئة بتساوي <b>{gain_per_point:,.0f} طن</b> معبأ على مدار الموسم. يعني رفع النسبة من {pack_pct:.1f}% إلى {pack_pct+1:.1f}% بيضيف {gain_per_point:,.0f} طن من غير أي زيادة في المستلم.</li>
    <li>شهر <b>{peak['name']}</b> بيحمل ثلث الموسم تقريباً، فأي تعطّل فيه بيأثر على الموسم كله مش على الشهر بس.</li>
    <li>الأشهر الأربعة ({ROWS[1]['name']} إلى {ROWS[4]['name']}) بتشيل <b>{(sum(r['rec'] for r in ROWS[1:5])/total_rec*100):.1f}%</b> من الحمل، وده الوقت اللي المفروض تكون فيه طاقة التعبئة كاملة.</li>
  </ul>

  <h2>التوصية</h2>
  <div class="rec">
    <p style="margin:0"><b>تثبيت طاقة التعبئة قبل {peak['name']}، ومراجعة معيار الفرز أسبوعياً.</b><br>
    السبب: {peak_share:.1f}% من الموسم بيعدّي في شهر واحد، ونسبة التعبئة ثابتة عند {pack_pct:.1f}% تقريباً، يعني الخسارة بتيجي من معيار الفرز نفسه مش من ضغط شهر معيّن.
    الحل العملي: مراجعة أسبوعية لنسبة المرفوض، وهدف واضح للنسبة، ومتابعة الأسبوع اللي يخرج عن الهدف.</p>
  </div>

  <h2>الجدول الشهري</h2>
  <table>
    <thead><tr><th>الشهر</th><th>المستلم (طن)</th><th>المعبأ (طن)</th><th>المرفوض (طن)</th><th>نسبة التعبئة</th></tr></thead>
    <tbody>{table_rows}</tbody>
  </table>

  <h2>المنهجية</h2>
  <ul>
    <li>المصدر: ملف واحد شهري، مجمّع من بيانات المواقع الثلاثة (موقع أ، موقع ب، موقع ج) والأصناف الأربعة (صنف أ إلى صنف د).</li>
    <li>نسبة التعبئة = المعبأ ÷ المستلم. المرفوض محسوب من المستلم في نفس الشهر.</li>
    <li>كل الأرقام في هذا التقرير <b>تجريبية للعرض فقط</b>، ولا تمثل أي جهة حقيقية.</li>
  </ul>

  <div class="foot"><span>تقرير موسمي — ملخص إداري</span><span>صفحة 2 من 2</span></div>
</div>
</body></html>"""

open("report.html", "w", encoding="utf-8").write(html)
print("تم بناء report.html")
print(f"إجمالي المستلم: {total_rec:,.0f} طن · المعبأ: {total_pack:,.0f} طن · التعبئة: {pack_pct:.1f}%")
