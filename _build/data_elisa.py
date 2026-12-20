from lote3 import build
from data_lote3a import sv

PH = "(774) 606-4210"

elisa = build(dict(
    key="elisa-home-solution", name="Elisa Home Solution", short="Elisa Home Solution", trade="Roofing, Siding & Gutters", city="Brockton", loc="Brockton, MA",
    region="Massachusetts", areas=["Newton", "Weston", "Wellesley", "Lexington", "Brockton", "Boston", "Providence, RI", "New Hampshire"],
    phone=PH, email="elisassroofing@gmail.com", address=dict(street="528 N Warren Ave", zip="02301"),
    old_url="", schema="RoofingContractor", call=f"Call {PH} or use the contact page and describe your project.",
    cta_tail=f"Call {PH}.", logo="img/logo.png",
    blurb="Woman-led roofing, siding, PVC trim and gutter company based in Brockton, MA, with 10 years of experience.",
    pal=dict(ink="#1F0C0D", bg="#FBF8F5", soft="#F4EAE5", dark="#490104", accent="#FFD200", hi="#FFD200", aink="#7C1319", on="#490104", mute="#5B4B4C", line="#E7DAD4"),
    fonts="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600&display=swap",
    head="'Montserrat',system-ui,sans-serif", sans="'Inter',system-ui,sans-serif",
    bold=dict(c="#490104", em="#FFD200", tex="tex-asphalt"),
    hv="tri", hero="roof-brown", hero_alt="Yellow Cape Cod home with a new asphalt shingle roof",
    meta=f"Elisa Home Solution in Brockton, MA: roof installation, repair and replacement, siding, PVC trim and gutters. Woman-led, 10 years of experience. Call {PH}.",
    eyebrow="Roofing · Siding · Gutters", h1="Roofing and Siding Contractor in <em>Brockton, MA</em>",
    lead="Roof installation, repair and replacement, siding, PVC trim and gutters from a woman-led crew with 10 years of experience.",
    strip=[("10 years", "of experience"), ("6 services", "roof to gutters"), ("Woman-led", "Brockton, MA"), ("Call us", PH)],
    svc_h2="Roofing, siding and gutter services", svc_p="Everything your home's exterior needs, handled by one dependable crew.",
    about_h2="Protecting New England homes for 10 years.", about_p="Elisa Home Solution installs, repairs and replaces roofs, siding, PVC trim and gutters for homeowners in Massachusetts and nearby areas.",
    why_h2="Why homeowners choose Elisa Home Solution.",
    stats=[(10, "+", "years of experience", False), (6, "", "exterior services", False), (8, "", "areas served", False), (1, "", "woman-led team", False)],
    about_meta="About Elisa Home Solution, a woman-led roofing, siding and gutter company in Brockton, MA with 10 years of experience.",
    about_lead="A woman-led exterior company built on quality, trust and personal attention.", about_img="roof-brown",
    about_alt="Close-up of new asphalt shingles along a white gutter", tag="10 years", about_h2b="Quality, trust and personal attention on every project.",
    about_paras=["Elisa Home Solution is a woman-led roofing and exterior company based in Brockton, Massachusetts, with 10 years of experience installing and repairing roofs, siding, PVC trim and gutters.",
                 "We use high-quality materials, professional workmanship and competitive prices, and we stay committed to your satisfaction from the first visit to the final walkthrough.",
                 "Our workmanship is backed by a warranty, and materials carry the manufacturer's warranty. Call us to talk about your project."],
    checks=["Roof installation, repair and replacement", "Siding and PVC trim", "Gutters", "Workmanship warranty"],
    values=[("Quality", "High-quality materials and careful workmanship."), ("Trust", "Clear communication and honest recommendations."), ("Personal attention", "One team that treats your home like its own.")],
    process=[("Call us", "Tell us about your roof, siding or gutters."), ("Inspection", "We look for hidden damage and explain your options."),
             ("Clear price", "A quote that fits your budget before work starts."), ("Installation", "Careful work and a final walkthrough with you.")],
    pj_intro="A look at the roofing, siding and gutter work Elisa Home Solution does.", pj_meta="Project gallery for Elisa Home Solution, roofing, siding and gutters in Massachusetts.",
    projects=[("roof-installation", "New black asphalt shingles with flashing around a vent pipe", "Roof installation", "roof-installation"),
              ("roof-repair", "Roof repair with new shingles beside older shingles", "Roof repair", "roof-repair"),
              ("roof-brown", "New brown shingle roof along a white gutter", "Roof replacement", "roof-replacement"),
              ("siding-installation", "Gray home with new siding and trim", "Siding", "siding-installation"),
              ("pvc-trim", "White PVC trim around a window with gray siding", "PVC trim", "pvc-trim"),
              ("gutters", "White gutter and downspout on a gray home", "Gutters", "gutters")],
    svc="tiles", cta_photo="img/tex-concrete.webp", cta_img="img/tex-siding.webp", footer_img="img/tex-asphalt.webp", footer_bg="#2E0103", bold_c="#490104",
    marq="outline", strip_v="pillrow", slides=["roof-replacement", "roof-brown", "roof-installation", "roof-repair"],
    services=[
        sv("roof-installation", "Roof Installation", "Roof Installation", "New roof installation with quality materials and careful workmanship.", "Roof installation in Massachusetts",
           "A new roof is one of the most important investments in your home. We install asphalt shingle roofs with the right underlayment, flashing and ventilation so water stays out for years.",
           "We work with high-quality materials, explain every option and keep the job site clean.",
           ["Asphalt shingle installation", "Underlayment and flashing", "Vents and pipe boots", "Drip edge and ridge", "Clean-up and haul-away"],
           "A well-installed roof protects the whole house and the value of your home.",
           ("How long does a roof installation take?", "Most homes take a few days, depending on size, roof shape and weather."), ("What materials do you use?", "High-quality shingles and components, covered by the manufacturer's warranty."),
           img="img/roof-installation.webp"),
        sv("roof-repair", "Roof Repair", "Roof Repair", "Roof repair for leaks, damaged shingles and worn flashing.", "Roof repair in Massachusetts",
           "Water stains, missing shingles or a leak after a storm all call for a quick, careful repair. We find the source of the problem, including hidden damage, and fix it properly.",
           "Many repairs prevent a bigger problem later, and we tell you honestly when a repair is enough.",
           ["Leak repair", "Damaged or missing shingles", "Flashing and vent boots", "Storm damage", "Inspection and advice"],
           "A timely repair can protect your ceilings, insulation and walls from water damage.",
           ("Can you fix a leak without replacing the roof?", "Often yes. We inspect first and tell you if a repair is enough."), ("Do you find hidden damage?", "Yes, we check around flashing, vents and the roof deck."),
           img="img/roof-repair.webp"),
        sv("roof-replacement", "Roof Replacement", "Roof Replacement", "Full roof replacement when repairs are no longer enough.", "Roof replacement in Massachusetts",
           "When a roof is worn out, leaking in several places or near the end of its life, replacement is the smart choice. We remove the old roof, check the deck and install a new roof built to last.",
           "We tailor the project to your home and your budget, and we explain each step before we start.",
           ["Tear-off of the old roof", "Roof deck inspection", "New underlayment and shingles", "Flashing, vents and ridge", "Final walkthrough"],
           "A new roof brings back protection, curb appeal and peace of mind.",
           ("How do I know I need a replacement?", "Widespread wear, repeated leaks or sagging areas usually mean it is time."), ("Do you offer a warranty?", "Our workmanship is warranted, and materials follow the manufacturer's terms."),
           img="img/roof-replacement.webp"),
        sv("siding-installation", "Siding Installation", "Siding Installation", "Siding installation that protects your walls and refreshes your home.", "Siding installation in Massachusetts",
           "New siding protects your home from New England weather and changes how it looks from the street. We install it carefully, with clean corners, trim and finishing.",
           "Good installation keeps moisture out and keeps the siding looking good for years.",
           ["Vinyl and other siding options", "Corners, trim and finishing", "Damaged siding replacement", "Moisture protection", "Clean-up"],
           "Siding is your home's first defense against wind, rain and snow.",
           ("Can you replace only part of the siding?", "Yes, we can repair sections or replace whole walls."), ("Do you also install trim?", "Yes, siding and PVC trim often go together."),
           img="img/siding-installation.webp"),
        sv("pvc-trim", "PVC Trim", "PVC Trim", "PVC trim that resists rot, moisture and peeling paint.", "PVC trim installation in Massachusetts",
           "PVC trim around windows, doors, corners and fascia stays crisp for years because it does not rot or absorb water like wood.",
           "We cut and fit it cleanly so your exterior looks sharp and needs far less upkeep.",
           ["Window and door trim", "Corner boards", "Fascia and soffit trim", "Replacing rotted wood trim", "Clean, sealed finish"],
           "PVC trim means less repainting and fewer rot repairs over the years.",
           ("Why choose PVC over wood?", "It resists rot, moisture and insects and needs little maintenance."), ("Can PVC trim be painted?", "Yes, with the right paint."),
           img="img/pvc-trim.webp"),
        sv("gutters", "Gutters", "Gutters", "Gutter installation and replacement that guide water away from your home.", "Gutter installation in Massachusetts",
           "Gutters keep water away from your roof edge, siding and foundation. We install and replace them with proper pitch and secure downspouts.",
           "Well-placed downspouts protect your landscaping and your foundation.",
           ["Gutter installation", "Gutter replacement", "Downspouts and elbows", "Proper pitch and drainage", "Clean-up"],
           "Working gutters prevent water damage to fascia, siding and foundation.",
           ("Do you replace old gutters?", "Yes, we remove the old gutters and install new ones."), ("Can gutters be installed with a new roof?", "Yes, it is the ideal time to do both."),
           img="img/gutters.webp"),
    ]))

