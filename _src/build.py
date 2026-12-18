import os, json, html, pathlib, hashlib
HERE=pathlib.Path(__file__).resolve().parent
VER=hashlib.sha1((HERE/"style.css").read_bytes()+(HERE/"main.js").read_bytes()).hexdigest()[:8]
OUT = os.environ.get("OUT", "/home/claude/v2")
CK='<svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path d="M3 8.5l3 3L13 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# Step drawings (static, language-neutral except tiny labels)
STEP1='''<svg viewBox="0 0 300 180" aria-hidden="true"><rect x="40" y="22" width="120" height="130" rx="8" fill="#fff" stroke="#0E1B2C" stroke-width="1.6"/><path d="M138 22v130" stroke="#0E1B2C"/><rect x="58" y="40" width="50" height="22" rx="3" fill="#0E1B2C"/><rect x="62" y="122" width="18" height="16" rx="2" fill="none" stroke="#0E1B2C" stroke-width="1.4"/><g transform="translate(196 92) rotate(18)"><rect x="-16" y="0" width="32" height="54" rx="5" fill="#fff" stroke="#D3372B" stroke-width="1.8"/><rect x="-8" y="-12" width="16" height="13" fill="#fff" stroke="#D3372B" stroke-width="1.6"/><circle cx="0" cy="18" r="3" fill="#D3372B"/></g><path d="M92 130 C 130 130, 150 110, 176 98" fill="none" stroke="#D3372B" stroke-width="2" stroke-dasharray="5 4"/><path d="M168 92l9 6-10 4" fill="none" stroke="#D3372B" stroke-width="2" stroke-linecap="round"/><text x="196" y="174" font-family="Inter" font-size="12" fill="#46525F" text-anchor="middle">{d1}</text></svg>'''
STEP2='''<svg viewBox="0 0 300 180" aria-hidden="true"><rect x="20" y="92" width="260" height="16" fill="#D7DBD6" stroke="#0E1B2C"/><g fill="#B9BFB8">{rail}</g><rect x="116" y="46" width="70" height="104" rx="5" fill="#EEF0ED" stroke="#0E1B2C" stroke-width="1.6"/><rect x="126" y="62" width="50" height="72" rx="3" fill="#fff" stroke="#0E1B2C"/><rect x="126" y="62" width="50" height="20" fill="#F5B400"/><rect x="124" y="36" width="12" height="10" fill="#fff" stroke="#0E1B2C"/><rect x="140" y="36" width="12" height="10" fill="#fff" stroke="#0E1B2C"/><path d="M130 36 V30 H60" fill="none" stroke="#F5B400" stroke-width="3"/><path d="M146 36 V16 H60" fill="none" stroke="#0E1B2C" stroke-width="3"/><text x="34" y="34" font-family="IBM Plex Mono" font-size="12" fill="#46525F">A+</text><text x="34" y="20" font-family="IBM Plex Mono" font-size="12" fill="#46525F">B−</text><circle cx="138" cy="96" r="3" fill="#1E8E4E"/><circle cx="150" cy="96" r="3" fill="#F5B400"/><circle cx="162" cy="96" r="3" fill="#D3372B"/><text x="151" y="172" font-family="Inter" font-size="12" fill="#46525F" text-anchor="middle">{d2}</text></svg>'''
STEP3='''<svg viewBox="0 0 300 180" aria-hidden="true"><rect x="30" y="14" width="240" height="140" rx="6" fill="#fff" stroke="#0E1B2C" stroke-width="1.4"/><path d="M30 40h240" stroke="#CDD2CC"/><text x="44" y="32" font-family="Inter" font-size="12" font-weight="600" fill="#0E1B2C">{d3}</text>{rows}</svg>'''
def step3_rows(names):
    out=""; 
    for i,(n,on) in enumerate(zip(names,[1,1,0])):
        y=62+i*32; col="#1E8E4E" if on else "#CDD2CC"; kx=240 if on else 222
        out+=f'<text x="44" y="{y+5}" font-family="Inter" font-size="13" fill="#0E1B2C">{n}</text><rect x="216" y="{y-9}" width="36" height="18" rx="9" fill="{col}"/><circle cx="{kx+3}" cy="{y}" r="6.5" fill="#fff"/>'
        if i<2: out+=f'<path d="M44 {y+16}h208" stroke="#E2E5E0"/>'
    return out
