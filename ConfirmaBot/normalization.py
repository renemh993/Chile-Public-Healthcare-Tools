"""Selected standalone utilities from the May 2026 ConfirmaBot snapshot."""
import datetime
import re
import unicodedata


def strip_accents(s: str) -> str:
    s = str(s or "")
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def normalize_text(s: str) -> str:
    return re.sub(r"\s+", " ", strip_accents(str(s or "").strip())).upper()


def normalize_date_str(s: str) -> str:
    s = str(s or "").strip()
    try:
        s = re.sub(r"\s*([/-])\s*", r"\1", s)
        s = re.sub(r"\s+", " ", s).strip()
    except Exception:
        pass
    for fmt in ("%d-%m-%Y", "%d/%m/%Y", "%Y-%m-%d", "%Y/%m/%d"):
        try:
            dt = datetime.datetime.strptime(s, fmt).date()
            return dt.strftime("%d-%m-%Y")
        except ValueError:
            continue
    return s


def normalize_time_str(s: str) -> str:
    s = str(s or "").strip()
    for fmt in ("%H:%M", "%H:%M:%S"):
        try:
            t = datetime.datetime.strptime(s, fmt).time()
            return f"{t.hour:02d}:{t.minute:02d}"
        except ValueError:
            continue
    m = re.match(r"^(\d{1,2}):(\d{1,2})", s)
    if m:
        hh = int(m.group(1)); mm = int(m.group(2))
        return f"{hh:02d}:{mm:02d}"
    return s