# real photos from the client (services without real photos keep the AI close-ups: roof repair, PVC trim, gutters)
def _svc(slug): return next(x for x in elisa["services"] if x["slug"] == slug)
_svc("roof-installation")["img"] = "img/real-install-pool.webp"
_svc("roof-replacement")["img"] = "img/real-roof-chimney.webp"
_svc("siding-installation")["img"] = "img/real-siding-front.webp"
_svc("roof-installation")["alt"] = "Roof installation with new shingles over underlayment"
_svc("roof-replacement")["alt"] = "New tan shingle roof with a brick chimney"
_svc("siding-installation")["alt"] = "Home with new dark blue vinyl siding and white trim"
elisa["hero_slides"] = ["img/real-house-colonial.webp", "img/real-roof-chimney.webp", "img/real-siding-2.webp", "img/real-install-drone.webp", "img/real-install-cape.webp", "img/real-roof-chimney2.webp"]
elisa["about"]["img"] = "img/real-truck.webp"
elisa["about"]["alt"] = "Elisa Home Solution work truck with the company logo and phone number"
elisa["hero_img"] = elisa["card_img"] = "img/real-roof-chimney.webp"
_G = [("real-roof-chimney", "roof-replacement", "Roof replacement", "New tan asphalt shingle roof around a brick chimney"),
      ("real-siding-front", "siding-installation", "Siding", "Home with new dark blue vinyl siding and white trim"),
      ("real-install-pool", "roof-installation", "Roof installation", "New shingles going over underlayment on a roof above a backyard pool"),
      ("real-roof-ridge", "roof-replacement", "Roof replacement", "New shingle roof with a ridge vent and metal roof vent"),
      ("real-house-colonial", "roof-replacement", "Roof replacement", "White colonial home with a new dark shingle roof"),
      ("real-siding-1", "siding-installation", "Siding", "New dark vinyl siding with white window trim under a clear sky"),
      ("real-install-roll", "roof-installation", "Roof installation", "Crew installing shingles over synthetic underlayment"),
      ("real-roof-grey", "roof-replacement", "Roof replacement", "Finished gray shingle roof with a clean ridge cap"),
      ("real-install-cape", "roof-installation", "Roof installation", "Cape style home during a roof installation"),
      ("real-siding-2", "siding-installation", "Siding", "Dark vinyl siding, new windows and white trim on a two-story addition"),
      ("real-roof-chimney2", "roof-replacement", "Roof replacement", "New shingles with flashing around a brick chimney"),
      ("real-install-drone", "roof-installation", "Roof installation", "Aerial view of a roof installation with the old roof protected by tarps"),
      ("real-roof-ridge2", "roof-replacement", "Roof replacement", "Tan architectural shingles with a ridge vent"),
      ("real-siding-3", "siding-installation", "Siding", "New siding and a white-trimmed window"),
      ("real-install-landmark", "roof-installation", "Roof installation", "Shingle bundles and underlayment during a roof installation"),
      ("real-house-cape", "roof-replacement", "Roof replacement", "Cape style home with a finished roof and white porch"),
      ("real-roof-grey-pool", "roof-replacement", "Roof replacement", "Gray shingle roof finished next to a backyard pool"),
      ("real-siding-4", "siding-installation", "Siding", "Side of a home with new dark siding and white corner trim"),
      ("real-house-grey", "roof-replacement", "Roof replacement", "Gray home with a freshly replaced dark shingle roof"),
      ("real-roof-ridge3", "roof-replacement", "Roof replacement", "Close view of new ridge cap shingles"),
      ("real-install-drone2", "roof-installation", "Roof installation", "Drone photo of a roof being replaced with the crew at work"),
      ("real-roof-grey2", "roof-replacement", "Roof replacement", "New gray shingles with a roof vent")]
