from lote_common import img_if, make_S

KEY = "solis-brothers-masonry"
LOC = "Saugus, MA"
CALL = "Call (857) 236-2113 or use the contact page and tell us about your property."
S = make_S(CALL)
I = lambda n: img_if(KEY, n)
P = lambda n: f"img/{n}.webp"


def gal(name, alt, cap, cat, svc_b=None):
    return dict(img=P(name), alt=alt, cap=cap, cat=cat)


projects = [
    dict(img=P("hardscaping"), alt="Stone hardscape wall and steps beside a house", cap="Hardscaping", cat="hardscaping"),
    dict(img=P("patio"), alt="Finished paver patio with a clean border", cap="Patio installation", cat="patio-installation"),
    dict(img=P("retaining-wall"), alt="Stone retaining wall holding a planted slope", cap="Retaining wall", cat="retaining-wall-repair"),
    dict(img=P("tree-service"), alt="Trimmed tree beside a landscaped garden", cap="Tree care", cat="tree-service"),
    dict(img=P("asphalt"), alt="Freshly paved asphalt driveway with sharp edges", cap="Asphalt driveway", cat="asphalt-services"),
    dict(img=P("crew-truck"), alt="Solis Brothers boom truck used to deliver stone and materials", cap="Material delivery", cat="hardscaping"),
]
for slug, nm, alt, cap in [
    ("excavation", "svc-excavation-b", "Excavator digging a foundation trench in a yard", "Excavation"),
    ("walkway-installation", "svc-walkway-b", "Paver walkway leading to a front door", "Walkway installation"),
]:
    if I(nm):
        projects.append(dict(img=I(nm), alt=alt, cap=cap, cat=slug))