RAIL="".join(f'<rect x="{26+i*18}" y="97" width="9" height="6" rx="2"/>' for i in range(14))

ICONS={
 "net":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/><path d="M4 4l16 16" stroke-width="2.2"/>',
 "wall":'<rect x="3" y="5" width="18" height="14" rx="1"/><path d="M3 9.7h18M3 14.3h18M9 5v4.7M15 5v4.7M6 9.7v4.6M12 9.7v4.6M18 9.7v4.6M9 14.3V19M15 14.3V19"/>',
 "shield":'<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M9.5 9.5l5 5M14.5 9.5l-5 5"/>',
 "radio":'<path d="M5 9a10 10 0 0 1 14 0M8 12.5a5.5 5.5 0 0 1 8 0"/><circle cx="12" cy="16.5" r="1.2"/><path d="M4 4l16 16" stroke-width="2.2"/>',
 "user":'<circle cx="12" cy="8" r="3.5"/><path d="M5 20c.8-3.6 3.6-5.5 7-5.5s6.2 1.9 7 5.5"/><rect x="15.5" y="3" width="6" height="5" rx="1"/>',
 "log":'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/>',
 "doc":'<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 13l2 2 4-4"/>'}
LOG=[("08:14:02","allow","ALLOW","READ  inverter 1 · active power 87.4 kW → monitoring"),
     ("08:14:05","allow","ALLOW","WRITE active power limit 70 % ← grid operator"),
     ("08:14:05","chain","CHAIN","entry 18 204 · sha256 9f3c…e21a"),
     ("08:15:31","block","BLOCK","OUT   vendor cloud · no route from inverter LAN"),
     ("08:15:44","block","BLOCK","WRITE firmware update · not on allowlist")]