_G += [
      ("elisa-foto-010", "roof-installation", "Roof installation", "Gray architectural shingles with a continuous ridge vent"),
      ("elisa-foto-013", "roof-installation", "Roof installation", "Close view of a finished ridge cap on a gray shingle roof"),
      ("elisa-foto-015", "roof-installation", "Roof installation", "Long gray shingle roof slope with a clean ridge line"),
      ("elisa-foto-019", "roof-installation", "Roof installation", "New gray shingles and ridge around a brick chimney"),
      ("elisa-foto-022", "roof-installation", "Roof installation", "New gray shingle roof with a clean valley"),
      ("elisa-foto-023", "roof-installation", "Roof installation", "Hip roof finished with new gray architectural shingles"),
      ("elisa-foto-058", "roof-installation", "Roof installation", "New dark gray shingles on a freshly roofed home"),
      ("elisa-foto-076", "roof-installation", "Roof installation", "Dark shingle roof installed above a backyard and driveway"),
      ("elisa-foto-090", "roof-installation", "Roof installation", "Gray shingles with a plumbing vent on a finished roof"),
      ("elisa-foto-099", "roof-installation", "Roof installation", "Long finished roof run with a neat ridge cap"),
      ("elisa-foto-125", "roof-installation", "Roof installation", "New tan shingles on a residential roof"),
      ("elisa-foto-126", "roof-installation", "Roof installation", "New tan shingles with a ridge vent and pipe flashing"),
      ("elisa-foto-127", "roof-installation", "Roof installation", "Wide gray roof with a smooth rounded ridge cap"),
      ("elisa-foto-129", "roof-installation", "Roof installation", "Tan architectural shingles running down a long roof plane"),
      ("elisa-foto-130", "roof-installation", "Roof installation", "New tan shingle roof with a brick chimney and clean flashing"),
      ("elisa-foto-133", "roof-installation", "Roof installation", "Tan shingle roof with a clean hip and eave edge"),
      ("elisa-foto-001", "roof-replacement", "Roof replacement", "Home with the old roof removed and new plywood decking"),
      ("elisa-foto-002", "roof-replacement", "Roof replacement", "Old roof boards exposed during a roof replacement"),
      ("elisa-foto-006", "roof-replacement", "Roof replacement", "Fresh plywood decking ready for underlayment"),
      ("elisa-foto-008", "roof-replacement", "Roof replacement", "New plywood decking next to a brick chimney"),
      ("elisa-foto-014", "roof-replacement", "Roof replacement", "Crew installing shingles on a gray roof from above"),
      ("elisa-foto-016", "roof-replacement", "Roof replacement", "Roofer working on a gray shingle roof of a home"),
      ("elisa-foto-033", "roof-replacement", "Roof replacement", "Crew tearing off an old roof on a sunny day"),
      ("elisa-foto-034", "roof-replacement", "Roof replacement", "New decking going down while the crew works on the roof"),
      ("elisa-foto-035", "roof-replacement", "Roof replacement", "Drone view of a roof replacement with the house protected by tarps"),
      ("elisa-foto-038", "roof-replacement", "Roof replacement", "Aerial view of a home with the old roof stripped and tarped"),
      ("elisa-foto-042", "roof-replacement", "Roof replacement", "Roof replacement in progress with the crew on the roof"),
      ("elisa-foto-043", "roof-replacement", "Roof replacement", "Large tarp covering a roof during replacement"),
      ("elisa-foto-049", "roof-replacement", "Roof replacement", "New decking and roof vent on a wooded lot"),
      ("elisa-foto-055", "roof-replacement", "Roof replacement", "Crew at work on a two-story home roof"),
      ("elisa-foto-061", "roof-replacement", "Roof replacement", "Roofers installing new decking on a home with dark shutters"),
      ("elisa-foto-066", "roof-replacement", "Roof replacement", "Underlayment installed across a flat section of roof"),
      ("elisa-foto-068", "roof-replacement", "Roof replacement", "Synthetic underlayment and cap nails on a new roof deck"),
      ("elisa-foto-070", "roof-replacement", "Roof replacement", "Crew laying new plywood roof decking"),
      ("elisa-foto-073", "roof-replacement", "Roof replacement", "Roofer fastening new plywood decking"),
      ("elisa-foto-074", "roof-replacement", "Roof replacement", "Large sheets of plywood decking on a roof"),
      ("elisa-foto-083", "roof-replacement", "Roof replacement", "New decking and materials staged on a roof"),
      ("elisa-foto-085", "roof-replacement", "Roof replacement", "Underlayment going down on a large roof deck"),
      ("elisa-foto-089", "roof-replacement", "Roof replacement", "Crew removing old shingles from a home with dormers"),
      ("elisa-foto-096", "roof-replacement", "Roof replacement", "New shingles starting next to a brick chimney"),
      ("elisa-foto-097", "roof-replacement", "Roof replacement", "Crew laying plywood on a new roof deck"),
      ("elisa-foto-104", "roof-replacement", "Roof replacement", "Old roof removed down to the deck on a home with a chimney"),
      ("elisa-foto-128", "roof-replacement", "Roof replacement", "New decking around a chimney and wall flashing"),
      ("elisa-foto-132", "roof-replacement", "Roof replacement", "Roof deck with metal flashing and safety rope"),
      ("elisa-foto-025", "roof-replacement", "Roof replacement", "Elisa Home Solution truck and crew at a roof replacement job"),
      ("elisa-foto-028", "roof-replacement", "Roof replacement", "Elisa Home Solution truck parked at a job site"),
      ("elisa-foto-046", "siding-installation", "Siding", "Gray home with new siding and a ladder at the front door"),
      ("elisa-foto-052", "siding-installation", "Siding", "Crew on ladders working on a blue home exterior"),
      ("elisa-foto-057", "siding-installation", "Siding", "Cedar shingle siding being replaced with a ladder at the wall"),
      ("elisa-foto-079", "siding-installation", "Siding", "Blue home with a ladder against the second floor"),
      ("elisa-foto-087", "siding-installation", "Siding", "Gray shingle style home with red shutters"),
      ("elisa-foto-088", "siding-installation", "Siding", "Home with white siding and dormers"),
      ("elisa-foto-092", "siding-installation", "Siding", "Large home with new teal siding and a front lawn"),
      ("elisa-foto-094", "siding-installation", "Siding", "Home exterior with fresh siding and landscaping"),
      ("elisa-foto-098", "siding-installation", "Siding", "Home exterior wrapped and prepped before new siding"),
      ("elisa-foto-107", "siding-installation", "Siding", "Large white colonial home with dark shutters"),
      ("elisa-foto-109", "siding-installation", "Siding", "Cape style home with dormers and a finished roof"),
      ("elisa-foto-110", "roof-replacement", "Roof replacement", "Gray shingle home with red trim"),
      ("elisa-foto-111", "roof-replacement", "Roof replacement", "Cape home with new dormers and a fresh roof"),
      ("elisa-foto-112", "siding-installation", "Siding", "Three-story home with decks and the Elisa truck out front"),
      ("elisa-foto-113", "siding-installation", "Siding", "Elisa truck at a multi-story home exterior project"),
      ("elisa-foto-114", "siding-installation", "Siding", "Rotted wall framing exposed around a window before new siding"),
      ("elisa-foto-120", "siding-installation", "Siding", "Porch framing and siding repair in progress"),
      ("elisa-foto-124", "siding-installation", "Siding", "Exterior wall and porch framing during siding work")]
