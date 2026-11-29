import csv
import hashlib
import io
import json
from datetime import UTC, datetime

import streamlit as st
from pypdf import PdfReader

from engine import analyze, validate_rules

st.set_page_config(page_title="FallKlar – Demonstrator", layout="wide")
st.title("FallKlar")
st.caption("Unterlagen prüfen · Fundstellen ansehen · Menschen entscheiden")
st.warning(
    "Demonstrator ausschließlich für erfundene Testdaten. Keine medizinische oder rechtliche Prüfung. Keine produktive Klientenakte."
)
st.info(
    "Keine externen KI-Aufrufe. Bei lokalem Start werden Dokumente im Arbeitsspeicher des lokalen Prozesses verarbeitet. Nicht auf einem öffentlichen Server betreiben."
)

DEFAULT = [
    {"name": "Anmeldeformular", "keywords": ["anmeldeformular", "anmeldung zur beratung"]},
    {"name": "Einwilligungsunterlage", "keywords": ["einwilligung", "einverständniserklärung"]},
    {"name": "Nachweis laut Testcheckliste", "keywords": ["musternachweis"]},
]
with st.sidebar:
    st.header("Testcheckliste")
    st.caption(
        "Begriffe dienen nur als Suchhinweise. Ein Treffer beweist weder Dokumenttyp noch Gültigkeit, Unterschrift oder Vollständigkeit."
    )
    rule_text = st.text_area("Regeln als JSON", value=json.dumps(DEFAULT, ensure_ascii=False, indent=2), height=310)
    case_id = st.text_input("Fiktive Vorgangskennung", "TEST-001", max_chars=80)
    if st.button("Sitzung zurücksetzen"):
        st.session_state.clear()
        st.rerun()
try:
    rules = validate_rules(json.loads(rule_text))
except (ValueError, TypeError, json.JSONDecodeError) as e:
    st.error(f"Checkliste ungültig: {e}")
    st.stop()

st.subheader("1. Erfundene Dokumente hochladen")
ack = st.checkbox("Ich verwende ausschließlich erfundene Testdaten.")
uploads = st.file_uploader(
    "PDF oder TXT; maximal 10 Dateien mit jeweils 5 MB",
    type=["pdf", "txt"],
    accept_multiple_files=True,
    disabled=not ack,
)
if not ack or not uploads:
    st.stop()
if len(uploads) > 10:
    st.error("Maximal 10 Dateien zulässig.")
    st.stop()

docs = []
errors = []
for index, upload in enumerate(uploads):
    raw = upload.getvalue()
    if len(raw) > 5 * 1024 * 1024:
        errors.append(f"{upload.name}: größer als 5 MB, nicht verarbeitet.")
        continue
    pages = []
    try:
        if upload.name.lower().endswith(".pdf"):
            reader = PdfReader(io.BytesIO(raw))
            if reader.is_encrypted:
                raise ValueError("Verschlüsseltes PDF wird nicht unterstützt")
            if len(reader.pages) > 50:
                raise ValueError("Maximal 50 Seiten je PDF")
            for n, page in enumerate(reader.pages, 1):
                text = page.extract_text() or ""
                if len(text) > 100000:
                    raise ValueError("Zu viel Text auf einer Seite")
                pages.append({"page": n, "text": text})
        else:
            text = raw.decode("utf-8-sig")
            if len(text) > 300000:
                raise ValueError("TXT enthält zu viel Text")
            pages = [{"page": 1, "text": text}]
        doc_id = f"{index + 1}-{hashlib.sha256(raw).hexdigest()[:12]}"
        docs.append({"id": doc_id, "name": upload.name, "sha256": hashlib.sha256(raw).hexdigest(), "pages": pages})
    except Exception as e:
        errors.append(
            f"{upload.name}: Verarbeitung fehlgeschlagen ({type(e).__name__}). Bitte unverschlüsseltes Text-PDF oder UTF-8-TXT verwenden."
        )
for error in errors:
    st.error(error)
if not docs:
    st.stop()
empty_pages = [f"{d['name']}, Seite {p['page']}" for d in docs for p in d["pages"] if not p["text"].strip()]
if empty_pages:
    st.warning(
        "Kein auslesbarer Text: "
        + "; ".join(empty_pages)
        + ". Keine OCR vorhanden; diese Seiten konnten nicht geprüft werden."
    )
