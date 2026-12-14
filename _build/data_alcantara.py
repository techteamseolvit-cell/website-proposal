from lote_common import img_if, make_S

KEY = "alcantara-hardwood-floors"
LOC = "Lowell, MA"
CALL = "Call 978-648-1179 or use the contact page and tell us about your floors."
S = make_S(CALL)
I = lambda n: img_if(KEY, n)
P = lambda n: f"img/{n}.webp"

projects = [
    dict(img=P("stairs-hall"), alt="Double staircase and dark hardwood floors in a grand entry hall", cap="Entry and stairs", cat="hardwood-floors"),
    dict(img=P("kitchen-oak"), alt="White kitchen with warm oak hardwood floors", cap="Kitchen floor", cat="hardwood-floors"),
    dict(img=P("living-stone"), alt="Living room with honey hardwood floors and a stone fireplace", cap="Living room", cat="sand-refinish"),
    dict(img=P("living-oak"), alt="Living room with refinished oak floors and a fireplace", cap="Refinished oak", cat="sand-refinish"),
    dict(img=P("dining-kitchen"), alt="Dining area and kitchen with natural wood floors", cap="Dining and kitchen", cat="hardwood-floors"),
    dict(img=P("open-plan-cherry"), alt="Open-plan room with glossy cherry-toned hardwood floors", cap="Open plan", cat="sand-refinish", soft=True),
    dict(img=P("floor-bedroom"), alt="Wide-plank wood flooring running through a bedroom", cap="Wide plank", cat="laminate-flooring"),
    dict(img=P("svc-flooring-b"), alt="Hardwood floor installation in a finished room", cap="Floor installation", cat="hardwood-floors"),
]
for nm, alt, cap, cat in [("svc-laminate-b", "Laminate flooring installed in a bright room", "Laminate", "laminate-flooring"),
                          ("svc-vinyl-plank-b", "Luxury vinyl plank flooring in a living area", "Vinyl plank", "vinyl-plank-flooring"),
                          ("svc-sand-refinish-b", "Freshly refinished hardwood floor with a satin finish", "Refinished floor", "sand-refinish")]:
    if I(nm):
        projects.append(dict(img=I(nm), alt=alt, cap=cap, cat=cat))

