"""Compact kit for the lote-6 sites (SBA / Angi prospects): short config in, lote3 spec out."""
from lote3 import build
from data_lote3a import sv


def mk(c):
    """c: dict with the facts of one company; everything else has defaults."""
    city, loc, name, short, ph = c["city"], c["loc"], c["name"], c["short"], c["phone"]
    call = f"Call {ph} or use the contact page and describe your project."
    tail = f"Free estimates. Call {ph}."
    svcs = []
    for slug, nm, summ, p1, inc, img in c["services"]:
        svcs.append(sv(slug, nm, nm, summ, f"{nm} in {loc}", p1,
                       c.get("p2", f"One crew means clear communication and a clean job site from the first visit to the final walkthrough."),
                       inc, c.get("why", "Careful planning and honest pricing keep every job on schedule."),
                       (f"Do you offer free estimates?", "Yes, call us and we will visit, listen and give you a clear price."),
                       (f"Do you serve {city}?", f"Yes, we work in {city} and nearby towns."), img=img))
    n = len(svcs)
    areas = c["areas"]
    spec = dict(
        key=c["key"], name=name, short=short, trade=c["trade"], city=city, loc=loc, region=c["region"], areas=areas,
        phone=ph, email=c.get("email"), address=c.get("address"), old_url=c["old_url"], schema=c.get("schema", "GeneralContractor"),
        call=call, cta_tail=tail, logo=c.get("logo"), blurb=c["blurb"], pal=c["pal"],
        fonts=c.get("fonts", "https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=Inter:wght@400;500;600&display=swap"),
        head=c.get("head", "'Poppins',system-ui,sans-serif"), sans="'Inter',system-ui,sans-serif",
        bold=dict(c=c["bold_c"], em=c["bold_em"], tex="tex-a"), bold_c=c["bold_c"],
        hv="bg", hero=c["hero"], hero_alt=c["hero_alt"], meta=c["meta"], eyebrow=c["eyebrow"], h1=c["h1"], lead=c["lead"],
        strip=c["strip"], svc_h2=c.get("svc_h2", "Our services"), svc_p=c["svc_p"],
        about_h2=c["about_h2"], about_p=c["about_p"], why_h2=c.get("why_h2", f"Why {city} homeowners choose {short}."),
        stats=c["stats"], about_meta=f"About {name}, serving {c['region']} from {loc}.", about_lead=c["about_lead"], about_img=c["about_img"],
        about_alt=c["about_alt"], tag=c["tag"], about_h2b=c["about_h2b"], about_paras=c["about_paras"], checks=c["checks"],
        values=c["values"], process=c.get("process", [("Call us", "Tell us about your project."), ("Free estimate", "We visit and give a clear price."),
                                                      ("Work", "Skilled crews do the job carefully."), ("Walkthrough", "We review the finished work with you.")]),
        pj_intro=c["pj_intro"], pj_meta=f"Project gallery for {name} in {loc}.", projects=c["projects"],
        svc=c.get("svc", "tiles"), cta_photo=c["cta_photo"], cta_img="img/tex-a.webp", footer_img="img/tex-b.webp", footer_bg=c["pal"]["dark"],
        marq=c.get("marq", "outline"), strip_v="pillrow", slides=c["slides"], services=svcs, soft_imgs=c.get("soft", ()))
    co = build(spec)
    return co