T={
"en":dict(lang="en",self="",other="lt/",other_label="LT",other_name="Lietuviškai",R="",
 title="Vilkio · inverter firewall for Lithuanian solar plants",
 desc="Vilkio is a security gateway in development for Huawei and Sungrow solar plants over 100 kW. It will block the manufacturer’s remote access, keep monitoring and grid-operator control working, and log every command, helping plants meet Article 73³.",
 nav=[("how","How it works"),("law","The law"),("brands","Brands"),("faq","FAQ")],pilot_btn="Join the pilot",
 status="In development. Now recruiting pilot installers in Lithuania.",
 h1="Block the inverter maker’s remote access. Keep everything else working.",
 lead="Vilkio is a small security gateway, now in development, that mounts on the DIN rail beside a Huawei or Sungrow inverter. It will block the manufacturer’s cloud access while your monitoring and the grid operator’s control keep working, and log every command for inspections. That helps plants over 100 kW meet the cybersecurity requirements of Article 73³ of Lithuania’s Law on Electricity.",
 cta="Join the installer pilot",cta2="Read what the law asks",
 L=dict(inv="Inverter or battery",din="on the DIN rail",mon="Your monitoring",grid="Grid operator",cloud="Manufacturer cloud",bus="RS485 · Modbus RTU",allowed="Allowed, and logged",blocked="Blocked, and logged"),
 log_t="Device log",log_s="Illustration",
 tb=[("Drawing","Typical installation"),("Plant","PV or storage, over 100 kW"),("Brands","Huawei, Sungrow"),("Sheet","1 of 1")],
 law_h="Lithuania’s rule, line by line.",
 law_p="Article 73³ of the Law on Electricity requires solar, wind and storage plants over 100 kW to shut out remote access by high-risk manufacturers and to control every other connection. Here is what that means on site, and which part Vilkio takes off your hands.",
 facts=[("100 kW+","Solar, wind and storage plants in scope"),("31 May 2026","End of the transition period for existing plants"),("Disconnection","What grid operators can do to plants that don’t comply")],
 th=("Requirement","Vilkio will","You do"),
 rows=[("net","No direct internet link","Give the inverter no route to the internet.","Unplug the vendor’s dongle."),
       ("wall","A firewall at the plant edge","Block everything that isn’t on the plant’s allowlist.","Agree the allowlist with the owner."),
       ("shield","No high-risk vendor access","Block vendor cloud, remote firmware and remote commands.","Nothing."),
       ("radio","Wi-Fi and Bluetooth off","Ship with its radios disabled.","Switch off the inverter’s own hotspot."),
       ("user","Personal logins only","Give each person their own login with two-factor sign-in.","Remove shared inverter logins."),
       ("log","An audit trail","Log every read and write in a tamper-evident record.","Keep the export in the plant file."),
       ("doc","Declaration to ESO or Litgrid","Export a configuration report to attach.","Submit the declaration.")],
 planned="planned",status_note="Vilkio is in development. This is what the pilot units are being built to do.",cta_card=("Want this checked for your plants?","Join the pilot"),
 caveat="Our plain-language summary of Article 73³ and its implementing rules, not legal advice. Check the current text before you rely on it.",
 how_h="Designed to fit in one site visit.",how_p="No inverter swap, no new cabling to the grid connection. Vilkio will take the place of the manufacturer’s dongle on the inverter’s communication port.",
 steps=[("Unplug the dongle","The manufacturer’s cloud dongle comes out. From now on, nothing on the inverter talks to the vendor."),
        ("Wire RS485 to Vilkio","Two wires to Vilkio on the DIN rail. Vilkio becomes the only device that reads from or writes to the inverter."),
        ("Choose who gets through","Your monitoring platform and the grid operator go on the allowlist. Everything else stays out, and every request is logged.")],
 d=("dongle out","on the DIN rail","Allowlist"),allow3=("Your monitoring","Grid operator","Manufacturer cloud"),
 br_h="Brands, one at a time.",bth=("Brand","Equipment","Status"),
 brands=[("Huawei","SUN2000 inverters, LUNA2000 batteries","first","First, in the pilot"),("Sungrow","SH hybrid inverters and their batteries","first","First, in the pilot"),("GoodWe, Growatt, Solis, Deye","Next, one brand at a time","next","Planned")],
 br_note="Running something else? Tell us in the form below; it decides what we build next.",
 faq_h="Straight answers.",
 faq=[("Is Vilkio certified?","Not yet. Vilkio is in development and the pilot is how we test it on real plants. We plan the EU Cyber Resilience Act conformity assessment for firewalls before commercial sale."),
      ("Will the owner still see their production data?","Yes, in the monitoring platform you choose, such as your SCADA or an independent portal. Only the manufacturer’s own cloud is cut off, so its app stops updating."),
      ("Can the grid operator still curtail the plant?","Yes. Setpoints and limits from the grid operator will be let through and logged."),
      ("What if Vilkio fails?","The inverter keeps producing on its own settings. It just can’t be reached from outside until Vilkio is back."),
      ("Who is behind Vilkio?","Vilkio is an early-stage startup led by founder Teme. Write to <a href=\"mailto:teme@vilkio.com\">teme@vilkio.com</a> any time.")],
 p_h="Be one of the first installers to fit Vilkio.",p_p="We’re looking for a few Lithuanian installers and O&amp;M companies with Huawei or Sungrow plants over 100 kW.",
 get_h="You get",get=["Free pilot units for your sites","Install support straight from the founder","A founding-partner price once Vilkio goes on sale","A say in which brands and features come next"],
 next_h="What happens next",next=[("A short call","15 minutes on your plants, brands and what owners are asking for."),("A written test plan","Within a week we send a one-page plan: which site, what we test, and the terms."),("Pick a plant together","One Huawei or Sungrow site where the owner is happy to test."),("Install and watch","When pilot units are ready (we aim for the first half of 2027), we fit Vilkio with your team and run an 8-week free trial, reviewing the log with you along the way.")],
 ask_h="We ask for",ask=["One or two Huawei or Sungrow plants over 100 kW, with the owner’s OK","Site access for the install and a short call once a month","Honest feedback at the end. No obligation to buy."],
 f_h="Tell us about your plants",f=("Name","Company","Email","Plants over 100 kW (optional)","Inverter brands (optional)","Anything else (optional)"),f_btn="Send",
 f_note="Goes straight to our inbox. Prefer email? Write to",f_done="Thanks, it’s sent. We’ll get back to you soon.",f_err="Sorry, that didn’t go through. Please email hello@vilkio.com.",f_wait="Sending…",
 mail_s="Vilkio pilot",mail_k=("Name","Company","Email","Plants over 100 kW","Brands"),
 ft_c="Contact",ft_l="Language",ft_tag="Vilkio means “the wolf’s” in Lithuanian.",ft_fine="© 2026 Vilkio. Product in development; nothing on this page is a certification claim."),
"lt":dict(lang="lt",self="lt/",other="../",other_label="EN",other_name="English",R="../",
 title="Vilkio · saugumo šliuzas Huawei ir Sungrow saulės elektrinėms",
 desc="Vilkio – kuriamas saugumo šliuzas Huawei ir Sungrow saulės elektrinėms virš 100 kW. Jis blokuos gamintojo nuotolinę prieigą, paliks veikti stebėseną ir operatoriaus valdymą, registruos kiekvieną komandą ir padės įvykdyti 73³ straipsnio reikalavimus.",
 nav=[("how","Kaip veikia"),("law","Įstatymas"),("brands","Gamintojai"),("faq","DUK")],pilot_btn="Į pilotą",
 status="Kuriamas. Ieškome pirmųjų partnerių tarp montuotojų Lietuvoje.",
 h1="Užblokuokite gamintojo prieigą prie inverterio. Visa kita veiks kaip veikė.",
 lead="Vilkio – kuriamas nedidelis saugumo šliuzas, montuojamas ant DIN bėgelio šalia Huawei ar Sungrow inverterio. Jis blokuos gamintojo debesijos prieigą, bet paliks veikti jūsų stebėseną ir tinklo operatoriaus valdymą, o kiekvieną komandą užregistruos patikrinimams. Taip jis padės elektrinėms virš 100 kW įvykdyti Elektros energetikos įstatymo 73³ straipsnio kibernetinio saugumo reikalavimus.",
 cta="Prisijunkite prie piloto",cta2="Ko reikalauja įstatymas",
 L=dict(inv="Inverteris ar baterija",din="ant DIN bėgelio",mon="Jūsų stebėsena",grid="Tinklo operatorius",cloud="Gamintojo debesija",bus="RS485 · Modbus RTU",allowed="Leidžiama ir registruojama",blocked="Blokuojama ir registruojama"),
 log_t="Įrenginio žurnalas",log_s="Pavyzdys",
 tb=[("Brėžinys","Tipinis įrengimas"),("Elektrinė","Saulės ar kaupimo, virš 100 kW"),("Gamintojai","Huawei, Sungrow"),("Lapas","1 iš 1")],
 law_h="Lietuvos reikalavimas, punktas po punkto.",
 law_p="Elektros energetikos įstatymo 73³ straipsnis reikalauja, kad didesnės nei 100 kW saulės ir vėjo elektrinės bei kaupimo įrenginiai neleistų didelės rizikos gamintojams jungtis nuotoliniu būdu ir kontroliuotų visus kitus ryšius. Štai ką tai reiškia objekte ir kurią dalį padės atlikti Vilkio.",
 facts=[("100 kW+","Saulės, vėjo ir kaupimo įrenginiai, kuriems taikoma"),("Gegužės 31 d.","2026 m. baigėsi pereinamasis laikotarpis esamoms elektrinėms"),("Atjungimas","Ką operatorius gali padaryti reikalavimų neatitinkančiai elektrinei")],
 th=("Reikalavimas","Vilkio","Jūs"),
 rows=[("net","Jokio tiesioginio interneto ryšio","Neleis inverteriui jungtis prie interneto.","Atjunkite gamintojo modulį."),
       ("wall","Ugniasienė elektrinės riboje","Blokuos viską, ko nėra leidžiamųjų sąraše.","Suderinkite sąrašą su savininku."),
       ("shield","Jokios didelės rizikos gamintojų prieigos","Blokuos gamintojo debesiją, nuotolinius atnaujinimus ir komandas.","Nieko papildomai."),
       ("radio","Išjungtas Wi-Fi ir Bluetooth","Bus pristatomas su išjungtais belaidžiais moduliais.","Išjunkite inverterio Wi-Fi tašką."),
       ("user","Tik asmeninės paskyros","Kiekvienam žmogui – atskiras prisijungimas su dviejų veiksnių patvirtinimu.","Pašalinkite bendrus prisijungimus."),
       ("log","Veiksmų auditas","Registruos kiekvieną skaitymą ir rašymą apsaugotame žurnale.","Laikykite eksportą elektrinės byloje."),
       ("doc","Deklaracija ESO ar Litgrid","Paruoš konfigūracijos ataskaitą pridėti.","Pateikite deklaraciją.")],
 planned="planuojama",status_note="Vilkio kuriamas. Taip veiks bandomieji įrenginiai.",cta_card=("Norite, kad patikrintume jūsų elektrines?","Prisijunkite prie piloto"),
 caveat="Tai mūsų paprasta 73³ straipsnio ir jo įgyvendinimo taisyklių santrauka, ne teisinė konsultacija. Prieš remdamiesi ja, pasitikrinkite galiojantį tekstą.",
 how_h="Kuriamas taip, kad įrengtumėte per vieną vizitą.",how_p="Nereikia keisti inverterio ar tiesti naujų kabelių iki prijungimo taško. Vilkio pakeis gamintojo modulį inverterio ryšio prievade.",
 steps=[("Atjunkite modulį","Gamintojo debesijos modulis išimamas. Nuo tada inverteris nebesusisiekia su gamintoju."),
        ("Prijunkite RS485 prie Vilkio","Du laidai iki Vilkio ant DIN bėgelio. Vilkio tampa vieninteliu įrenginiu, kuris skaito ir rašo į inverterį."),
        ("Pasirinkite, kas praeina","Jūsų stebėsenos platforma ir tinklo operatorius įtraukiami į leidžiamųjų sąrašą. Visa kita lieka už durų, o kiekviena užklausa registruojama.")],
 d=("modulis lauk","ant DIN bėgelio","Leidžiamųjų sąrašas"),allow3=("Jūsų stebėsena","Tinklo operatorius","Gamintojo debesija"),
 br_h="Gamintojai, po vieną.",bth=("Gamintojas","Įranga","Būsena"),
 brands=[("Huawei","SUN2000 inverteriai, LUNA2000 baterijos","first","Pirmieji pilote"),("Sungrow","SH hibridiniai inverteriai ir jų baterijos","first","Pirmieji pilote"),("GoodWe, Growatt, Solis, Deye","Toliau, po vieną gamintoją","next","Planuojama")],
 br_note="Naudojate kitą įrangą? Parašykite formoje žemiau: tai lemia, ką kursime toliau.",
 faq_h="Atsakymai be užuolankų.",
 faq=[("Ar Vilkio sertifikuotas?","Dar ne. Vilkio kuriamas, o pilotas skirtas išbandyti jį realiose elektrinėse. Prieš komercinį pardavimą planuojame ES kibernetinio atsparumo akto atitikties vertinimą, taikomą ugniasienėms."),
      ("Ar savininkas matys gamybos duomenis?","Taip, jūsų pasirinktoje stebėsenos platformoje, pvz., SCADA ar nepriklausomame portale. Nutraukiama tik gamintojo debesija, todėl jo programėlė nustoja atsinaujinti."),
      ("Ar tinklo operatorius galės riboti galią?","Taip. Operatoriaus nustatymai ir ribojimai bus praleidžiami ir registruojami."),
      ("Kas bus, jei Vilkio sugestų?","Inverteris toliau gamins pagal savo nustatymus. Tiesiog iš išorės jo nebus galima pasiekti, kol Vilkio vėl veiks."),
      ("Kas kuria Vilkio?","Vilkio yra ankstyvos stadijos startuolis, kuriam vadovauja įkūrėjas Teme. Rašykite <a href=\"mailto:teme@vilkio.com\">teme@vilkio.com</a> bet kada.")],
 p_h="Būkite vieni pirmųjų montuotojų, įrengusių Vilkio.",p_p="Ieškome kelių Lietuvos montuotojų ir priežiūros (O&amp;M) įmonių, prižiūrinčių didesnes nei 100 kW Huawei ar Sungrow elektrines.",
 get_h="Jūs gaunate",get=["Nemokamus bandomuosius įrenginius savo objektams","Montavimo pagalbą tiesiai iš įkūrėjo","Pirmųjų partnerių kainą, kai Vilkio pradės prekiauti","Balsą, kokie gamintojai ir funkcijos bus kitos"],
 next_h="Kas toliau",next=[("Trumpas pokalbis","15 minučių apie jūsų elektrines, gamintojus ir tai, ko klausia savininkai."),("Bandymo planas raštu","Per savaitę atsiunčiame vieno puslapio planą: kuris objektas, ką bandome ir kokios sąlygos."),("Kartu išsirenkame elektrinę","Vieną Huawei ar Sungrow objektą, kurio savininkas sutinka bandyti."),("Įrengiame ir stebime","Kai bandomieji įrenginiai bus paruošti (siekiame 2027 m. pirmąjį pusmetį), įrengiame Vilkio kartu su jūsų komanda ir 8 savaites vykdome nemokamą bandymą, reguliariai kartu peržiūrėdami žurnalą.")],
 ask_h="Mes prašome",ask=["Vienos ar dviejų Huawei ar Sungrow elektrinių virš 100 kW, su savininko sutikimu","Prieigos prie objekto montavimui ir trumpo pokalbio kartą per mėnesį","Atviro atsiliepimo bandymo pabaigoje. Jokių įsipareigojimų pirkti."],
 f_h="Papasakokite apie savo elektrines",f=("Vardas","Įmonė","El. paštas","Kiek elektrinių virš 100 kW (nebūtina)","Inverterių gamintojai (nebūtina)","Kita (nebūtina)"),f_btn="Siųsti",
 f_note="Žinutė pateks tiesiai į mūsų pašto dėžutę. Mieliau rašote patys? Mūsų adresas",f_done="Ačiū, išsiųsta. Netrukus susisieksime.",f_err="Atsiprašome, nepavyko išsiųsti. Rašykite hello@vilkio.com.",f_wait="Siunčiama…",
 mail_s="Vilkio pilotas",mail_k=("Vardas","Įmonė","El. paštas","Elektrinių virš 100 kW","Gamintojai"),
 ft_c="Kontaktai",ft_l="Kalba",ft_tag="",ft_fine="© 2026 Vilkio. Produktas kuriamas; šiame puslapyje nėra jokių sertifikavimo teiginių.")}

