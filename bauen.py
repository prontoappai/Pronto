import json, re, html, sys, pathlib
A=json.load(open(sys.argv[1])); out=pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
md=open(sys.argv[3]).read()
for k,v in {"[Name]":A["name"],"[name]":A["name"],"[Anschrift]":A["adresse"].replace("\n",", "),"[address]":A["adresse"].replace("\n",", "),"[E-Mail]":A["mail"],"[email]":A["mail"],"[Datum]":A["stand"],"[date]":A["stand"]}.items(): md=md.replace(k,v)
md=re.sub(r"^# Datenschutzerklärung für Pronto \(Entwurf\)\n\n.*?\n\n","# Datenschutzerklärung für Pronto\n\n",md,flags=re.S).replace("(draft)","")
def para(t):
    t=html.escape(t); t=re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",t)
    return re.sub(r"(https://[^\s<]+?)(\.?)(\s|$)",r'<a href="\1">\1</a>\2\3',t)
def body(md):
    o=[]
    for b in md.strip().split("\n\n"):
        b=b.strip()
        if b=="---": o.append("<hr>")
        elif b.startswith("# "): o.append(f"<h1>{para(b[2:])}</h1>")
        elif b.startswith("## "): o.append(f"<h2>{para(b[3:])}</h2>")
        else: o.append(f"<p>{para(b)}</p>")
    return "\n".join(o)
CSS='''*{box-sizing:border-box}body{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;color:#1d1d1f;background:#fff}
main{max-width:680px;margin:0 auto;padding:40px 22px 80px}nav{display:flex;gap:20px;margin-bottom:44px;font-size:15px}nav a{color:#555;text-decoration:none}nav a:hover,nav a[aria-current]{color:#1d1d1f}
.mark{font-weight:700;color:#1d1d1f!important;margin-right:auto}h1{font-size:34px;line-height:1.15;margin:0 0 18px}h2{font-size:21px;margin:36px 0 8px}p{margin:0 0 14px}a{color:#0a64c8}
hr{border:0;border-top:1px solid #e4e4e8;margin:44px 0}.lead{font-size:20px;color:#444}address{font-style:normal}@media (prefers-color-scheme:dark){body{background:#111214;color:#eee}nav a{color:#aaa}nav a:hover,nav a[aria-current],.mark{color:#fff!important}.lead{color:#bbb}a{color:#6cb2ff}hr{border-color:#333}}
a:focus-visible{outline:2px solid currentColor;outline-offset:2px}'''
def page(f,title,inner):
    nav="".join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in [("index.html","Hilfe"),("datenschutz.html","Datenschutz"),("impressum.html","Impressum")])
    (out/f).write_text(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body><main><nav><a class="mark" href="index.html">Pronto</a>{nav}</nav>\n{inner}\n</main></body></html>\n')
m=html.escape(A["mail"]); mail=f'<a href="mailto:{m}">{m}</a>'
hilfe=f'''<h1>Pronto: KI ohne Internet</h1>
<p class="lead">Pronto läuft ganz auf deinem iPhone und iPad. Ohne Konto, und deine Inhalte verlassen das Gerät nicht.</p>
<h2>Wie viel Platz braucht Pronto?</h2><p>Beim ersten Start lädt Pronto seine KI-Modelle, je nach Gerät etwa 2 bis 14 GB. Die App zeigt die Größe vorher an. Lade am besten im WLAN, danach funktioniert alles im Flugmodus.</p>
<h2>Auf welchen Geräten läuft Pronto?</h2><p>Ab iOS und iPadOS 18. Auf Geräten mit mehr Arbeitsspeicher lädt Pronto größere Modelle und kann mehr, zum Beispiel Bilder erschaffen.</p>
<h2>Käufe wiederherstellen</h2><p>Öffne Einstellungen in Pronto, tippe auf Pronto Plus und dann auf „Käufe wiederherstellen“. Melde dich dafür mit derselben Apple-ID an, mit der du gekauft hast.</p>
<h2>Abo kündigen</h2><p>In Pronto unter Einstellungen, Pronto Plus, „Abo verwalten“. Oder in den iPhone-Einstellungen: dein Name, Abonnements. Kündigen geht bis 24 Stunden vor der Verlängerung.</p>
<h2>Etwas stimmt nicht?</h2><p>Schreib uns: {mail}. Unpassende Antworten oder Bilder kannst du in der App direkt mit „Melden“ schicken.</p>
<hr><h1>Help in English</h1>
<p>Pronto runs entirely on your iPhone and iPad, with no account, and your content stays on the device. On first launch it downloads its AI models (about 2 to 14 GB depending on the device); please use Wi-Fi. To restore purchases or manage your subscription, open Settings in Pronto and tap Pronto Plus. Questions or problems: {mail}.</p>'''
page("index.html","Pronto: Hilfe",hilfe)
page("datenschutz.html","Pronto: Datenschutz",body(md))
imp="<br>".join(html.escape(x) for x in [A["name"]]+A["adresse"].split("\n"))
tel=f'<br>Telefon: {html.escape(A["telefon"])}' if A.get("telefon") else ""
ust=f'<p>Umsatzsteuer-ID: {html.escape(A["ust"])}</p>' if A.get("ust") else ""
page("impressum.html","Pronto: Impressum",f'<h1>Impressum</h1><p>Angaben gemäß § 5 DDG</p><address><p>{imp}</p><p>E-Mail: {mail}{tel}</p></address>{ust}<p>Verantwortlich für den Inhalt: {html.escape(A["name"])}, Anschrift wie oben.</p>')
print("ok")