_seen = set(); elisa["projects"] = []
for _n, _c, _cap, _alt in _G:
    if _n in _seen: continue
    _seen.add(_n); elisa["projects"].append(dict(img=f"img/{_n}.webp", alt=_alt, cap=_cap, cat=_c, soft=False))
elisa["projects_intro"] = "Real jobs by Elisa Home Solution: roof installations and replacements, and siding projects around Massachusetts."

# not yet confirmed with the client: do not promise "free" estimates
elisa["cta"] = "Get a Quote"
elisa["cta_short"] = "Get a Quote"
elisa["free"] = False

# modern home hero (collage on the right) + brand tweaks; css lives in ez.css
with open("theme_elisa-home-solution.css", "a", encoding="utf-8") as _f:
    _f.write("\n.v-elisa-home-solution .brand img{height:56px;width:auto;border-radius:8px}\n")
    _f.write("/* wine bold sections: accent is yellow, so on-accent text would be wine on wine. Force light text. */\n"
             ".v-elisa-home-solution section.bold .head h2,.v-elisa-home-solution section.bold .head p,.v-elisa-home-solution section.bold h2,.v-elisa-home-solution section.bold>.wrap>p,.v-elisa-home-solution section.bold .split p,.v-elisa-home-solution section.bold .split li,.v-elisa-home-solution section.bold .split h3,.v-elisa-home-solution section.bold a.more,.v-elisa-home-solution section.bold .more{color:#fff}\n"
             ".v-elisa-home-solution section.bold .eyebrow{color:#FFD200}\n"
             ".v-elisa-home-solution section.bold .btn{background:#FFD200;color:#490104}\n"
             ".v-elisa-home-solution section.bold .btn:hover{background:#fff;color:#490104}\n")
    _f.write(open(__file__.rsplit("/", 1)[0] + "/ez.css", encoding="utf-8").read() if "/" in __file__ else open("ez.css", encoding="utf-8").read())

elisa["favicon"]=True