def page(t):
    e=html.escape; R=t["R"]; alt="lt" if t["lang"]=="en" else "en"
    nav="".join(f'<a class="nl" href="#{i}">{n}</a>' for i,n in t["nav"])
    log="".join(f'<li><time>{a}</time><span class="v {b}">{c}</span><p>{d}</p></li>' for a,b,c,d in LOG)
    tb="".join(f'<div><span>{a}</span><b>{b}</b></div>' for a,b in t["tb"])
    facts="".join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in t["facts"])
    th=t["th"]
    rows="".join(f'<li class="req"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[ic]}</svg><h3>{a}{" <span class=tag>"+t["planned"]+"</span>" if i==6 else ""}</h3><p class="v"><b>{th[1]}</b>{x}</p><p class="u"><b>{th[2]}</b>{y}</p></li>' for i,(ic,a,x,y) in enumerate(t["rows"]))
    rows+=f'<li class="req cta"><h3>{t["cta_card"][0]}</h3><a class="btn amber" href="#pilot">{t["cta_card"][1]}</a></li>'
    d=t["d"]
    pics=[STEP1.replace("{d1}",d[0]),STEP2.replace("{rail}",RAIL).replace("{d2}",d[1]),STEP3.replace("{d3}",d[2]).replace("{rows}",step3_rows(t["allow3"]))]
    steps="".join(f'<div class="step">{pics[i]}<h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t["steps"]))
    bth=t["bth"]
    brands="".join(f'<tr><td><b>{a}</b></td><td data-l="{bth[1]}">{b}</td><td data-l="{bth[2]}"><span class="state {c}">{x}</span></td></tr>' for a,b,c,x in t["brands"])
    faq="".join(f'<div class="qa"><h3>{q}</h3><p>{a}</p></div>' for q,a in t["faq"])
    f=t["f"]
    li=lambda xs:"".join(f"<li>{x}</li>" for x in xs)
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="https://vilkio.com/{t['self']}">
<link rel="alternate" hreflang="en" href="https://vilkio.com/">
<link rel="alternate" hreflang="lt" href="https://vilkio.com/lt/">
<link rel="alternate" hreflang="x-default" href="https://vilkio.com/">
<link rel="icon" href="{R}img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{R}favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="{R}img/apple-touch-icon-180.png">
<meta name="theme-color" content="#F4F5F2">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="https://vilkio.com/{t['self']}">
<meta property="og:image" content="https://vilkio.com/img/og.png">
<meta property="og:site_name" content="Vilkio">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"Organization","@id":"https://vilkio.com/#org","name":"Vilkio","url":"https://vilkio.com/","logo":"https://vilkio.com/img/icon-512.png","email":"hello@vilkio.com","description":"{e(t['desc'])}"}},{{"@type":"WebSite","@id":"https://vilkio.com/#site","name":"Vilkio","url":"https://vilkio.com/","inLanguage":["en","lt"],"publisher":{{"@id":"https://vilkio.com/#org"}}}}]}}</script>
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="{R}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{R}fonts/sg-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{R}style.css?v={VER}">
</head>
<body>
<header class="top"><div class="wrap">
  <a href="#top" aria-label="Vilkio"><img src="{R}img/vilkio-lockup.svg" alt="Vilkio" width="124" height="36"></a>
  <nav>{nav}<a class="lang" href="{t['other']}" hreflang="{alt}" title="{t['other_name']}">{t['other_label']}</a></nav>
  <a class="btn amber small" href="#pilot">{t['pilot_btn']}</a>
