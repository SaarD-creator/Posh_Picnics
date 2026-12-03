"""Posh PicNic – klikbare mock-up (WS04), gebouwd volgens ons windows navigation diagram.

Elk scherm uit het navigatiediagram bestaat hier, met dezelfde naam, hetzelfde
stereotype (Window / Form / Report) en dezelfde navigatieknoppen.
Knoppen die op hetzelfde scherm blijven (zoals "Wijzigingen opslaan") staan niet
in het navigatiediagram, maar wel in de mock-up.

Alle gegevens zijn fictieve voorbeelddata. Er is geen databank: wat je toevoegt,
blijft alleen bewaard zolang de pagina open staat.

Start lokaal met:  streamlit run app.py
"""

from datetime import date, time, timedelta
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Posh PicNic", page_icon="🧺", layout="wide")

LOGO = Path(__file__).parent / "assets" / "logo.png"
GROEN, ROZE, ROZE_LICHT, CREME = "#2F4A3A", "#E8A9A0", "#F6DCD7", "#FBF6EF"
WEEKENDTOESLAG = 0.10
LOYALITEITSKORTING = 10.0
STATUSSEN_CONTRACT = ["Verstuurd", "Verlengd", "Geboekt", "Afgerond", "Vervallen", "Geannuleerd"]