CO = dict(
    key=KEY, name="Solis Brothers Masonry & Landscaping Inc", short="Solis Brothers",
    trade="Masonry & Landscaping", city="Saugus", state="MA", loc=LOC, region="Saugus & the North Shore of Boston",
    areas=["Saugus", "Melrose", "Wakefield", "Stoneham", "Danvers", "Stoughton", "Milton"],
    phone="(857) 236-2113", tel="8572362113", email="admin@solisbrothersmasonrylandscapinginc.com",
    address=dict(street="", zip="01906"), hours=None, languages=None, social=[],
    old_url="https://solisbrothersmasonrylandscapinginc.com/", schema_type="GeneralContractor",
    cta="Get Your Free Estimate", cta_short="Free Estimate", free=True,
    logo="img/logo.png",
    footer_blurb="Masonry, hardscaping, tree service, asphalt and excavation in Saugus, MA. Licensed and insured, with free estimates and a 10% discount for seniors and new customers.",
    theme=dict(
        fonts="https://fonts.googleapis.com/css2?family=Archivo:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap",
        vars={"ink": "#1C1F1D", "bg": "#F6F4EE", "soft": "#E9E6DF", "dark": "#16214F", "accent": "#2F7D3A", "accent-hi": "#C9A36B",
              "accent-ink": "#256330", "on-accent": "#ffffff", "mute": "#4A5048", "r": "6px",
              "head": "'Archivo',system-ui,sans-serif", "sans": "'Source Sans 3',system-ui,sans-serif"}),
    hero_variant="split", hero_alt="Stone hardscape wall and steps built by Solis Brothers",
    hero_img=P("hardscaping"), card_img=P("hardscaping"), projects_hero="img/hero-projects.webp", contact_hero="img/hero-contact.webp",
    home=dict(
        meta="Solis Brothers Masonry & Landscaping Inc in Saugus, MA: hardscaping, patios, retaining walls, walkways, tree service, asphalt and excavation. Licensed and insured. Free estimates. Call (857) 236-2113.",
        eyebrow="Masonry · Landscaping · Asphalt",
        h1="Masonry &amp; Landscaping in <em>Saugus, MA</em>",
        lead="Stone patios, retaining walls, walkways, tree care, asphalt and excavation for North Shore homes and businesses, from a licensed and insured crew.",
        strip=[("Licensed & insured", "bonded and certified"), ("7 services", "stone to asphalt"), ("Free estimate", "10% off for seniors"), ("One call", "(857) 236-2113")],
        services_h2="Masonry and landscaping services in Saugus",
        services_p="From the first excavation to the last paver, one crew builds and cares for your outdoor space.",
        about_h2="A licensed general contractor for outdoor work.",
        about_p="Solis Brothers Masonry & Landscaping Inc combines precise workmanship with attentive customer care for homeowners and businesses across the North Shore.",
        why_h2="Why Saugus chooses Solis Brothers.",
        why=[]),
    stats=[(7, "", "services, one crew", False), (10, "%", "off for seniors and new customers", False), (100, "%", "licensed and insured", False), (1, "", "call to get started", False)],
    about=dict(
        meta="About Solis Brothers Masonry & Landscaping Inc, a licensed and insured masonry, landscaping and asphalt contractor in Saugus, MA serving residential and commercial properties.",
        hero="img/hero-about.webp", lead="A Saugus contractor that builds stonework, landscapes and driveways for homes and businesses.",
        img=P("crew-truck"), alt="Solis Brothers work truck parked at a job site", tag="Licensed & insured",
        h2="Outdoor work built to last.",
        paras=[
            "Solis Brothers Masonry & Landscaping Inc is a licensed general contractor based in Saugus, Massachusetts. We handle residential and commercial outdoor projects, repairs and renovations.",
            "Our team combines precise workmanship with tailored customer care. We know the specific needs of North Shore homeowners and businesses, and we keep delays, uneven work and poor communication out of your project.",
            "We are fully licensed, bonded and insured. Seniors and new customers get 10% off, and every estimate is free.",
        ],
        checks=["Licensed, bonded and insured", "Residential and commercial work", "Masonry, landscaping, asphalt and excavation", "Free estimates, 10% off for seniors and new customers"],
        values=[("Precision", "Careful measuring and clean finishes on every wall and walkway."), ("Communication", "Clear schedules and straight answers from first call to final walkthrough."), ("Reliability", "We show up when we say and finish what we start.")]),
    process=[("Call us", "Tell us about your property and what you want built or fixed."),
             ("Free estimate", "We visit, measure and give you a clear price."),
             ("We get to work", "A licensed crew that works neatly and on schedule."),
             ("Final walkthrough", "We check every detail with you before we leave.")],
    projects_intro="Stonework, patios, retaining walls, tree care and asphalt from recent Solis Brothers jobs.",
    projects_meta="Photo gallery of masonry, landscaping and asphalt projects by Solis Brothers in Saugus, MA: hardscaping, patios, retaining walls, tree service and driveways.",
    projects=projects,
    services=[
        S("hardscaping", "Hardscaping", "Hardscaping", P("hardscaping"), "Stone hardscape wall and steps beside a house",
          "Stone paths, seating walls and steps that turn problem yards into usable space.",
          "Hardscaping in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Stone paths, walls and steps. Free estimates. Call (857) 236-2113.",
          "Hardscaping in Saugus, MA",
          ["Poor drainage, uneven ground or an unused corner of the yard can limit how you enjoy your property. Hardscaping turns those problems into a plan.",
           "We build stone paths, retaining elements and built-in seating with a prepared base, so the work stays level and solid through New England winters."],
          ["Stone paths and steps", "Seating walls and borders", "Drainage-minded grading", "Compacted base preparation", "Clean finishing and cleanup"],
          "Good hardscape solves drainage and access problems while adding value to the home.",
          [("What does hardscaping include?", "Stone paths, steps, seating walls, borders and other built features."), ("Can hardscaping help with drainage?", "Yes. We plan grading and base so water moves away from the house.")]),
        S("patio-installation", "Patio Installation", "Patio Installation", P("patio"), "Finished paver patio with a clean border",
          "Paver and stone patios built on a proper base for lasting, level surfaces.",
          "Patio installation in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Paver and stone patios. Free estimates. Call (857) 236-2113.",
          "Patio installation in Saugus, MA",
          ["A patio extends your living space outdoors. We design and install patios in pavers and natural stone, sized for the way your family uses the yard.",
           "The base is what keeps a patio flat for years, so we excavate, compact and edge every job carefully before a single paver goes down."],
          ["Paver and natural stone patios", "Excavation and compacted base", "Clean cuts and borders", "Sand sweep and sealing options", "Removal of old surfaces"],
          "A patio built on a proper base stays level, drains well and looks sharp for years.",
          [("What patio materials do you install?", "Pavers and natural stone, chosen to match your home."), ("Do you remove the old patio?", "Yes. We can remove and haul away the old surface first.")]),
        S("retaining-wall-repair", "Retaining Wall Repair", "Retaining Wall Repair", P("retaining-wall"), "Stone retaining wall holding a planted slope",
          "Repair and rebuild leaning, cracked or failing retaining walls.",
          "Retaining wall repair in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Rebuilds, repairs and new walls. Call (857) 236-2113.",
          "Retaining wall repair in Saugus, MA",
          ["Walls that lean, bulge or crack are telling you that water or soil pressure is winning. Catching it early is far cheaper than a full collapse.",
           "We repair failing sections, rebuild walls that cannot be saved, and build new ones with drainage behind them so they hold."],
          ["Leaning and bulging wall repair", "Full wall rebuilds", "New retaining walls", "Drainage behind the wall", "Stone and block options"],
          "A repaired or rebuilt wall protects your slope, your yard and your foundation.",
          [("How do I know my wall needs repair?", "Leaning, bulging, cracks or soil washing out are the usual signs."), ("Can you build a new wall too?", "Yes, in stone or block, with drainage built in.")]),
        S("tree-service", "Tree Service", "Tree Service", P("tree-service"), "Trimmed tree beside a landscaped garden",
          "Trimming, pruning, removals, stump grinding and storm response.",
          "Tree service in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Tree removal, trimming, pruning and stump removal. Call (857) 236-2113.",
          "Tree service in Saugus, MA",
          ["Healthy trees need the right care at the right time. Our tree service covers routine trimming and shaping, full removals, stump grinding and emergency storm response.",
           "We look at every tree for risk points and growth problems before they become costly, whether it is one overgrown branch or a whole lot."],
          ["Tree removal", "Trimming and pruning", "Stump removal", "Storm damage cleanup", "Emergency service"],
          "Timely tree care keeps your home, lines and landscape safe and healthy.",
          [("Do you handle emergency tree work?", "Yes, including storm damage."), ("Do you remove stumps?", "Yes. Stump removal is part of the service.")]),
        S("asphalt-services", "Asphalt Services", "Asphalt Services", P("asphalt"), "Freshly paved asphalt driveway with sharp edges",
          "Asphalt driveways, sidewalks, lot repair and basketball courts.",
          "Asphalt services in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Driveways, sidewalks and lot repair. Call (857) 236-2113.",
          "Asphalt services in Saugus, MA",
          ["From a new driveway to a patched parking lot, we install and repair asphalt for homes and businesses.",
           "We prepare the base, set the grade so water runs off, and finish with clean edges. We also build asphalt basketball courts and repair park and lot surfaces."],
          ["Asphalt driveways", "Sidewalks", "Park and lot repair", "Basketball courts", "Base preparation and grading"],
          "A well-graded asphalt surface lasts longer and sheds water instead of cracking.",
          [("Do you install new driveways?", "Yes, new installs and replacements."), ("Do you repair commercial lots?", "Yes, park and lot repair is part of the service.")]),
        S("excavation", "Excavation", "Excavation", I("svc-excavation-a"), "Excavator digging a foundation trench in a yard",
          "Digging, grading and site preparation for patios, walls and driveways.",
          "Excavation in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Site prep, digging and grading. Call (857) 236-2113.",
          "Excavation in Saugus, MA",
          ["Every solid project starts with the ground. We excavate and grade the site so patios, walls, driveways and walkways are built on a stable base.",
           "Our crew removes soil and old surfaces, sets the grade for drainage, and leaves the area ready for the next step."],
          ["Site digging and grading", "Base preparation", "Removal of old surfaces", "Drainage trenching", "Haul-away of soil"],
          "Proper excavation is what keeps finished work level and dry.",
          [("What do you excavate for?", "Patios, walls, driveways, walkways and drainage."), ("Do you haul the soil away?", "Yes, we can haul it away.")]),
        S("walkway-installation", "Walkway Installation", "Walkway Installation", I("svc-walkway-a"), "Paver walkway leading to a front door",
          "Paver and stone walkways with clean lines and a solid base.",
          "Walkway installation in Saugus, MA by Solis Brothers Masonry & Landscaping Inc. Paver and stone walkways. Call (857) 236-2113.",
          "Walkway installation in Saugus, MA",
          ["A walkway is the first thing guests see and the path you use every day. We build them with a compacted base and tight, even joints.",
           "We install paver and stone walkways, entries and garden paths that stay safe and flat through freeze and thaw."],
          ["Paver walkways", "Stone entries and paths", "Borders and edging", "Compacted base", "Old walkway removal"],
          "A well-built walkway improves curb appeal and keeps footing safe.",
          [("Can you replace my old walkway?", "Yes. We remove the old one and rebuild it."), ("Do you build garden paths?", "Yes, in pavers or natural stone.")]),
    ],
)

CO["lay"] = dict(svc="zigzag", gal="grid", proc="steps", stats="dark", about_rev=False, cta="bleed", cta_photo="img/svc-walkway-b.webp", mob="bar", gal_home="strip",
                 cta_img="img/tex-stone.webp", footer_img="img/tex-asphalt.webp",
                 bg=dict(sv="", ab="alt", st="", pj="alt", pr="", ar="alt"))
CO["lay"].update(marq="split", strip="cards")
CO["hero_slides"] = ['img/svc-walkway-b.webp', 'img/svc-excavation-a.webp', 'img/svc-walkway-a.webp']