</div></header>
<main id="top">
<section class="hero"><div class="wrap">
  <div class="hero-head">
    <div><p class="status"><i></i>{t['status']}</p><h1>{t['h1']}</h1></div>
    <div><p class="lead">{t['lead']}</p>
      <div class="ctas"><a class="btn amber" href="#pilot">{t['cta']}</a><a class="arrow" href="#law">{t['cta2']}</a></div></div>
  </div>
  <figure class="sheet" style="margin:0">
    <div class="fig" data-mark="{R}img/vilkio-mark-black.svg" data-l='{e(json.dumps(t["L"],ensure_ascii=False))}'><svg role="img" aria-label="{e(t['L']['inv'])} → Vilkio → {e(t['L']['mon'])}, {e(t['L']['grid'])}. {e(t['L']['cloud'])}: {e(t['L']['blocked'])}"></svg></div>
    <div class="log" id="how-log"><header><b>{t['log_t']}</b><span>{t['log_s']}</span></header><ol>{log}</ol></div>
    <div class="titleblock">{tb}</div>
  </figure>
</div></section>

<section id="law" class="law band"><div class="wrap">
  <div class="law-head"><h2>{t['law_h']}</h2><p>{t['law_p']}</p></div>
  <div class="facts">{facts}</div>
  <p class="status-note"><i></i>{t['status_note']}</p>
  <ol class="reqs">{rows}</ol>
  <p class="caveat">{t['caveat']}</p>