# ---------------------------------------------------------------------------
# Opmaak
# ---------------------------------------------------------------------------
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cardo:wght@400;700&family=Montserrat:wght@400;600&display=swap');
html, body, p, li, label, .stMarkdown {{ font-family: 'Montserrat', sans-serif; color: #24382C; }}
h1, h2, h3 {{ font-family: 'Cardo', serif !important; color: {GROEN} !important; }}
.stApp {{
    background-color: {CREME};
    background-image: linear-gradient(90deg, rgba(232,169,160,.16) 50%, transparent 50%),
                      linear-gradient(rgba(232,169,160,.16) 50%, transparent 50%);
    background-size: 44px 44px;
}}
.block-container {{ background: {CREME}; border-radius: 16px; padding: 2.2rem 2rem 2.5rem 2rem;
    margin-top: 1rem; box-shadow: 0 4px 22px rgba(47,74,58,.10); max-width: 1150px; }}
.gingham {{ height: 12px; border-radius: 4px; margin: .3rem 0 .8rem 0;
    background-color: {CREME};
    background-image: linear-gradient(90deg, rgba(200,102,79,.45) 50%, transparent 50%),
                      linear-gradient(rgba(200,102,79,.45) 50%, transparent 50%);
    background-size: 12px 12px; border: 1px solid {ROZE}; }}
.merk {{ font-family: 'Cardo', serif; font-size: 1.35rem; color: {GROEN}; font-weight: 700; line-height: 1.1; }}
.merk small {{ display:block; font-family:'Montserrat',sans-serif; font-size:.7rem; letter-spacing:.25em; color:#A8843F; font-weight:400; }}
.pad {{ font-size: .85rem; color: #5B6B60; margin: .2rem 0 .4rem 0; }}
.pad b {{ color: {GROEN}; }}
.stereo {{ display:inline-block; background:{ROZE_LICHT}; color:{GROEN}; border-radius:999px;
    padding:.05rem .6rem; font-size:.75rem; font-weight:600; margin-left:.4rem; vertical-align: middle; }}
.status {{ display:inline-block; border-radius:999px; padding:.05rem .55rem; font-size:.78rem; font-weight:600;
    background:{ROZE_LICHT}; color:{GROEN}; }}
.kop {{ font-size:.78rem; text-transform:uppercase; letter-spacing:.08em; color:#7A6A5A; font-weight:600; }}
.stButton > button {{ background:{GROEN}; color:#fff; border:2px solid {GROEN}; border-radius:10px;
    font-weight:600; box-shadow: 0 2px 0 {ROZE}; }}
.stButton > button:hover {{ background:{ROZE}; color:{GROEN}; border-color:{ROZE}; }}
.stButton > button p {{ color: inherit; }}
.stDownloadButton > button {{ background:#fff; color:{GROEN}; border:2px solid {GROEN}; border-radius:10px; font-weight:600; }}
.stDownloadButton > button:hover {{ background:{ROZE_LICHT}; }}
[class*="st-key-hm_"] button {{ min-height: 4.6rem; font-size: 1rem; }}
.totaal {{ font-size:1.2rem; font-weight:700; color:{GROEN}; }}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Voorbeelddata (fictief) – bewaard in de sessie
# ---------------------------------------------------------------------------
def startdata():
    producten = {
        1: {"omschrijving": "Belegd broodje", "categorie": "Voeding", "eenheid": "stuk"},
        2: {"omschrijving": "Kippenbout (koud)", "categorie": "Voeding", "eenheid": "stuk"},
        3: {"omschrijving": "Seizoensfruit", "categorie": "Voeding", "eenheid": "portie"},
        4: {"omschrijving": "Verse limonade", "categorie": "Voeding", "eenheid": "liter"},
        5: {"omschrijving": "Bord (bamboe)", "categorie": "Materiaal", "eenheid": "stuk"},
        6: {"omschrijving": "Picknickkleed", "categorie": "Materiaal", "eenheid": "stuk"},
        7: {"omschrijving": "Verjaardagstaart", "categorie": "Extra", "eenheid": "stuk"},
        8: {"omschrijving": "Gepersonaliseerde cupcake", "categorie": "Extra", "eenheid": "stuk"},
        9: {"omschrijving": "Cadeauvoucher", "categorie": "Extra", "eenheid": "stuk"},
        10: {"omschrijving": "Focaccia", "categorie": "Voeding", "eenheid": "stuk"},
    }
    menus = {
        1: {"naam": "Klassieke Picknick", "prijs": 320.0, "beschikbaar": True,
            "beschrijving": "De tijdloze favoriet voor elk gezelschap.", "onderdelen": [(1, 20), (3, 20), (4, 6), (5, 20), (6, 2)]},
        2: {"naam": "Mediterraanse Zomer", "prijs": 390.0, "beschikbaar": True,
            "beschrijving": "Zonnige smaken uit het zuiden.", "onderdelen": [(10, 10), (3, 20), (4, 6), (5, 20), (6, 2)]},
        3: {"naam": "Vegetarisch Tuinfeest", "prijs": 340.0, "beschikbaar": True,
            "beschrijving": "Kleurrijk, fris en volledig vleesloos.", "onderdelen": [(10, 8), (3, 25), (4, 6), (5, 20)]},
        4: {"naam": "Kinderfeestje", "prijs": 260.0, "beschikbaar": True,
            "beschrijving": "Speels en lekker voor de kleinste gasten.", "onderdelen": [(1, 15), (3, 20), (4, 5), (5, 20)]},
        5: {"naam": "Brunch in het Gras", "prijs": 360.0, "beschikbaar": True,
            "beschrijving": "Een uitgebreide brunch in open lucht.", "onderdelen": [(1, 25), (3, 20), (4, 6), (5, 20), (6, 2)]},
        6: {"naam": "Zomerse Grillpicknick", "prijs": 420.0, "beschikbaar": True,
            "beschrijving": "Koude grillgerechten, klaar om te delen.", "onderdelen": [(2, 25), (1, 15), (4, 6), (5, 20)]},
        7: {"naam": "Luxe Champagnepicknick", "prijs": 650.0, "beschikbaar": True,
            "beschrijving": "Voor de speciale momenten, met bubbels.", "onderdelen": [(10, 10), (3, 20), (5, 20), (6, 3)]},
        8: {"naam": "Business Lunch", "prijs": 240.0, "beschikbaar": True,
            "beschrijving": "Verzorgde lunch voor teams.", "onderdelen": [(1, 20), (3, 20), (4, 5), (5, 20)]},
        9: {"naam": "Vegan Groen", "prijs": 340.0, "beschikbaar": True,
            "beschrijving": "Volledig plantaardig en vol smaak.", "onderdelen": [(10, 10), (3, 25), (4, 6), (5, 20)]},
        10: {"naam": "Seizoenspicknick", "prijs": 400.0, "beschikbaar": False,
             "beschrijving": "Elke maand andere seizoensproducten.", "onderdelen": [(1, 15), (3, 25), (4, 6), (5, 20)]},
    }
    klanten = {
        101: {"naam": "Sofie Peeters", "bedrijf": "", "btw": "", "adres": "Kouter 12, 9000 Gent", "tel": "0476 12 34 56",
              "email": "sofie.peeters@mail.be", "bron": "Instagram", "punten": 4, "zwarte_lijst": False},
        102: {"naam": "Jonas De Smet", "bedrijf": "", "btw": "", "adres": "Veldstraat 88, 9000 Gent", "tel": "0485 98 76 54",
              "email": "jonas.desmet@mail.be", "bron": "Mond-tot-mondreclame", "punten": 11, "zwarte_lijst": False},
        103: {"naam": "Emma Claes", "bedrijf": "Claes & Co", "btw": "BE0712.345.678", "adres": "Kortrijksesteenweg 5, 9830 Sint-Martens-Latem",
              "tel": "09 222 33 44", "email": "emma@claesenco.be", "bron": "Website", "punten": 2, "zwarte_lijst": False},
        104: {"naam": "Lucas Janssens", "bedrijf": "", "btw": "", "adres": "Sint-Pietersplein 3, 9000 Gent", "tel": "0499 11 22 33",
              "email": "lucas.j@mail.be", "bron": "Facebook", "punten": 0, "zwarte_lijst": True},
        105: {"naam": "Lotte Maes", "bedrijf": "Bloemenhuis Maes", "btw": "BE0645.111.222", "adres": "Groentenmarkt 7, 9000 Gent",
              "tel": "0472 55 66 77", "email": "lotte@bloemenhuismaes.be", "bron": "Instagram", "punten": 7, "zwarte_lijst": False},
    }
    verzoeken = {
        201: {"klant": 101, "omschrijving": "Verjaardagstaart met naam 'Lina' en cupcakes voor alle kinderen", "soort": "Verjaardag",
              "status": "Aanvaard", "kostenraming": 115.0, "lijnen": [(7, 1), (8, 30)], "contract": 301},
        202: {"klant": 103, "omschrijving": "Cadeauvoucher voor elke medewerker bij het teamfeest", "soort": "Bedrijfsfeest",
              "status": "Raming bepaald", "kostenraming": 240.0, "lijnen": [(9, 24)], "contract": None},
        203: {"klant": 105, "omschrijving": "Bloemendecoratie op het picknickkleed", "soort": "Decoratie",
              "status": "Aangevraagd", "kostenraming": 0.0, "lijnen": [], "contract": None},
    }
    contracten = {
        301: {"klant": 101, "aanmaak": date(2027, 5, 3), "verval": date(2027, 5, 10), "verlengdagen": 0, "status": "Geboekt",
              "datum": date(2027, 5, 22), "tijd": time(14, 0), "plaats": "Citadelpark, Gent", "lijnen": [(4, 2)],
              "verzoek": 201, "korting": 0.0},
        302: {"klant": 102, "aanmaak": date(2027, 5, 4), "verval": date(2027, 5, 11), "verlengdagen": 0, "status": "Geboekt",
              "datum": date(2027, 5, 26), "tijd": time(12, 30), "plaats": "Blaarmeersen, Gent", "lijnen": [(1, 3), (6, 1)],
              "verzoek": None, "korting": 10.0},
        303: {"klant": 105, "aanmaak": date(2027, 5, 12), "verval": date(2027, 5, 19), "verlengdagen": 2, "status": "Verlengd",
              "datum": date(2027, 6, 5), "tijd": time(13, 0), "plaats": "Bourgoyen, Gent", "lijnen": [(3, 2)],
              "verzoek": None, "korting": 0.0},
        304: {"klant": 103, "aanmaak": date(2027, 5, 14), "verval": date(2027, 5, 21), "verlengdagen": 0, "status": "Verstuurd",
              "datum": date(2027, 6, 12), "tijd": time(12, 0), "plaats": "Kasteel van Laarne", "lijnen": [(8, 4), (7, 1)],
              "verzoek": None, "korting": 0.0},
        305: {"klant": 104, "aanmaak": date(2027, 4, 2), "verval": date(2027, 4, 9), "verlengdagen": 0, "status": "Geannuleerd",
              "datum": date(2027, 4, 24), "tijd": time(15, 0), "plaats": "Citadelpark, Gent", "lijnen": [(5, 1)],
              "verzoek": None, "korting": 0.0},
        306: {"klant": 102, "aanmaak": date(2027, 3, 20), "verval": date(2027, 3, 27), "verlengdagen": 0, "status": "Afgerond",
              "datum": date(2027, 4, 10), "tijd": time(11, 0), "plaats": "Gentbrugse Meersen", "lijnen": [(2, 2)],
              "verzoek": None, "korting": 0.0},
        307: {"klant": 105, "aanmaak": date(2027, 3, 1), "verval": date(2027, 3, 8), "verlengdagen": 3, "status": "Vervallen",
              "datum": date(2027, 3, 27), "tijd": time(13, 0), "plaats": "Bourgoyen, Gent", "lijnen": [(9, 1)],
              "verzoek": None, "korting": 0.0},
    }
    leveringen = {
        401: {"contract": 301, "status": "Gepland", "restbetaald": False, "bevestigd": True},
        402: {"contract": 302, "status": "Gepland", "restbetaald": False, "bevestigd": False},
        403: {"contract": 306, "status": "Geleverd", "restbetaald": True, "bevestigd": True},
        404: {"contract": 305, "status": "Geweigerd", "restbetaald": False, "bevestigd": True},
    }
    leveranciers = {
        501: {"naam": "Bakkerij Janssens", "adres": "Brabantdam 20, 9000 Gent", "tel": "09 225 11 22", "email": "info@bakkerijjanssens.be"},
        502: {"naam": "Slagerij Peeters", "adres": "Dendermondsesteenweg 140, 9040 Gent", "tel": "09 228 33 44", "email": "bestel@slagerijpeeters.be"},
        503: {"naam": "Groothandel Vermeulen", "adres": "Industrieweg 9, 9032 Wondelgem", "tel": "09 216 55 66", "email": "orders@vermeulen.be"},
    }
    bestellingen = {
        601: {"leverancier": 501, "datum": date(2027, 5, 17), "week": 21, "status": "Geregistreerd",
              "lijnen": [(1, 40, 0.60), (7, 1, 35.0), (8, 30, 2.10)]},
        602: {"leverancier": 503, "datum": date(2027, 5, 17), "week": 21, "status": "Geregistreerd",
              "lijnen": [(5, 100, 0.30), (3, 120, 0.80), (4, 30, 1.20)]},
        603: {"leverancier": 502, "datum": date(2027, 5, 18), "week": 21, "status": "Gewijzigd",
              "lijnen": [(2, 75, 1.40)]},
    }
    return dict(producten=producten, menus=menus, klanten=klanten, verzoeken=verzoeken, contracten=contracten,
                leveringen=leveringen, leveranciers=leveranciers, bestellingen=bestellingen)


if "data" not in st.session_state:
    st.session_state.data = startdata()
if "scherm" not in st.session_state:
    st.session_state.scherm, st.session_state.sel, st.session_state.historiek = "hoofdmenu", {}, []

D = st.session_state.data


# ---------------------------------------------------------------------------
# Navigatie
# ---------------------------------------------------------------------------
SCHERMEN = {  # id: (titel, stereotype)
    "hoofdmenu": ("Hoofdmenu", "Window"),
    "klanten": ("Klanten", "Form"), "nieuwe_klant": ("Nieuwe klant", "Form"), "klantdetail": ("Klantdetail", "Form"),
    "contracten": ("Contracten", "Form"), "nieuw_contract": ("Nieuw contract", "Form"), "contractdetail": ("Contractdetail", "Form"),
    "verzoeken": ("Speciale verzoeken", "Form"), "nieuw_verzoek": ("Nieuw speciaal verzoek", "Form"),
    "verzoekdetail": ("Detail speciaal verzoek", "Form"),
    "leveringen": ("Leveringen", "Form"), "leveringsdetail": ("Leveringsdetail", "Form"),
    "menus": ("Menu's", "Form"), "menudetail": ("Menudetail", "Form"),
    "bestellingen": ("Leveranciersbestellingen", "Form"), "nieuwe_bestelling": ("Nieuwe leveranciersbestelling", "Form"),
    "bestellingdetail": ("Detail leveranciersbestelling", "Form"),
    "producten": ("Producten", "Form"), "nieuw_product": ("Nieuw product", "Form"), "productdetail": ("Productdetail", "Form"),
    "leveranciers": ("Leveranciers", "Form"), "nieuwe_leverancier": ("Nieuwe leverancier", "Form"),
    "leverancierdetail": ("Leverancierdetail", "Form"),
    "rapporten": ("Rapporten", "Window"),
}


def ga(scherm: str, **sel) -> None:
    st.session_state.historiek.append((st.session_state.scherm, dict(st.session_state.sel)))
    st.session_state.scherm = scherm
    st.session_state.sel = {**st.session_state.sel, **sel}


def terug() -> None:
    if st.session_state.historiek:
        st.session_state.scherm, st.session_state.sel = st.session_state.historiek.pop()


def naar_hoofdmenu() -> None:
    st.session_state.scherm, st.session_state.sel, st.session_state.historiek = "hoofdmenu", {}, []


def knop(label: str, scherm: str, key: str, icon: str | None = None, **sel) -> None:
    """Navigatieknop: komt overeen met een <<Button>> + pijl in het navigatiediagram."""
    st.button(label, key=key, icon=icon, on_click=ga, args=(scherm,), kwargs=sel, width="stretch")


def opgeslagen(tekst: str = "Wijzigingen opgeslagen.") -> None:
    st.toast(tekst, icon="✅")


# ---------------------------------------------------------------------------
# Hulpfuncties
# ---------------------------------------------------------------------------
def euro(b: float) -> str:
    return f"€ {b:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def dmy(d: date) -> str:
    return d.strftime("%d/%m/%Y")


DAGEN = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]


def totaalprijs(c: dict) -> dict:
    sub = sum(D["menus"][m]["prijs"] * n for m, n in c["lijnen"])
    toeslag = sub * WEEKENDTOESLAG if c["datum"].weekday() >= 5 else 0.0
    extra = D["verzoeken"][c["verzoek"]]["kostenraming"] if c.get("verzoek") else 0.0
    totaal = sub + toeslag + extra - c.get("korting", 0.0)
    return {"subtotaal": sub, "toeslag": toeslag, "verzoek": extra, "korting": c.get("korting", 0.0), "totaal": totaal}


def nieuw_id(tabel: dict) -> int:
    return max(tabel) + 1 if tabel else 1


def maak_pdf(titel: str, regels: list[str]) -> bytes:
    """Maakt een eenvoudige PDF van één pagina (voor de <<Report>>-schermen)."""
    def esc(t: str) -> str:
        return t.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    tekst = ["BT", "/F1 18 Tf", "50 790 Td", f"({esc(titel)}) Tj", "/F1 11 Tf", "0 -30 Td"]
    for r in regels[:55]:
        tekst += [f"({esc(r)}) Tj", "0 -14 Td"]
    tekst.append("ET")
    stroom = "\n".join(tekst).encode("latin-1", "replace")
    objecten = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length " + str(len(stroom)).encode() + b" >>\nstream\n" + stroom + b"\nendstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
    ]
    out, posities = b"%PDF-1.4\n", []
    for i, obj in enumerate(objecten, start=1):
        posities.append(len(out))
        out += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objecten) + 1}\n0000000000 65535 f \n".encode()
    out += b"".join(f"{p:010d} 00000 n \n".encode() for p in posities)
    out += f"trailer\n<< /Size {len(objecten) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode()
    return out


def pdf_euro(b: float) -> str:
    return euro(b).replace("€", "EUR")


# ---------------------------------------------------------------------------
# Kop: klein logo, navigatiepad, titel met stereotype
# ---------------------------------------------------------------------------
def kop() -> None:
    logo_k, merk_k, knop_k1, knop_k2 = st.columns([0.7, 5.2, 1.4, 1.9], vertical_alignment="center")
    with logo_k:
        if LOGO.exists():
            st.image(str(LOGO), width=62)
    with merk_k:
        st.markdown("<div class='merk'>Posh PicNic<small>PICNIC CATERING</small></div>", unsafe_allow_html=True)
    if st.session_state.scherm != "hoofdmenu":
        with knop_k1:
            st.button("Terug", icon=":material/arrow_back:", on_click=terug, key="terug", width="stretch")
        with knop_k2:
            st.button("Hoofdmenu", icon=":material/home:", on_click=naar_hoofdmenu, key="home", width="stretch")
    st.markdown("<div class='gingham'></div>", unsafe_allow_html=True)

    pad = [SCHERMEN[s][0] for s, _ in st.session_state.historiek] + [f"<b>{SCHERMEN[st.session_state.scherm][0]}</b>"]
    st.markdown(f"<div class='pad'>{' › '.join(pad)}</div>", unsafe_allow_html=True)
    titel, stereo = SCHERMEN[st.session_state.scherm]
    st.markdown(f"<h2 style='margin:.1rem 0 .6rem 0'>{titel}<span class='stereo'>&lt;&lt;{stereo}&gt;&gt;</span></h2>",
                unsafe_allow_html=True)


def koppen(namen: list[str], breedtes: list[float]) -> list:
    kol = st.columns(breedtes, vertical_alignment="center")
    for k, n in zip(kol, namen):
        k.markdown(f"<span class='kop'>{n}</span>", unsafe_allow_html=True)
    return kol


# ---------------------------------------------------------------------------
# Hoofdmenu  <<Window>>
# ---------------------------------------------------------------------------
def hoofdmenu() -> None:
    st.write("Waar wil je mee aan de slag?")
    tegels = [
        ("Klanten", "klanten", ":material/groups:"),
        ("Menu's", "menus", ":material/restaurant_menu:"),
        ("Contracten", "contracten", ":material/contract:"),
        ("Speciale verzoeken", "verzoeken", ":material/cake:"),
        ("Leveringen", "leveringen", ":material/local_shipping:"),
        ("Leveranciersbestellingen", "bestellingen", ":material/inventory_2:"),
        ("Rapporten", "rapporten", ":material/insights:"),
    ]
    for rij in range(0, len(tegels), 4):
        kol = st.columns(4)
        for k, (label, scherm, icoon) in zip(kol, tegels[rij:rij + 4]):
            with k:
                knop(label, scherm, key=f"hm_{scherm}", icon=icoon)
    st.write("")
    a, b, c = st.columns(3)
    a.metric("Te verlengen of te ondertekenen", sum(c["status"] in ("Verstuurd", "Verlengd") for c in D["contracten"].values()))
    b.metric("Geboekte picknicks", sum(c["status"] == "Geboekt" for c in D["contracten"].values()))
    c.metric("Open speciale verzoeken", sum(v["status"] in ("Aangevraagd", "Raming bepaald") for v in D["verzoeken"].values()))


# ---------------------------------------------------------------------------
# Klanten
# ---------------------------------------------------------------------------
def klanten() -> None:
    z, n = st.columns([4, 1.4], vertical_alignment="bottom")
    zoek = z.text_input("Zoek een klant", placeholder="naam, bedrijf, e-mail…")
    with n:
        knop("Nieuwe klant", "nieuwe_klant", key="nieuwe_klant", icon=":material/person_add:")
    term = zoek.lower().strip()
    rijen = [(i, k) for i, k in D["klanten"].items()
             if not term or term in k["naam"].lower() or term in k["bedrijf"].lower() or term in k["email"].lower()]
    with st.container(border=True):
        koppen(["Nr.", "Naam", "Bedrijf", "Telefoon", "Punten", ""], [0.6, 2, 2, 1.6, 0.8, 1.4])
        for i, k in rijen:
            kol = st.columns([0.6, 2, 2, 1.6, 0.8, 1.4], vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(k["naam"] + ("  🚫" if k["zwarte_lijst"] else ""))
            kol[2].write(k["bedrijf"] or "–")
            kol[3].write(k["tel"])
            kol[4].write(str(k["punten"]))
            with kol[5]:
                knop("Bekijk klant", "klantdetail", key=f"bk_{i}", klant=i)
        if not rijen:
            st.info("Geen klant gevonden.")


def nieuwe_klant() -> None:
    with st.container(border=True):
        a, b = st.columns(2)
        naam = a.text_input("Naam *")
        bedrijf = b.text_input("Bedrijfsnaam (optioneel)")
        adres = a.text_input("Adres *")
        btw = b.text_input("Btw-nummer (optioneel)")
        tel = a.text_input("Telefoonnummer *")
        email = b.text_input("E-mailadres")
        bron = a.selectbox("Hoe leerde de klant Posh PicNic kennen?",
                           ["Mond-tot-mondreclame", "Instagram", "Facebook", "Website", "Beurs of evenement", "Andere"])

    def opslaan():
        if not naam or not adres or not tel:
            st.session_state.fout = "Vul minstens naam, adres en telefoonnummer in."
            return
        i = nieuw_id(D["klanten"])
        D["klanten"][i] = {"naam": naam, "bedrijf": bedrijf, "btw": btw, "adres": adres, "tel": tel, "email": email,
                           "bron": bron, "punten": 0, "zwarte_lijst": False}
        ga("klantdetail", klant=i)

    st.button("Opslaan", icon=":material/save:", on_click=opslaan, key="opslaan_klant")
    if st.session_state.pop("fout", None):
        st.error("Vul minstens naam, adres en telefoonnummer in.")


def klantdetail() -> None:
    i = st.session_state.sel.get("klant", next(iter(D["klanten"])))
    k = D["klanten"][i]
    links, rechts = st.columns([2, 1], gap="large")
    with links:
        with st.container(border=True):
            st.markdown(f"**Klantnummer {i}**")
            a, b = st.columns(2)
            k["naam"] = a.text_input("Naam", k["naam"], key=f"kn_{i}")
            k["bedrijf"] = b.text_input("Bedrijfsnaam", k["bedrijf"], key=f"kb_{i}")
            k["adres"] = a.text_input("Adres", k["adres"], key=f"ka_{i}")
            k["btw"] = b.text_input("Btw-nummer", k["btw"], key=f"kv_{i}")
            k["tel"] = a.text_input("Telefoonnummer", k["tel"], key=f"kt_{i}")
            k["email"] = b.text_input("E-mailadres", k["email"], key=f"ke_{i}")
            st.caption(f"Leerde Posh PicNic kennen via: {k['bron']}")
            k["zwarte_lijst"] = st.checkbox("Op de zwarte lijst", k["zwarte_lijst"], key=f"kz_{i}")
            st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_klant")
    with rechts:
        with st.container(border=True):
            st.metric("Loyaliteitspunten", k["punten"])
            st.caption("1 punt per bestelde picknick · bij 10 punten automatisch € 10 korting")
            if k["zwarte_lijst"]:
                st.error("Deze klant staat op de zwarte lijst.")
        knop("Bekijk contracten", "contracten", key="kd_contracten", icon=":material/contract:", klant_filter=i)
        knop("Nieuw speciaal verzoek", "nieuw_verzoek", key="kd_verzoek", icon=":material/cake:", klant=i)
        knop("Nieuw contract", "nieuw_contract", key="kd_contract", icon=":material/note_add:", klant=i)


# ---------------------------------------------------------------------------
# Contracten
# ---------------------------------------------------------------------------
def contracten() -> None:
    klant_filter = st.session_state.sel.get("klant_filter")
    a, b, c, d = st.columns([1.6, 1.6, 1.6, 1.4], vertical_alignment="bottom")
    status = a.multiselect("Status", STATUSSEN_CONTRACT, placeholder="Alle statussen")
    van = b.date_input("Leverdatum vanaf", value=None, format="DD/MM/YYYY")
    tot = c.date_input("Leverdatum tot", value=None, format="DD/MM/YYYY")
    with d:
        knop("Nieuw contract", "nieuw_contract", key="nieuw_contract", icon=":material/note_add:")
    if klant_filter:
        st.info(f"Contracten van {D['klanten'][klant_filter]['naam']}")
    rijen = [(i, x) for i, x in sorted(D["contracten"].items(), key=lambda t: t[1]["datum"])
             if (not status or x["status"] in status) and (not van or x["datum"] >= van) and (not tot or x["datum"] <= tot)
             and (not klant_filter or x["klant"] == klant_filter)]
    with st.container(border=True):
        b_ = [0.6, 1.8, 1.3, 1.9, 1.1, 1.1, 1.4]
        koppen(["Nr.", "Klant", "Leverdatum", "Plaats", "Totaal", "Status", ""], b_)
        for i, x in rijen:
            kol = st.columns(b_, vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(D["klanten"][x["klant"]]["naam"])
            kol[2].write(dmy(x["datum"]))
            kol[3].write(x["plaats"])
            kol[4].write(euro(totaalprijs(x)["totaal"]))
            kol[5].markdown(f"<span class='status'>{x['status']}</span>", unsafe_allow_html=True)
            with kol[6]:
                knop("Bekijk contract", "contractdetail", key=f"bc_{i}", contract=i)
        if not rijen:
            st.info("Geen contracten voor deze filter.")


def nieuw_contract() -> None:
    gekozen_klant = st.session_state.sel.get("klant")
    klant_ids = [i for i, k in D["klanten"].items() if not k["zwarte_lijst"]]
    links, rechts = st.columns([3, 2], gap="large")
    with links:
        with st.container(border=True):
            klant = st.selectbox("Klant", klant_ids, format_func=lambda i: f"{i} · {D['klanten'][i]['naam']}",
                                 index=klant_ids.index(gekozen_klant) if gekozen_klant in klant_ids else 0)
            a, b = st.columns(2)
            datum = a.date_input("Leverdatum", value=date.today() + timedelta(days=14), min_value=date.today(), format="DD/MM/YYYY")
            tijd = b.time_input("Tijdstip", value=time(12, 0), step=timedelta(minutes=30))
            plaats = st.text_input("Plaats", "Citadelpark, Gent")
            beschikbaar = [m for m, x in D["menus"].items() if x["beschikbaar"]]
            menus = st.multiselect("Standaardmenu's", beschikbaar, default=[1],
                                   format_func=lambda m: f"Menu {m} · {D['menus'][m]['naam']} ({euro(D['menus'][m]['prijs'])})")
            lijnen = [(m, st.number_input(f"Aantal picknicks · menu {m}", 1, 50, 1, key=f"nc_{m}")) for m in menus]
            korting = LOYALITEITSKORTING if D["klanten"][klant]["punten"] >= 10 else 0.0
    concept = {"klant": klant, "datum": datum, "lijnen": lijnen, "verzoek": None, "korting": korting}
    p = totaalprijs(concept)
    with rechts:
        with st.container(border=True):
            st.markdown(f"**{DAGEN[datum.weekday()].capitalize()} {dmy(datum)} om {tijd.strftime('%H:%M')}**")
            st.write(f"Menu's: {euro(p['subtotaal'])}")
            if p["toeslag"]:
                st.write(f"Weekendtoeslag (10 %): {euro(p['toeslag'])}")
            if korting:
                st.write(f"Loyaliteitskorting: − {euro(korting)}")
            st.markdown(f"<span class='totaal'>Totaalprijs: {euro(p['totaal'])}</span>", unsafe_allow_html=True)
            st.caption(f"Voorschot (50 %) binnen 5 werkdagen: {euro(p['totaal'] / 2)}")

    def opslaan():
        if not lijnen:
            return
        i = nieuw_id(D["contracten"])
        D["contracten"][i] = {"klant": klant, "aanmaak": date.today(), "verval": date.today() + timedelta(days=7),
                              "verlengdagen": 0, "status": "Verstuurd", "datum": datum, "tijd": tijd, "plaats": plaats,
                              "lijnen": lijnen, "verzoek": None, "korting": korting}
        D["leveringen"][nieuw_id(D["leveringen"])] = {"contract": i, "status": "Gepland", "restbetaald": False, "bevestigd": False}
        ga("contractdetail", contract=i)

    st.button("Opslaan", icon=":material/send:", on_click=opslaan, key="opslaan_contract",
              help="Het contract wordt automatisch naar de klant verstuurd.")


def contractdetail() -> None:
    i = st.session_state.sel.get("contract", next(iter(D["contracten"])))
    c = D["contracten"][i]
    k = D["klanten"][c["klant"]]
    p = totaalprijs(c)
    levering = next((lid for lid, l in D["leveringen"].items() if l["contract"] == i), None)
    links, rechts = st.columns([2, 1], gap="large")
    with links:
        with st.container(border=True):
            st.markdown(f"**Contract {i}** · <span class='status'>{c['status']}</span>", unsafe_allow_html=True)
            a, b = st.columns(2)
            a.write(f"**Klant:** {k['naam']}")
            b.write(f"**Leverdatum:** {DAGEN[c['datum'].weekday()]} {dmy(c['datum'])} om {c['tijd'].strftime('%H:%M')}")
            a.write(f"**Plaats:** {c['plaats']}")
            b.write(f"**Aangemaakt:** {dmy(c['aanmaak'])}")
            st.markdown("**Bestellijnen**")
            for m, n in c["lijnen"]:
                st.write(f"• {n} × menu {m} {D['menus'][m]['naam']} — {euro(D['menus'][m]['prijs'] * n)}")
            if c["verzoek"]:
                st.write(f"• Speciaal verzoek — {euro(p['verzoek'])}")
            if p["toeslag"]:
                st.write(f"• Weekendtoeslag (10 %) — {euro(p['toeslag'])}")
            if p["korting"]:
                st.write(f"• Loyaliteitskorting — − {euro(p['korting'])}")
            st.markdown(f"<span class='totaal'>Totaalprijs: {euro(p['totaal'])}</span>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown("**Opvolging**")
            a, b = st.columns(2)
            c["status"] = a.selectbox("Status", STATUSSEN_CONTRACT, index=STATUSSEN_CONTRACT.index(c["status"]), key=f"cs_{i}")
            verval = c["verval"] + timedelta(days=c["verlengdagen"])
            b.write(f"**Vervaldatum:** {dmy(verval)}")
            c["verlengdagen"] = b.number_input("Verlengdagen (max. 3)", 0, 3, c["verlengdagen"], key=f"cv_{i}")
            st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_contract")
    with rechts:
        regels = [f"Contract {i} - {k['naam']}", f"{k['adres']}", "",
                  f"Leverdatum: {dmy(c['datum'])} om {c['tijd'].strftime('%H:%M')} - {c['plaats']}", ""]
        regels += [f"{n} x menu {m} {D['menus'][m]['naam']}: {pdf_euro(D['menus'][m]['prijs'] * n)}" for m, n in c["lijnen"]]
        if c["verzoek"]:
            regels.append(f"Speciaal verzoek: {pdf_euro(p['verzoek'])}")
        if p["toeslag"]:
            regels.append(f"Weekendtoeslag (10%): {pdf_euro(p['toeslag'])}")
        if p["korting"]:
            regels.append(f"Loyaliteitskorting: -{pdf_euro(p['korting'])}")
        regels += ["", f"Totaal: {pdf_euro(p['totaal'])}", f"Voorschot (50%): {pdf_euro(p['totaal'] / 2)}",
                   f"Restbedrag bij levering: {pdf_euro(p['totaal'] / 2)}"]
        st.download_button("Download factuur", maak_pdf(f"Posh PicNic - Factuur {i}", regels),
                           file_name=f"factuur_{i}.pdf", mime="application/pdf", icon=":material/download:", width="stretch")
        knop("Bekijk klant", "klantdetail", key="cd_klant", icon=":material/person:", klant=c["klant"])
        if levering:
            knop("Bekijk levering", "leveringsdetail", key="cd_lev", icon=":material/local_shipping:", levering=levering)
        if c["verzoek"]:
            knop("Bekijk speciaal verzoek", "verzoekdetail", key="cd_verz", icon=":material/cake:", verzoek=c["verzoek"])


# ---------------------------------------------------------------------------
# Speciale verzoeken
# ---------------------------------------------------------------------------
STATUS_VERZOEK = ["Aangevraagd", "Raming bepaald", "Aanpassing gevraagd", "Aanvaard", "Geweigerd"]


def verzoeken() -> None:
    a, b = st.columns([4, 1.6], vertical_alignment="bottom")
    status = a.multiselect("Status", STATUS_VERZOEK, placeholder="Alle statussen")
    with b:
        knop("Nieuw speciaal verzoek", "nieuw_verzoek", key="nieuw_verzoek", icon=":material/add:")
    with st.container(border=True):
        b_ = [0.6, 1.6, 3, 1.1, 1.3, 1.6]
        koppen(["Nr.", "Klant", "Omschrijving", "Raming", "Status", ""], b_)
        for i, v in D["verzoeken"].items():
            if status and v["status"] not in status:
                continue
            kol = st.columns(b_, vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(D["klanten"][v["klant"]]["naam"])
            kol[2].write(v["omschrijving"])
            kol[3].write(euro(v["kostenraming"]) if v["kostenraming"] else "–")
            kol[4].markdown(f"<span class='status'>{v['status']}</span>", unsafe_allow_html=True)
            with kol[5]:
                knop("Bekijk speciaal verzoek", "verzoekdetail", key=f"bv_{i}", verzoek=i)


def nieuw_verzoek() -> None:
    gekozen_klant = st.session_state.sel.get("klant")
    klant_ids = [i for i, k in D["klanten"].items() if not k["zwarte_lijst"]]
    with st.container(border=True):
        klant = st.selectbox("Klant", klant_ids, format_func=lambda i: f"{i} · {D['klanten'][i]['naam']}",
                             index=klant_ids.index(gekozen_klant) if gekozen_klant in klant_ids else 0)
        a, b = st.columns([1, 2])
        soort = a.selectbox("Soort verzoek", ["Verjaardag", "Huwelijk", "Bedrijfsfeest", "Decoratie", "Andere"])
        omschrijving = b.text_input("Wens van de klant", placeholder="bv. verjaardagstaart met naam en cupcakes voor alle kinderen")
        st.markdown("**Verzoeklijnen**")
        producten = st.multiselect("Producten", list(D["producten"]),
                                   format_func=lambda p: f"{D['producten'][p]['omschrijving']} ({D['producten'][p]['categorie']})")
        lijnen = [(p, st.number_input(f"Aantal · {D['producten'][p]['omschrijving']}", 1, 500, 1, key=f"nv_{p}")) for p in producten]
        st.caption("Staat het product niet in de lijst? Maak het eerst aan via 'Nieuw product'.")

    def opslaan():
        i = nieuw_id(D["verzoeken"])
        D["verzoeken"][i] = {"klant": klant, "omschrijving": omschrijving or "(geen omschrijving)", "soort": soort,
                             "status": "Aangevraagd", "kostenraming": 0.0, "lijnen": lijnen, "contract": None}
        ga("verzoekdetail", verzoek=i)

    a, b, _ = st.columns([1.2, 1.2, 3])
    a.button("Opslaan", icon=":material/save:", on_click=opslaan, key="opslaan_verzoek", width="stretch")
    with b:
        knop("Nieuw product", "nieuw_product", key="nv_product", icon=":material/add_box:")


def verzoekdetail() -> None:
    i = st.session_state.sel.get("verzoek", next(iter(D["verzoeken"])))
    v = D["verzoeken"][i]
    links, rechts = st.columns([2, 1], gap="large")
    with links:
        with st.container(border=True):
            st.markdown(f"**Speciaal verzoek {i}** · {D['klanten'][v['klant']]['naam']} · "
                        f"<span class='status'>{v['status']}</span>", unsafe_allow_html=True)
            v["omschrijving"] = st.text_area("Wens van de klant", v["omschrijving"], key=f"vo_{i}")
            st.markdown("**Verzoeklijnen**")
            if not v["lijnen"]:
                st.caption("Nog geen producten op dit verzoek.")
            for n, (p, aantal) in enumerate(v["lijnen"]):
                a, b = st.columns([3, 1], vertical_alignment="center")
                a.write(D["producten"][p]["omschrijving"])
                nieuw = b.number_input("Aantal", 1, 500, aantal, key=f"vl_{i}_{n}", label_visibility="collapsed")
                v["lijnen"][n] = (p, nieuw)
        with st.container(border=True):
            st.markdown("**Kostenraming (menumanager)**")
            a, b = st.columns(2)
            v["kostenraming"] = a.number_input("Kostenraming (€)", 0.0, 10000.0, float(v["kostenraming"]), step=5.0, key=f"vk_{i}")
            v["status"] = b.selectbox("Status", STATUS_VERZOEK, index=STATUS_VERZOEK.index(v["status"]), key=f"vs_{i}")
            st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_verzoek")
    with rechts:
        if v["contract"]:
            knop("Bekijk contract", "contractdetail", key="vd_contract", icon=":material/contract:", contract=v["contract"])
        else:
            st.info("Zodra de klant het prijsvoorstel aanvaardt, wordt automatisch een contract aangemaakt.")


# ---------------------------------------------------------------------------
# Leveringen
# ---------------------------------------------------------------------------
def leveringen() -> None:
    a, b = st.columns([3, 1.6], vertical_alignment="bottom")
    dag = a.date_input("Leverdatum", value=None, format="DD/MM/YYYY")
    rijen = [(i, l, D["contracten"][l["contract"]]) for i, l in D["leveringen"].items()]
    rijen = sorted([r for r in rijen if not dag or r[2]["datum"] == dag], key=lambda r: (r[2]["datum"], r[2]["tijd"]))
    with b:
        regels = [f"{dmy(c['datum'])} {c['tijd'].strftime('%H:%M')} - {D['klanten'][c['klant']]['naam']} - {c['plaats']}"
                  for _, _, c in rijen]
        st.download_button("Download dagplanning", maak_pdf("Posh PicNic - Dagplanning leveringen", regels or ["Geen leveringen."]),
                           file_name="dagplanning.pdf", mime="application/pdf", icon=":material/download:", width="stretch")
    with st.container(border=True):
        b_ = [0.6, 1.3, 0.8, 1.8, 2, 1.1, 1.5]
        koppen(["Nr.", "Datum", "Uur", "Klant", "Plaats", "Status", ""], b_)
        for i, l, c in rijen:
            kol = st.columns(b_, vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(dmy(c["datum"]))
            kol[2].write(c["tijd"].strftime("%H:%M"))
            kol[3].write(D["klanten"][c["klant"]]["naam"])
            kol[4].write(c["plaats"])
            kol[5].markdown(f"<span class='status'>{l['status']}</span>", unsafe_allow_html=True)
            with kol[6]:
                knop("Bekijk levering", "leveringsdetail", key=f"bl_{i}", levering=i)
        if not rijen:
            st.info("Geen leveringen op deze dag.")


def leveringsdetail() -> None:
    i = st.session_state.sel.get("levering", next(iter(D["leveringen"])))
    l = D["leveringen"][i]
    c = D["contracten"][l["contract"]]
    links, rechts = st.columns([2, 1], gap="large")
    with links:
        with st.container(border=True):
            st.markdown(f"**Levering {i}** · contract {l['contract']} · {D['klanten'][c['klant']]['naam']}")
            st.write(f"**Datum:** {DAGEN[c['datum'].weekday()]} {dmy(c['datum'])} · **Plaats:** {c['plaats']}")
            a, b = st.columns(2)
            c["tijd"] = a.time_input("Leveruur (kleine wijziging op dezelfde dag)", c["tijd"], step=timedelta(minutes=15), key=f"lt_{i}")
            l["status"] = b.selectbox("Status", ["Gepland", "Geleverd", "Geweigerd"],
                                      index=["Gepland", "Geleverd", "Geweigerd"].index(l["status"]), key=f"ls_{i}")
            l["bevestigd"] = a.checkbox("Leveringsbevestiging verstuurd (dag op voorhand)", l["bevestigd"], key=f"lb_{i}")
            rest = totaalprijs(c)["totaal"] / 2
            l["restbetaald"] = b.checkbox(f"Restbedrag betaald ({euro(rest)})", l["restbetaald"], key=f"lr_{i}")
            st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_levering")
    with rechts:
        knop("Bekijk contract", "contractdetail", key="ld_contract", icon=":material/contract:", contract=l["contract"])


# ---------------------------------------------------------------------------
# Menu's
# ---------------------------------------------------------------------------
def menus() -> None:
    zoek = st.text_input("Zoek een menu", placeholder="bv. vegan, brunch, kinderen…").lower().strip()
    kol = st.columns(2)
    zichtbaar = [(m, x) for m, x in D["menus"].items() if not zoek or zoek in x["naam"].lower() or zoek in x["beschrijving"].lower()]
    for n, (m, x) in enumerate(zichtbaar):
        with kol[n % 2]:
            with st.container(border=True):
                st.markdown(f"### Menu {m} · {x['naam']}")
                st.write(f"_{x['beschrijving']}_")
                st.write(f"**{euro(x['prijs'])}** per picknick · weekend {euro(x['prijs'] * (1 + WEEKENDTOESLAG))}"
                         + ("" if x["beschikbaar"] else "  ·  ⛔ tijdelijk niet beschikbaar"))
                knop("Bekijk menu", "menudetail", key=f"bm_{m}", menu=m)


def menudetail() -> None:
    m = st.session_state.sel.get("menu", 1)
    x = D["menus"][m]
    links, rechts = st.columns([2, 1], gap="large")
    with links:
        with st.container(border=True):
            st.markdown(f"**Menu {m}**")
            x["naam"] = st.text_input("Naam", x["naam"], key=f"mn_{m}")
            x["beschrijving"] = st.text_area("Beschrijving", x["beschrijving"], key=f"mb_{m}")
            a, b = st.columns(2)
            x["prijs"] = a.number_input("Standaardprijs per picknick (€)", 0.0, 5000.0, x["prijs"], step=10.0, key=f"mp_{m}")
            x["beschikbaar"] = b.checkbox("Beschikbaar", x["beschikbaar"], key=f"ma_{m}")
            st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_menu")
    with rechts:
        with st.container(border=True):
            st.markdown("**Menuonderdelen**")
            for p, n in x["onderdelen"]:
                a, b = st.columns([2, 1.4], vertical_alignment="center")
                a.write(f"{n} × {D['producten'][p]['omschrijving']}")
                with b:
                    knop("Bekijk product", "productdetail", key=f"md_p_{p}", product=p)


# ---------------------------------------------------------------------------
# Leveranciersbestellingen, producten en leveranciers
# ---------------------------------------------------------------------------
def bestellingen() -> None:
    a, b, c = st.columns(3)
    with a:
        knop("Nieuwe bestelling", "nieuwe_bestelling", key="nieuwe_best", icon=":material/add_shopping_cart:")
    with b:
        knop("Producten", "producten", key="best_prod", icon=":material/category:")
    with c:
        knop("Leveranciers", "leveranciers", key="best_lev", icon=":material/storefront:")
    with st.container(border=True):
        b_ = [0.6, 2, 1.2, 0.8, 1.2, 1.2, 1.5]
        koppen(["Nr.", "Leverancier", "Besteldatum", "Week", "Totaal", "Status", ""], b_)
        for i, x in D["bestellingen"].items():
            kol = st.columns(b_, vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(D["leveranciers"][x["leverancier"]]["naam"])
            kol[2].write(dmy(x["datum"]))
            kol[3].write(str(x["week"]))
            kol[4].write(euro(sum(n * prijs for _, n, prijs in x["lijnen"])))
            kol[5].markdown(f"<span class='status'>{x['status']}</span>", unsafe_allow_html=True)
            with kol[6]:
                knop("Bekijk bestelling", "bestellingdetail", key=f"bb_{i}", bestelling=i)


def nieuwe_bestelling() -> None:
    with st.container(border=True):
        a, b = st.columns(2)
        lev = a.selectbox("Leverancier", list(D["leveranciers"]), format_func=lambda i: D["leveranciers"][i]["naam"])
        week = b.number_input("Weeknummer", 1, 53, 22)
        producten = st.multiselect("Producten", list(D["producten"]), format_func=lambda p: D["producten"][p]["omschrijving"])
        lijnen = []
        for p in producten:
            c, d = st.columns(2)
            n = c.number_input(f"Aantal · {D['producten'][p]['omschrijving']}", 1, 5000, 10, key=f"nb_n_{p}")
            prijs = d.number_input(f"Eenheidsprijs (€) · {D['producten'][p]['omschrijving']}", 0.0, 1000.0, 1.0, step=0.1, key=f"nb_p_{p}")
            lijnen.append((p, n, prijs))
        st.caption("Tip: bekijk eerst de contracten van de komende week om te weten wat er nodig is.")

    def opslaan():
        i = nieuw_id(D["bestellingen"])
        D["bestellingen"][i] = {"leverancier": lev, "datum": date.today(), "week": week, "status": "Geregistreerd", "lijnen": lijnen}
        ga("bestellingdetail", bestelling=i)

    st.button("Opslaan", icon=":material/save:", on_click=opslaan, key="opslaan_best")


def bestellingdetail() -> None:
    i = st.session_state.sel.get("bestelling", next(iter(D["bestellingen"])))
    x = D["bestellingen"][i]
    links, rechts = st.columns([2, 1], gap="large")
    with links:
        with st.container(border=True):
            st.markdown(f"**Bestelling {i}** · {D['leveranciers'][x['leverancier']]['naam']} · week {x['week']}")
            koppen(["Product", "Aantal", "Eenheidsprijs", "Lijntotaal"], [2.2, 1, 1.2, 1.2])
            for n, (p, aantal, prijs) in enumerate(x["lijnen"]):
                kol = st.columns([2.2, 1, 1.2, 1.2], vertical_alignment="center")
                kol[0].write(D["producten"][p]["omschrijving"])
                nieuw = kol[1].number_input("Aantal", 1, 5000, aantal, key=f"bd_{i}_{n}", label_visibility="collapsed")
                x["lijnen"][n] = (p, nieuw, prijs)
                kol[2].write(euro(prijs))
                kol[3].write(euro(nieuw * prijs))
            st.markdown(f"<span class='totaal'>Totaal: {euro(sum(a * b for _, a, b in x['lijnen']))}</span>", unsafe_allow_html=True)
            st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_best")
    with rechts:
        knop("Bekijk leverancier", "leverancierdetail", key="bd_lev", icon=":material/storefront:", leverancier=x["leverancier"])


def producten() -> None:
    a, b = st.columns([4, 1.4], vertical_alignment="bottom")
    zoek = a.text_input("Zoek een product").lower().strip()
    with b:
        knop("Nieuw product", "nieuw_product", key="nieuw_prod", icon=":material/add_box:")
    with st.container(border=True):
        b_ = [0.6, 2.6, 1.4, 1, 1.5]
        koppen(["Nr.", "Omschrijving", "Categorie", "Eenheid", ""], b_)
        for i, p in D["producten"].items():
            if zoek and zoek not in p["omschrijving"].lower():
                continue
            kol = st.columns(b_, vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(p["omschrijving"])
            kol[2].write(p["categorie"])
            kol[3].write(p["eenheid"])
            with kol[4]:
                knop("Bekijk product", "productdetail", key=f"bp_{i}", product=i)


def nieuw_product() -> None:
    with st.container(border=True):
        oms = st.text_input("Omschrijving *")
        a, b = st.columns(2)
        cat = a.selectbox("Categorie", ["Voeding", "Materiaal", "Extra"])
        eenheid = b.selectbox("Eenheid", ["stuk", "portie", "liter", "kg"])

    def opslaan():
        if not oms:
            return
        i = nieuw_id(D["producten"])
        D["producten"][i] = {"omschrijving": oms, "categorie": cat, "eenheid": eenheid}
        ga("productdetail", product=i)

    st.button("Opslaan", icon=":material/save:", on_click=opslaan, key="opslaan_prod")


def productdetail() -> None:
    i = st.session_state.sel.get("product", 1)
    p = D["producten"][i]
    with st.container(border=True):
        st.markdown(f"**Product {i}**")
        p["omschrijving"] = st.text_input("Omschrijving", p["omschrijving"], key=f"po_{i}")
        a, b = st.columns(2)
        cats = ["Voeding", "Materiaal", "Extra"]
        p["categorie"] = a.selectbox("Categorie", cats, index=cats.index(p["categorie"]), key=f"pc_{i}")
        p["eenheid"] = b.text_input("Eenheid", p["eenheid"], key=f"pe_{i}")
        in_menus = [f"menu {m}" for m, x in D["menus"].items() if any(q == i for q, _ in x["onderdelen"])]
        st.caption("Gebruikt in: " + (", ".join(in_menus) if in_menus else "nog geen enkel menu"))
        st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_prod")


def leveranciers() -> None:
    a, b = st.columns([4, 1.4], vertical_alignment="bottom")
    zoek = a.text_input("Zoek een leverancier").lower().strip()
    with b:
        knop("Nieuwe leverancier", "nieuwe_leverancier", key="nieuwe_lev", icon=":material/add_business:")
    with st.container(border=True):
        b_ = [0.6, 2.2, 2.6, 1.4, 1.6]
        koppen(["Nr.", "Naam", "Adres", "Telefoon", ""], b_)
        for i, l in D["leveranciers"].items():
            if zoek and zoek not in l["naam"].lower():
                continue
            kol = st.columns(b_, vertical_alignment="center")
            kol[0].write(str(i))
            kol[1].write(l["naam"])
            kol[2].write(l["adres"])
            kol[3].write(l["tel"])
            with kol[4]:
                knop("Bekijk leverancier", "leverancierdetail", key=f"bl2_{i}", leverancier=i)


def nieuwe_leverancier() -> None:
    with st.container(border=True):
        a, b = st.columns(2)
        naam = a.text_input("Naam *")
        adres = b.text_input("Adres")
        tel = a.text_input("Telefoonnummer")
        email = b.text_input("E-mailadres")

    def opslaan():
        if not naam:
            return
        i = nieuw_id(D["leveranciers"])
        D["leveranciers"][i] = {"naam": naam, "adres": adres, "tel": tel, "email": email}
        ga("leverancierdetail", leverancier=i)

    st.button("Opslaan", icon=":material/save:", on_click=opslaan, key="opslaan_lev")


def leverancierdetail() -> None:
    i = st.session_state.sel.get("leverancier", next(iter(D["leveranciers"])))
    l = D["leveranciers"][i]
    with st.container(border=True):
        st.markdown(f"**Leverancier {i}**")
        a, b = st.columns(2)
        l["naam"] = a.text_input("Naam", l["naam"], key=f"lvn_{i}")
        l["adres"] = b.text_input("Adres", l["adres"], key=f"lva_{i}")
        l["tel"] = a.text_input("Telefoonnummer", l["tel"], key=f"lvt_{i}")
        l["email"] = b.text_input("E-mailadres", l["email"], key=f"lve_{i}")
        aantal = sum(x["leverancier"] == i for x in D["bestellingen"].values())
        st.caption(f"Aantal geregistreerde bestellingen: {aantal}")
        st.button("Wijzigingen opslaan", icon=":material/save:", on_click=opgeslagen, key="save_lev")


# ---------------------------------------------------------------------------
# Rapporten  <<Window>> met drie <<Report>>-downloads
# ---------------------------------------------------------------------------
def rapporten() -> None:
    st.write("Download de marketinggegevens als PDF.")
    bronnen = {}
    for k in D["klanten"].values():
        bronnen[k["bron"]] = bronnen.get(k["bron"], 0) + 1
    r_bron = [f"{b}: {n} klant(en)" for b, n in sorted(bronnen.items(), key=lambda t: -t[1])]
    r_loy = [f"{k['naam']}: {k['punten']} punten" for k in sorted(D["klanten"].values(), key=lambda k: -k["punten"])]
    r_niet = [f"Contract {i} - {D['klanten'][c['klant']]['naam']} - verstuurd op {dmy(c['aanmaak'])}"
              for i, c in D["contracten"].items() if c["status"] == "Vervallen"] or ["Geen niet-ondertekende contracten."]
    a, b, c = st.columns(3)
    for kol, (label, titel, regels, bestand) in zip((a, b, c), [
        ("Marketingbronnen", "Rapport marketingbronnen", r_bron, "marketingbronnen.pdf"),
        ("Loyaliteit klanten", "Rapport loyaliteit klanten", r_loy, "loyaliteit_klanten.pdf"),
        ("Niet-ondertekende contracten", "Rapport niet-ondertekende contracten", r_niet, "niet_ondertekende_contracten.pdf"),
    ]):
        with kol:
            with st.container(border=True):
                st.markdown(f"**{label}**")
                st.caption(f"{len(regels)} regel(s)")
                st.download_button(label, maak_pdf(f"Posh PicNic - {titel}", regels), file_name=bestand,
                                   mime="application/pdf", icon=":material/download:", width="stretch", key=f"rap_{bestand}")


# ---------------------------------------------------------------------------
# Router
# ---------------------------------------------------------------------------
kop()
globals()[st.session_state.scherm]()
st.markdown("<div class='gingham' style='margin-top:1.5rem'></div>", unsafe_allow_html=True)
st.caption("Mock-up voor WS04 · fictieve gegevens · geen databank")
