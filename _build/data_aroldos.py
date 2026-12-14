from lote_common import img_if, make_S

KEY = "aroldos-painting"
LOC = "Lynn, MA"
CALL = "Call (978) 386-8002 or use the contact page and describe your project."
S = make_S(CALL)
I = lambda n: img_if(KEY, n)
P = lambda n: f"img/{n}.webp"

projects = [
    dict(img=P("interior-living"), alt="Living room with freshly painted walls and trim", cap="Living room", cat="interior-painting", soft=True),
    dict(img=P("house-porch"), alt="Blue house with a wraparound porch after repainting", cap="Exterior repaint", cat="exterior-painting"),
    dict(img=P("interior-bedroom"), alt="Painted bedroom with light walls and dark doors", cap="Bedroom", cat="interior-painting"),
    dict(img=P("house-gray"), alt="Gray house with white trim after painting", cap="Gray exterior", cat="exterior-painting", soft=True),
    dict(img=P("deck-stained"), alt="Porch deck stained a rich red-brown", cap="Stained deck", cat="carpentry-decks", soft=True),
    dict(img=P("walls-empty"), alt="Empty room with smooth, freshly finished walls", cap="Finished walls", cat="drywall-plastering"),
    dict(img=P("interior-library"), alt="Small study with painted walls and a bookcase", cap="Study", cat="interior-painting", soft=True),
    dict(img=P("house-gray-porch"), alt="Two-story gray house with a white porch rail", cap="Porch and trim", cat="exterior-painting", soft=True),
    dict(img=P("house-deck"), alt="White house with a new deck and railing", cap="New deck", cat="carpentry-decks"),
    dict(img=P("interior-prep"), alt="Living room prepped with drop cloths before painting", cap="Prep work", cat="interior-painting"),
    dict(img=P("walls-closet"), alt="Smooth finished wall with two white closet doors", cap="Smooth walls", cat="drywall-plastering"),
    dict(img=P("house-blue"), alt="Blue three-story house with a front stoop", cap="Blue exterior", cat="exterior-painting"),
]
for nm, alt, cap, cat in [("svc-power-washing-b", "Power washing a house siding", "Power washing", "power-washing"),
                          ("svc-gutters-b", "Clean gutters along a roofline", "Gutters", "gutters")]:
    if I(nm):
        projects.append(dict(img=I(nm), alt=alt, cap=cap, cat=cat))

