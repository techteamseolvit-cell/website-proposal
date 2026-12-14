"""Helpers shared by the lote-1 data modules (Solis, Alcantara, Linares)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def img_if(key, name, ext="webp"):
    """Return 'img/<name>.<ext>' only when the file exists (missing service photos become placeholders)."""
    return f"img/{name}.{ext}" if (ROOT / key / "img" / f"{name}.{ext}").exists() else None


def make_S(call):
    def S(slug, name, kw, img, alt, summary, meta, h2, paras, includes, why, faqs):
        faqs = list(faqs) + [("How do I get an estimate?", call)]
        return dict(slug=slug, name=name, kw=kw, img=img, alt=alt, summary=summary, meta=meta, lead=summary, h2=h2,
                    paras=paras, includes=includes, why=why, faqs=faqs)
    return S