run_key = hashlib.sha256(
    json.dumps({"rules": rules, "docs": [d["id"] for d in docs]}, sort_keys=True).encode()
).hexdigest()[:16]
results = analyze(docs, rules)
st.subheader("2. Suchhinweise und manuelle Prüfung")
st.caption(
    "Es werden ausschließlich explizite Suchbegriffe gesucht. Negationen und fachliche Zusammenhänge werden nicht verstanden. Auch 'Einwilligung fehlt' kann einen Treffer auslösen."
)
review = []
for i, result in enumerate(results):
    with st.expander(
        result["name"] + (" — Suchhinweis gefunden" if result["matches"] else " — nicht gefunden"), expanded=True
    ):
        if not result["matches"]:
            st.write("Kein Suchbegriff im ausgelesenen Text gefunden. Das ist kein Beweis, dass die Unterlage fehlt.")
        for match in result["matches"]:
            st.caption(f"Datei: {match['document']} | Seite: {match['page']} | Begriff: {match['keyword']}")
            st.text(match["excerpt"])
        decision = st.selectbox(
            "Fachliche Entscheidung",
            [
                "Ungeprüft",
                "Vorhanden und manuell geprüft",
                "Fehlt – manuell bestätigt",
                "Nicht erforderlich",
                "Rückfrage erforderlich",
            ],
            key=f"decision-{run_key}-{i}",
        )
        note = st.text_area("Prüfnotiz (nur erfundene Daten)", key=f"note-{run_key}-{i}", max_chars=2000)
        review.append({"item": result["name"], "decision": decision, "note": note, "matches": result["matches"]})

st.subheader("3. Rückfrage vorbereiten")
missing = [r["item"] for r in review if r["decision"] == "Fehlt – manuell bestätigt"]
if missing:
    draft = (
        "Guten Tag,\n\nfür den Testvorgang "
        + case_id
        + " bitten wir nach manueller Prüfung um folgende Unterlagen:\n\n"
        + "\n".join("- " + x for x in missing)
        + "\n\nFalls die Unterlagen bereits eingereicht wurden, geben Sie uns bitte kurz Bescheid.\n\nFreundliche Grüße"
    )
    st.text_area("Entwurf – wird nicht versendet", draft, height=230)
else:
    st.write("Erst manuell bestätigte fehlende Unterlagen erscheinen im Rückfrageentwurf.")

st.subheader("4. Prüfstand exportieren")
st.caption(
    "Exporte enthalten Dokumentnamen und Textauszüge. Sie werden als lokale Dateien heruntergeladen. Der Export ist kein revisionssicheres Auditprotokoll."
)
report = {
    "prototype": True,
    "case_id": case_id,
    "exported_at": datetime.now(UTC).isoformat(),
    "checklist": rules,
    "documents": [{"name": d["name"], "sha256": d["sha256"]} for d in docs],
    "read_errors": errors,
    "unreadable_pages": empty_pages,
    "review": review,
}
st.download_button(
    "Prüfbericht als JSON",
    json.dumps(report, ensure_ascii=False, indent=2),
    file_name="fallklar-pruefbericht.json",
    mime="application/json",
)
buffer = io.StringIO()
writer = csv.writer(buffer)
writer.writerow(["Prüfpunkt", "Entscheidung", "Notiz", "Suchhinweise"])


def safe(value):
    value = str(value)
    return "'" + value if value.lstrip().startswith(("=", "+", "-", "@")) else value


for r in review:
    writer.writerow([safe(r["item"]), safe(r["decision"]), safe(r["note"]), len(r["matches"])])
st.download_button(
    "Prüfliste als CSV", buffer.getvalue().encode("utf-8-sig"), file_name="fallklar-pruefliste.csv", mime="text/csv"
)
with st.expander("Ausgelesenen Quelltext ansehen"):
    for d in docs:
        st.write(d["name"])
        for p in d["pages"]:
            st.caption(f"Seite {p['page']}")
            st.text(p["text"] or "[Kein auslesbarer Text]")