CO = dict(
    key=KEY, name="Alcantara Hardwood Floors, LLC", short="Alcantara",
    trade="Hardwood Flooring", city="Lowell", state="MA", loc=LOC, region="Lowell & the Merrimack Valley",
    areas=["Lowell", "Chelmsford", "Tewksbury", "Dracut", "Westford", "Andover", "Billerica"],
    phone="978-648-1179", tel="9786481179", email="alcantarahardwoodflooring@gmail.com",
    address=dict(street="", zip="01852"), hours=None, languages=None, social=[],
    old_url="https://www.alcantarahardwood.com/", schema_type="HomeAndConstructionBusiness",
    cta="Get Your Free Quote", cta_short="Free Quote", free=True,
    logo="img/logo.png",
    footer_blurb="Hardwood, laminate and vinyl plank flooring in Lowell, MA. Installation, sanding and refinishing, and repairs, with over ten years of experience.",
    theme=dict(
        fonts="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Lato:wght@400;700&display=swap",
        vars={"ink": "#231C17", "bg": "#F7F1E7", "soft": "#EBDFCB", "dark": "#231C17", "accent": "#8A4F25", "accent-hi": "#E0A458",
              "accent-ink": "#7A4520", "on-accent": "#ffffff", "mute": "#5A4B40", "r": "4px",
              "head": "'Playfair Display',Georgia,serif", "sans": "'Lato',system-ui,sans-serif"}),
    hero_variant="half", hero_alt="Living room with honey hardwood floors and a stone fireplace",
    hero_img=P("living-stone"), card_img=P("living-stone"), projects_hero="img/hero-projects.webp", contact_hero="img/hero-contact.webp",
    home=dict(
        meta="Alcantara Hardwood Floors in Lowell, MA: hardwood installation, sanding and refinishing, laminate and vinyl plank flooring. Over ten years of experience. Call 978-648-1179.",
        eyebrow="Hardwood · Laminate · Vinyl plank",
        h1="Hardwood Flooring in <em>Lowell, MA</em>",
        lead="Installation, sanding and refinishing, and repairs for hardwood, laminate and vinyl plank floors, with fast turnarounds and careful work.",
        strip=[("10+ years", "in the flooring trade"), ("4 services", "install to refinish"), ("Free quote", "fast turnaround"), ("One call", "978-648-1179")],
        services_h2="Flooring services in Lowell",
        services_p="Whether you are laying a new floor or bringing an old one back, we do it with precision and care.",
        about_h2="Precision to detail. Drive for perfection.",
        about_p="Alcantara Hardwood Floors provides repairs, refinishing and installation of hardwood, bamboo and laminate floors, built on more than ten years of experience.",
        why_h2="Why Lowell chooses Alcantara.",
        why=[]),
    stats=[(10, "+", "years of experience", False), (4, "", "flooring services", False), (100, "%", "satisfaction guaranteed", False), (1, "", "call to get started", False)],
    about=dict(
        meta="About Alcantara Hardwood Floors, LLC, a Lowell, MA flooring company with more than ten years of experience in hardwood installation, refinishing and repair.",
        hero="img/hero-about.webp", lead="A Lowell flooring company known for fast turnarounds, quick responses and hard work.",
        img=P("ai-living-floor"), alt="Bright living room with new hardwood-look floors", tag="10+ years of experience", mascot="img/mascot.webp",
        h2="Floors done with dedication and care.",
        paras=[
            "Alcantara Hardwood Floors, LLC provides repairs, refinishing and installation of all types of hardwood, bamboo and laminate floors throughout Massachusetts. Our craftsmanship and professionalism come from more than ten years in the industry.",
            "We give every job the utmost dedication and care, with fast turnarounds, quick responses and hard work. You can expect fast, reliable, efficient and quality work, delivered with friendly service.",
            "Precision to detail. Drive for perfection. Commitment to excellence. That is how we approach every floor.",
        ],
        checks=["Hardwood, bamboo, laminate and vinyl plank", "Installation, sanding, refinishing and repair", "Fast turnarounds and quick responses", "Fully insured, with a satisfaction guarantee"],
        values=[("Precision", "Tight seams, level boards and clean transitions."), ("Drive", "Fast turnarounds without cutting corners."), ("Commitment", "We stand behind every floor we finish.")]),
    process=[("Call us", "Tell us about your floors and the rooms involved."),
             ("Free quote", "We look at the space and give you a clear price."),
             ("Installation or refinish", "Careful, tidy work with minimal disruption."),
             ("Final walkthrough", "We check the finish with you before we leave.")],
    projects_intro="Hardwood installs, refinished floors and finished rooms from recent Alcantara work.",
    projects_meta="Photo gallery of hardwood flooring projects by Alcantara Hardwood Floors in Lowell, MA: installations, sanding and refinishing, laminate and vinyl plank.",
    projects=projects,
    services=[
        S("hardwood-floors", "Hardwood Floor Installation", "Hardwood Floor Installation", P("svc-flooring-a"), "Hardwood floor installation in a finished room",
          "New hardwood floors installed with tight seams and a flat, lasting finish.",
          "Hardwood floor installation in Lowell, MA by Alcantara Hardwood Floors. Solid and engineered wood, bamboo. Free quotes. Call 978-648-1179.",
          "Hardwood floor installation in Lowell, MA",
          ["Hardwood adds warmth and value to a home. We install solid and engineered hardwood, and bamboo, with the right underlayment and spacing so the floor stays flat through the seasons.",
           "Our crew works carefully around cabinets, stairs and thresholds, and leaves the room clean when the job is done."],
          ["Solid and engineered hardwood", "Bamboo flooring", "Stairs and transitions", "Subfloor preparation", "Clean-up and haul-away"],
          "A carefully installed hardwood floor lasts for decades and adds lasting value.",
          [("What types of wood do you install?", "Solid and engineered hardwood and bamboo."), ("Do you handle stairs?", "Yes, stairs and transitions are part of our installs.")]),
        S("sand-refinish", "Sand & Refinish", "Hardwood Sanding & Refinishing", I("svc-sand-refinish-a"), "Hardwood floor being sanded and refinished",
          "Sanding, staining and finishing that brings tired floors back to life.",
          "Hardwood sanding and refinishing in Lowell, MA by Alcantara Hardwood Floors. Free quotes. Call 978-648-1179.",
          "Hardwood sanding and refinishing in Lowell, MA",
          ["Scratched, dull or worn floors do not always need replacing. Sanding and refinishing removes the old finish and gives the wood a fresh, even look.",
           "We sand through the grits, repair damaged boards, and apply stain and finish for the look you want, from natural to deep and dark."],
          ["Full floor sanding", "Staining and color matching", "Protective finish coats", "Board repair and filling", "Stairs and landings"],
          "Refinishing costs far less than replacing and can make an old floor look new.",
          [("How do I know if my floor can be refinished?", "Most solid hardwood can. We check the thickness and condition first."), ("Can you change the color?", "Yes. We can stain to a new tone during the refinish.")]),
        S("laminate-flooring", "Laminate Flooring", "Laminate Flooring Installation", I("svc-laminate-a"), "Laminate flooring installed in a bright room",
          "Durable laminate floors that look like wood and stand up to daily life.",
          "Laminate flooring installation in Lowell, MA by Alcantara Hardwood Floors. Free quotes. Call 978-648-1179.",
          "Laminate flooring installation in Lowell, MA",
          ["Laminate gives you the look of wood at a friendlier price, with a surface that resists scratches and wear.",
           "We prepare the subfloor, lay the underlayment and install the planks with clean cuts and tight joints."],
          ["Subfloor preparation", "Underlayment installation", "Plank installation", "Trim and transitions", "Old floor removal"],
          "A good laminate floor looks great and takes the daily wear of a busy home.",
          [("Is laminate a good choice for busy homes?", "Yes. It resists scratches and wear well."), ("Do you remove the old floor?", "Yes, as part of the job.")]),
        S("vinyl-plank-flooring", "Vinyl Plank Flooring", "Vinyl Plank Flooring Installation", I("svc-vinyl-plank-a"), "Luxury vinyl plank flooring in a living area",
          "Water-resistant vinyl plank in wood-look finishes for kitchens, baths and basements.",
          "Vinyl plank flooring installation in Lowell, MA by Alcantara Hardwood Floors. Free quotes. Call 978-648-1179.",
          "Vinyl plank flooring installation in Lowell, MA",
          ["Vinyl plank is a smart pick for rooms that see moisture and traffic, like kitchens, baths and basements, with convincing wood looks.",
           "We install it on a clean, flat subfloor so seams stay tight and the floor feels solid underfoot."],
          ["Wood-look vinyl plank", "Water-resistant surfaces", "Subfloor leveling", "Trim and transitions", "Old floor removal"],
          "Vinyl plank pairs wood looks with water resistance for the hardest-working rooms.",
          [("Is vinyl plank waterproof?", "Most luxury vinyl plank resists water well, which suits kitchens and baths."), ("Can it go in a basement?", "Yes, on a clean and dry subfloor.")]),
    ],
)

CO["lay"] = dict(svc="cards", gal="feature", proc="steps", stats="light", about_rev=True, cta="bleed", cta_photo="img/svc-sand-refinish-a.webp", mob="pill", gal_home="strip",
                 cta_img="img/tex-walnut.webp", footer_img="img/tex-oak.webp",
                 bg=dict(sv="", ab="alt", st="", pj="tint", pr="", ar="alt"))
CO["lay"].update(marq="ticker", strip="dividers")
CO["hero_slides"] = ['img/svc-sand-refinish-a.webp', 'img/floor-bedroom.webp', 'img/svc-vinyl-plank-b.webp']

CO["lay"]["footer_bg"] = "#1D2024"