</div></section>

<section id="how" class="band"><div class="wrap">
  <div class="how-head"><h2>{t['how_h']}</h2><p>{t['how_p']}</p></div>
  <div class="steps">{steps}</div>
</div></section>

<section class="band law" id="brands"><div class="wrap duo">
  <div><h2>{t['br_h']}</h2><div class="tbl" style="margin-top:0"><table class="stack brands"><thead><tr><th>{bth[0]}</th><th>{bth[1]}</th><th>{bth[2]}</th></tr></thead><tbody>{brands}</tbody></table></div><p class="caveat">{t['br_note']}</p></div>
  <div id="faq"><h2>{t['faq_h']}</h2>{faq}</div>
</div></section>

<section id="pilot" class="pilot band"><div class="wrap pilot-grid">
  <div><h2>{t['p_h']}</h2><p class="intro">{t['p_p']}</p>
    <div class="lists"><div><h3>{t['get_h']}</h3><ul>{li(t['get'])}</ul></div><div><h3>{t['ask_h']}</h3><ul>{li(t['ask'])}</ul></div></div>
    <div class="next"><h3>{t['next_h']}</h3><ol>{"".join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in t['next'])}</ol></div></div>
  <form id="pilot-form" data-subject="{e(t['mail_s'])}" data-wait="{e(t['f_wait'])}">
    <input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
    <h3>{t['f_h']}</h3>
    <div class="row2"><label>{f[0]}<input id="f-name" name="{t['mail_k'][0]}" required autocomplete="name"></label><label>{f[1]}<input id="f-company" name="{t['mail_k'][1]}" required autocomplete="organization"></label></div>
    <label>{f[2]}<input id="f-email" name="email" type="email" required autocomplete="email"></label>
    <div class="row2"><label>{f[3]}<input id="f-plants" name="{t['mail_k'][3]}" inputmode="numeric"></label><label>{f[4]}<input id="f-brands" name="{t['mail_k'][4]}"></label></div>
    <label>{f[5]}<textarea id="f-msg" name="message" rows="3"></textarea></label>
    <button class="btn ink" type="submit">{t['f_btn']}</button>
    <p class="done" role="status">{t['f_done']}</p><p class="err" role="alert">{t['f_err']}</p>
    <p class="note">{t['f_note']} <a href="mailto:hello@vilkio.com">hello@vilkio.com</a>.</p>
  </form>
</div></section>
</main>
<footer><div class="wrap">
  <div class="foot">
    <div><img src="{R}img/vilkio-lockup-reversed.svg" alt="Vilkio" width="150" height="44">{('<p>'+t['ft_tag']+'</p>') if t['ft_tag'] else ''}</div>
    <div><h4>{t['ft_c']}</h4><a href="mailto:hello@vilkio.com">hello@vilkio.com</a><a href="mailto:teme@vilkio.com">teme@vilkio.com</a></div>
    <div><h4>{t['ft_l']}</h4><a href="{R}" hreflang="en">English</a><a href="{'lt/' if t['lang']=='en' else './'}" hreflang="lt">Lietuviškai</a></div>
  </div>
  <p class="fine">{t['ft_fine']}</p>
</div></footer>
<script src="{R}main.js?v={VER}" defer></script>
</body>
</html>
'''
for t in T.values():
    d=os.path.join(OUT,t["self"]); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,"index.html"),"w").write(page(t))
print("ok")