CO = dict(
    key=KEY, name="Aroldo’s Painting", short="Aroldo’s",
    trade="Painting & Carpentry", city="Lynn", state="MA", loc=LOC, region="Lynn & the North Shore",
    areas=["Lynn", "Salem", "Peabody", "Swampscott", "Saugus", "Marblehead", "Revere"],
    phone="(978) 386-8002", tel="9783868002", email="aroldoesteban3@gmail.com",
    address=dict(street="21 Bradford Rd", zip="01904"), hours=None, languages=None, social=[],
    old_url="https://aroldospaintingpro.com/", schema_type="HousePainter",
    cta="Get a Free Quote", cta_short="Free Quote", free=True,
    logo="img/logo.png",
    footer_blurb="Interior and exterior painting, drywall, carpentry, power washing and gutters in Lynn, MA. Fully licensed and insured, with over 10 years of experience.",
    theme=dict(
        fonts="https://fonts.googleapis.com/css2?family=Roboto+Slab:wght@600;700;800&family=Nunito+Sans:wght@400;600;700&display=swap",
        vars={"ink": "#101820", "bg": "#F5F9FC", "soft": "#E1F0FA", "dark": "#12304D", "accent": "#3CB4FC", "accent-hi": "#3CB4FC",
              "accent-ink": "#0A639F", "on-accent": "#101820", "mute": "#46566A", "r": "12px",
              "head": "'Roboto Slab',Georgia,serif", "sans": "'Nunito Sans',system-ui,sans-serif"}),
    hero_variant="angle", hero_alt="Living room with freshly painted walls and trim",
    hero_img=P("ai-interior"), card_img=P("ai-interior"), projects_hero="img/hero-projects.webp", contact_hero="img/hero-contact.webp",
    home=dict(
        meta="Aroldo's Painting in Lynn, MA: interior and exterior painting, level 5 drywall finishing, carpentry, power washing and gutters. Fully licensed and insured. Call (978) 386-8002.",
        eyebrow="Interior · Exterior · Drywall",
        h1="Professional Painting in <em>Lynn, MA</em>",
        lead="A friendly, experienced crew for interior and exterior painting, level 5 drywall finishing and carpentry, with personal color consultations on request.",
        strip=[("10+ years", "of painting experience"), ("6 services", "paint to gutters"), ("Licensed & insured", "full coverage"), ("One call", "(978) 386-8002")],
        services_h2="Painting and finishing services in Lynn",
        services_p="From the first color consultation to the final coat, one crew handles the details.",
        about_h2="Creating a masterpiece, one room at a time.",
        about_p="Aroldo's Painting is passionate about long-lasting results, using quality materials with careful craftsmanship and speed.",
        why_h2="Why Lynn homeowners choose Aroldo’s.",
        why=[]),
    stats=[(10, "+", "years of experience", False), (6, "", "services, one crew", False), (5, "", "level of drywall finish", True), (1, "", "call to get started", False)],
    about=dict(
        meta="About Aroldo's Painting, a fully licensed and insured painting company in Lynn, MA with over ten years of experience in interior and exterior painting.",
        hero="img/hero-about.webp", lead="A Lynn painting company with over ten years of experience and a friendly, tidy crew.",
        img=P("house-porch"), alt="Blue house with a wraparound porch after repainting", tag="Licensed & insured",
        h2="Painting done with care and a positive outlook.",
        paras=[
            "Aroldo's Painting is a top-rated interior and exterior painting company in Lynn, Massachusetts. Our experienced team is passionate about beautiful, long-lasting results for every painting project.",
            "We use only the best materials, delivered with quality craftsmanship and speed. We offer a personalized color consultation on request, so you can be confident in the colors you choose.",
            "Our team is friendly and knowledgeable, whatever the size of the project. We keep you in the loop at every stage, and we are fully licensed and insured.",
        ],
        checks=["Interior and exterior painting", "Level 5 drywall finishing", "Fully licensed and insured", "Color consultations on request"],
        values=[("Craftsmanship", "Careful prep and clean lines on every surface."), ("Communication", "We keep you informed at each stage of the job."), ("Satisfaction", "We guarantee satisfaction with the finished work.")]),
    process=[("Call us", "Tell us about your project and your timing."),
             ("Free quote", "We visit, advise on colors and give a clear price."),
             ("Prep and paint", "Careful protection, prep and clean finishing."),
             ("Final walkthrough", "We check every room and detail with you.")],
    projects_intro="Interior and exterior painting, drywall finishing and carpentry from recent Aroldo's Painting jobs.",
    projects_meta="Photo gallery of painting projects by Aroldo's Painting in Lynn, MA: interior and exterior painting, drywall finishing and decks.",
    projects=projects,
    services=[
        S("interior-painting", "Interior Painting", "Interior Painting", P("ai-interior"), "Freshly painted living room with clean trim",
          "Residential and commercial interior painting with clean lines and lasting color.",
          "Interior painting in Lynn, MA by Aroldo's Painting. Residential and commercial. Free quotes. Call (978) 386-8002.",
          "Interior painting in Lynn, MA",
          ["Fresh paint changes how a room feels. We paint walls, ceilings and trim in homes and businesses, with careful protection of floors and furniture.",
           "We offer a personalized color consultation on request, so the final result is the one you pictured."],
          ["Walls, ceilings and trim", "Residential and commercial", "Color consultation", "Surface prep and protection", "Clean-up after every job"],
          "Good prep and quality paint make a finish that stays fresh.",
          [("Do you help choose colors?", "Yes, a personalized color consultation is available on request."), ("Do you paint commercial spaces?", "Yes, residential and commercial interiors.")]),
        S("exterior-painting", "Exterior Painting", "Exterior Painting", P("house-porch"), "Blue house with a wraparound porch after repainting",
          "Exterior painting that protects siding and trim and lifts curb appeal.",
          "Exterior painting in Lynn, MA by Aroldo's Painting. Siding, trim and porches. Free quotes. Call (978) 386-8002.",
          "Exterior painting in Lynn, MA",
          ["Your home's exterior faces New England weather every season. Proper prep and quality paint protect it and refresh how it looks.",
           "We scrape, repair, prime and paint siding, trim, porches and railings with clean, even coverage."],
          ["Siding and trim", "Porches and railings", "Scraping and priming", "Minor wood repair", "Full house repaints"],
          "A well-prepped exterior paint job protects the house for years.",
          [("How long does exterior paint last?", "With proper prep and quality paint, many years."), ("Do you repair damaged trim first?", "Yes, minor wood repair is part of the prep.")]),
        S("drywall-plastering", "Drywall & Plastering", "Drywall Installation, Repair & Plastering", P("walls-closet"), "Smooth finished wall with two white closet doors",
          "Drywall installation, repair and level 5 finishing for flawless walls.",
          "Drywall installation, repair and plastering in Lynn, MA by Aroldo's Painting. Level 5 finish. Call (978) 386-8002.",
          "Drywall and plastering in Lynn, MA",
          ["We are a professional drywall finishing company that prides itself on quality work. We specialize in level 5 finishes for a smooth, luxurious look and feel.",
           "We install and repair drywall and plaster, so walls are flat and ready for paint."],
          ["Drywall installation", "Drywall repair", "Plastering", "Level 5 finishing", "Prime and paint"],
          "Smooth walls are what make a paint job look professional.",
          [("What is a level 5 finish?", "The smoothest drywall finish, with a skim coat over the whole surface."), ("Can you repair water or crack damage?", "Yes, we repair and refinish damaged drywall.")]),
        S("carpentry-decks", "Carpentry & Decks", "Carpentry & Deck Work", P("ai-deck"), "Wood deck stained a rich red-brown",
          "Carpentry, door repair, decks and railings that look and feel solid.",
          "Carpentry and deck work in Lynn, MA by Aroldo's Painting. Doors, trim and decks. Call (978) 386-8002.",
          "Carpentry and deck work in Lynn, MA",
          ["Many painting jobs start with carpentry. We repair trim, doors and porches and build or restore decks and railings.",
           "We also stain and seal wood so it stays protected."],
          ["Door repair", "Trim and porch repair", "Deck building and restoration", "Staining and sealing", "Railings"],
          "Solid carpentry gives paint and stain something good to protect.",
          [("Do you repair doors?", "Yes, door repair is part of our carpentry work."), ("Can you stain my deck?", "Yes, we clean, stain and seal decks.")]),
        S("power-washing", "Power Washing", "Power Washing", I("svc-power-washing-a"), "Power washing a house siding",
          "Power washing that clears dirt and mildew before painting or on its own.",
          "Power washing in Lynn, MA by Aroldo's Painting. Siding, decks and walkways. Call (978) 386-8002.",
          "Power washing in Lynn, MA",
          ["Power washing clears dirt, mildew and loose paint from siding, decks and walkways, and it is the right first step before painting.",
           "We use the right pressure for each surface so it comes clean without damage."],
          ["House siding", "Decks and porches", "Walkways and patios", "Prep before painting", "Mildew removal"],
          "A clean surface helps paint bond and look its best.",
          [("Do you power wash before painting?", "Yes, it is part of exterior prep."), ("Can you wash a deck?", "Yes, decks, porches and walkways.")]),
        S("gutters", "Gutters", "Gutter Cleaning & Service", I("svc-gutters-a"), "Clean gutters along a roofline",
          "Gutter cleaning and service that keeps water away from your home.",
          "Gutter cleaning and service in Lynn, MA by Aroldo's Painting. Call (978) 386-8002.",
          "Gutter cleaning and service in Lynn, MA",
          ["Clogged gutters send water where it should not go. We clean and service gutters so they carry water away from the house.",
           "We clear leaves and debris, flush the downspouts and check for problems that need repair."],
          ["Gutter cleaning", "Downspout flushing", "Debris removal", "Inspection for problems", "Seasonal service"],
          "Clean gutters protect siding, trim, paint and foundation.",
          [("How often should gutters be cleaned?", "At least twice a year, usually spring and fall."), ("Do you check for damage?", "Yes, we point out any repair needs.")]),
    ],
)

CO["lay"] = dict(svc="tiles", gal="masonry", proc="steps", stats="dark", about_rev=False, cta="bleed", cta_photo="img/svc-power-washing-b.webp", mob="pill", gal_home="strip",
                 cta_img="img/tex-blue.webp", footer_img="img/tex-siding.webp",
                 bg=dict(sv="", ab="alt", st="", pj="tint", pr="", ar="alt"))
CO["lay"].update(marq="pills", strip="cards")
CO["hero_slides"] = ['img/ai-interior.webp', 'img/interior-bedroom.webp', 'img/svc-power-washing-b.webp']

CO["lay"]["footer_bg"] = "#1D1F22"
