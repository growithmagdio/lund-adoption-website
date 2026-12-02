"""Content for every inner page. All facts come from lundvt.org (scraped Dec 2026)."""
from kit import *
from media import LEADERS, BOARD, team_file

P = {}  # slug -> (title, description, body, og image)


def add(slug, title, desc, body, og="hero-lake.png"):
    P[slug] = (title, desc, body, og)


ADOPTION_REL = [("Adoption overview", "adoption.html"), ("Private Adoption", "private-adoption.html"),
                ("Older Child Adoption", "older-child-adoption.html"), ("Options Counseling", "options-counseling.html"),
                ("Ongoing Support", "ongoing-support.html"), ("Discovering Your Roots", "discovering-your-roots.html")]
FAMILY_REL = [("Child &amp; Family Services", "family-services.html"), ("Early Childhood Education", "early-education.html"),
              ("Home Visits", "home-visits.html"), ("Kids-A-Part", "kids-a-part.html"),
              ("Supervised Visitation", "supervised-visitation.html"), ("Family Resources", "family-resources.html"),
              ("First Steps", "first-steps.html")]
TREAT_REL = [("Treatment overview", "treatment.html"), ("Residential Program", "residential.html"),
             ("Outpatient Treatment", "outpatient.html"), ("Regional Partnership Program", "regional-partnership.html")]

# ======================= ABOUT =======================
timeline = [
    ("1890", "The Home for Friendless Women", "Ten members of the Women's Christian Temperance Union found a refuge and maternity home for women at the margins of society, spending the first year raising money for a building."),
    ("1893", "Doors open", "The building opens in May. On September 12, the first baby is born there."),
    ("1927", "The Elizabeth Lund Home", "The organization is renamed to honor one of its founders."),
    ("1970s", "A family resource center", "As more women choose to parent, the focus shifts from adoption services to adult education, parenting support and therapeutic childcare."),
    ("1988", "Parent Child Center", "The state designates Lund a Parent Child Center, and it becomes Lund Family Center to reflect its wider services."),
    ("2000", "New ways to help", "Independence Place opens as transitional housing for young families. Project Family begins finding homes for older children in foster care, and residential treatment is funded."),
    ("2004", "Community treatment", "Lund adds community-based substance use treatment."),
    ("2012", "Simply, Lund", "Lund buys the Hoehl Family Building and shortens its name to Lund."),
    ("2025", "135 years", "Lund marks 135 years of strengthening Vermont families."),
]
tl = "".join(f'<div class="tl-item"><div class="y{" it" if i % 2 else ""}">{y}</div><h5>{h}</h5><p>{p}</p></div>'
             for i, (y, h, p) in enumerate(timeline))
add("about", "Mission &amp; History", "Since 1890, Lund has strengthened Vermont families so children can thrive.",
    phero("About Lund", 'Strengthening families <span class="serif it">since 1890.</span>',
          "Lund strengthens families so children can thrive. We work to break cycles of poverty, addiction and abuse so that every child grows up in a safe, secure and loving family.",
          "farmhouse.png", [("Mission &amp; history", None)],
          btn("Meet our leadership", "leadership.html", "ghost"))
    + sec(split("adoption-hands.png",
                '<span class="eyebrow">Our mission</span><h2 class="sec">Lund strengthens families so <span class="serif it">children can thrive.</span></h2>'
                '<p class="lede">We support pregnant and parenting teens, young adults, and adoptive families through education, treatment, family support and adoption. Our programs reach about 5,400 people across Vermont every year.</p>'
                + facts([("1890", "Founded in Burlington"), ("135", "Years of service"), ("5,400", "People served each year"), ("12,000+", "Adoptions facilitated")]),
                "An adult holding a child's hand"))
    + f'''<section class="timeline" id="history"><div class="tl-stage">
  <div class="wrap tl-head"><span class="eyebrow">Our history</span><h2 class="sec" style="margin-bottom:0">135 years of <span class="serif it">opening doors.</span></h2></div>
  <div class="tl-track" id="tlTrack">{tl}</div><div class="tl-bar"><b id="tlBar"></b></div></div></section>'''
    + sec(cards([
        {"t": "Leadership &amp; board", "p": "Meet the staff leaders and trustees who guide Lund.", "href": "leadership.html", "go": "Meet the team"},
        {"t": "Publications &amp; financials", "p": "Annual reports, audits and financial documents.", "href": "https://lundvt.org/about-lund/publications-and-financial-documents/", "go": "View documents"},
        {"t": "Press", "p": "Media coverage and resources for journalists.", "href": "https://lundvt.org/about-lund/press/", "go": "Press room"},
    ]), "Learn more", 'More about <span class="serif it">Lund.</span>')
    + GIVE_BAND, "farmhouse.png")

# ======================= LEADERSHIP =======================
def person(n, r, p):
    return f'<div class="leader rv"><div class="ph">{img(team_file(n, p), n)}</div><div class="t"><b>{n}</b><span>{r}</span></div></div>'


add("leadership", "Leadership", "Meet Lund's leadership team and Board of Trustees.",
    phero("Leadership", 'The people <span class="serif it">behind Lund.</span>',
          "A leadership team and volunteer board committed to Vermont children and families.",
          "office.png", [("About", "about.html"), ("Leadership", None)])
    + sec('<div class="leaders">' + "".join(person(*x) for x in LEADERS) + "</div>", "Leadership team", 'Our <span class="serif it">leadership team.</span>')
    + sec('<div class="leaders board-grid">' + "".join(person(*x) for x in BOARD) + "</div>", "Governance", 'Board of <span class="serif it">Trustees.</span>', cls="tight")
    + cta_band('Join the <span class="serif it">Lund team.</span>', "Do work that matters for Vermont families, alongside an award-winning team.",
               btn("See careers", "careers.html") + btn("Contact us", "contact.html", "ghost"), "office.png"))

# ======================= ADOPTION =======================
add("adoption", "Adoption", "Vermont's oldest and largest nonprofit adoption agency, with lifelong support for every member of the adoption circle.",
    phero("Adoption", 'Open your heart <span class="serif it">and your home.</span>',
          "Lund is Vermont's oldest and largest nonprofit adoption agency. Nationally recognized and award-winning, we have facilitated more than 12,000 adoptions since 1890.",
          "adoption-hands.png", [("Adoption", None)],
          btn("Begin with private adoption", "private-adoption.html") + btn("View waiting children", "https://dcf.vermont.gov/fsd/adopt", "ghost", True))
    + sec(facts([("12,000+", "Adoptions since 1890"), ("Every child", "Is adoptable"), ("Lifelong", "Support after finalization"), ("Sliding scale", "Fees based on income")]),
          "Why Lund", 'Every child is adoptable. We find <span class="serif it">the right family.</span>',
          "Timelines vary for every family. What does not vary is our commitment to match each child with the right family and to stay with that family for life.")
    + sec(cards([
        {"t": "Private Adoption", "p": "Our infant adoption program, from the first informational meeting through finalization and beyond.", "href": "private-adoption.html", "img": "nursery.png", "tag": "Infant"},
        {"t": "Older Child Adoption", "p": "Through Project Family, our partnership with Vermont DCF, we find families for children in foster care.", "href": "older-child-adoption.html", "img": "bicycle.png", "tag": "Project Family"},
        {"t": "Options Counseling", "p": "Confidential, nonjudgmental guidance for pregnant people and the people who support them.", "href": "options-counseling.html", "img": "counseling-room.png", "tag": "Confidential"},
        {"t": "Ongoing Support", "p": "Help for adoptive and guardianship families for as long as you need it.", "href": "ongoing-support.html", "img": "home-visit.png", "tag": "For life"},
        {"t": "Discovering Your Roots", "p": "Search and reunion support for adoptees, birth parents and adoptive parents.", "href": "discovering-your-roots.html", "img": "memory-box.png", "tag": "Search"},
        {"t": "Waiting children", "p": "Meet Vermont children waiting for families on the DCF site.", "href": "https://dcf.vermont.gov/fsd/adopt", "img": "adoption-hands.png", "tag": "Vermont DCF", "go": "View children"},
    ]), "Our adoption services", 'A full-service <span class="serif it">adoption agency.</span>')
    + sec('<p class="lede">Lund\'s adoption program is funded in part by the United Way of Northwest Vermont.</p>', cls="tight")
    + HELP_BAND, "adoption-hands.png")

add("private-adoption", "Private Adoption", "Lund's infant adoption program supports families from the first meeting through finalization and beyond.",
    phero("Private adoption", 'Growing families <span class="serif it">through adoption.</span>',
          "Lund helps families grow through infant adoption, supporting prospective adoptive parents from the first step through legal finalization and beyond, and giving birth families the same level of care.",
          "nursery.png", [("Adoption", "adoption.html"), ("Private adoption", None)],
          btn("Call to request a meeting", "tel:+18028647467") + btn("Options counseling", "options-counseling.html", "ghost"))
    + sec(steps([
        ("Informational meeting", "Read the Informational Packet, then request the required meeting to ask questions and share your adoption goals."),
        ("Application &amp; homestudy", "An application, interviews and a home inspection review your background, relationships, lifestyle, parenting philosophy and home."),
        ("Family Book", "You create a book that is shared with people considering adoption for their child."),
        ("Waiting period", "Once approved, you join our group of waiting families, supported by an adoption social worker."),
        ("Placement", "Lund facilitates placements in Vermont and supports homestudied families working with agencies outside Vermont."),
        ("Post-placement &amp; finalization", "After relinquishment or termination of rights is certified and the child has lived with you for at least 6 months, the adoption can be finalized. Social workers make post-placement visits."),
    ]).replace('class="steps"', 'class="steps six"'), "The process", 'Six steps <span class="serif it">to family.</span>', "Every family's timeline is different. Your social worker walks beside you the whole way.")
    + sec(split("adoption-hands.png",
                '<span class="eyebrow">What adoptive families receive</span><h3 class="h3">Support at every stage</h3>'
                + checks(["Homestudy evaluation", "Family Book preparation", "Social worker support while you wait", "Placement support", "Post-placement visits", "A finalization celebration", "Lifelong post-permanence support"])
                + '<p class="note">Placement fees follow a sliding scale based on income. Details are in the Informational Packet.</p>'
                + f'<div class="ctas">{btn("Request the packet", "tel:+18028647467")}</div>'), cls="tight")
    + related(ADOPTION_REL) + HELP_BAND, "nursery.png")

add("older-child-adoption", "Older Child Adoption", "Through Project Family, Lund and Vermont DCF find permanent families for older children in foster care.",
    phero("Older child adoption", 'Every child deserves a family, <span class="serif it">no matter their age.</span>',
          "On an average day, about 100 older children in Vermont live in foster care while they wait for permanent families. Through Project Family, Lund partners with Vermont's Department for Children and Families to find them homes.",
          "bicycle.png", [("Adoption", "adoption.html"), ("Older child adoption", None)],
          btn("View waiting children", "https://dcf.vermont.gov/fsd/adopt", ext=True) + btn("Support the program", DONATE, "ghost"))
    + sec(split("bicycle.png",
                '<span class="eyebrow">Project Family</span><h2 class="sec">A society where every child feels <span class="serif it">safe and loved.</span></h2>'
                '<p class="lede">Some children are neglected, abused or living in unsafe homes. When that happens, custody transfers to DCF and the State arranges safe foster care. When a child cannot return to their parents and is legally freed for adoption, Project Family is responsible for finding them an adoptive home.</p>'
                '<p class="lede">Adopting an older child is rewarding and it can be challenging. Families receive preparation, counseling and support from Project Family.</p>'
                + f'<div class="ctas">{btn("Children waiting for families", "https://dcf.vermont.gov/fsd/foster", "ghost", True)}</div>'))
    + sec(facts([("~100", "Older children waiting on an average day"), ("DCF", "Our partner in Project Family"), ("Preparation", "Counseling and support for families"), ("For life", "Ongoing support after adoption")]), cls="tight")
    + related(ADOPTION_REL) + HELP_BAND, "bicycle.png")

add("options-counseling", "Options Counseling", "Confidential, unbiased options counseling for anyone who has just learned they are pregnant.",
    phero("Options counseling", 'We are not here to <span class="serif it">judge or pressure you.</span>',
          "If you have just learned you are pregnant and are not sure what to do, you do not have to face it alone. Lund offers confidential, unbiased, non-directive counseling about all of your options.",
          "counseling-room.png", [("Adoption", "adoption.html"), ("Options counseling", None)],
          btn("Call (802) 864-7467", "tel:+18028647467") + btn("Email Karisa", "mailto:karisat@lundvt.org", "ghost"))
    + sec(cards([
        {"t": "Parenting", "p": "If you decide to parent, we connect you with Lund's family support and treatment services or community organizations.", "href": "parents.html", "tag": "Path one", "go": "Parent support"},
        {"t": "Adoption plan", "p": "If you choose adoption, we help you build a plan around your hopes and wishes, and support you through the process.", "href": "private-adoption.html", "tag": "Path two", "go": "About adoption"},
        {"t": "Abortion", "p": "If you choose abortion, we provide referrals to medical services and support services.", "href": "contact.html", "tag": "Path three", "go": "Talk with us"},
    ]), "Every path, supported", 'Your choice, <span class="serif it">your timeline.</span>',
        "Partners, friends or family members are welcome to take part. Counseling can be one phone call or many meetings, at our office, at home or in the community, for as long as you need.")
    + sec('<div class="duo">' + contact("Karisa T.", "Options Counselor", "(802) 864-7467", "karisat@lundvt.org", "Counseling is available for as long as you need it, whatever you decide.")
          + quote("Making a decision about your pregnancy doesn't have to be scary.", "Lund Options Counseling") + "</div>", cls="tight")
    + related(ADOPTION_REL), "counseling-room.png")

add("ongoing-support", "Ongoing Support", "Post-adoption and guardianship support from Lund, for life.",
    phero("Ongoing support", 'We help create the family. <span class="serif it">Then we stay.</span>',
          "Lund's adoption support does not end when the court finalizes an adoption. We offer help for as long as your family needs it.",
          "home-visit.png", [("Adoption", "adoption.html"), ("Ongoing support", None)],
          btn("Contact Melissa", "mailto:melissaa@lundvt.org"))
    + sec(split("home-visit.png",
                '<span class="eyebrow">Post permanence support</span><h2 class="sec">Challenges continue after <span class="serif it">finalization.</span></h2>'
                '<p class="lede">Our experience with thousands of adoptive families shows that challenges can continue after legal finalization, especially for children with physical, emotional or developmental needs, and for children who spent many years in foster care.</p>'
                + checks(["Parenting skills development", "Counseling referrals", "Trauma-informed support", "Advocacy with teachers and school administrators", "Help accessing financial resources for adoptive families", "Behavioral consultation"], 2)))
    + sec(contact("Melissa Appleton", "Ongoing Support", "(802) 864-7467 ext. 2019", "melissaa@lundvt.org", "For adoptive and guardianship families, also called Post Permanence or Post Adoption Support."), cls="tight")
    + related(ADOPTION_REL) + HELP_BAND, "home-visit.png")

add("discovering-your-roots", "Discovering Your Roots", "Search and reunion support for adult adoptees, birth parents and adoptive families.",
    phero("Discovering your roots", 'Your story <span class="serif it">belongs to you.</span>',
          "Lund helps adult adoptees, birth parents and adoptive parents learn about their family histories, whether for medical reasons, curiosity about an adoption story, or to understand their background.",
          "memory-box.png", [("Adoption", "adoption.html"), ("Discovering your roots", None)],
          btn("Request form (PDF)", "https://lundvt.org/wordpress/wp-content/uploads/2015/12/Request-for-Non-Identifying-Information.pdf", ext=True))
    + sec('<div class="tri">'
          '<div class="panel rv"><h4>For adult adoptees</h4><p>Access non-identifying information in your adoption file, such as:</p>'
          + checks(["Birth family members' ages at the time of birth", "Heritage, including nationality, ethnic background and race", "Education levels and occupations", "General appearance", "Religion", "Talents, hobbies and special interests", "Health history at the time of birth", "Facts and circumstances of the adoption"]) + "</div>"
          '<div class="panel rv"><h4>For birth parents</h4><p>Lund birth parents can receive non-identifying information about their child\'s adoptive family, as the agency knew it at the time of adoption.</p></div>'
          '<div class="panel rv"><h4>For adoptive families &amp; relatives</h4><p>These people may request non-identifying information:</p>'
          + checks(["Adoptive parents", "Biological siblings", "Biological grandparents", "Direct descendants of a deceased adoptee who was at least 18"]) + "</div></div>",
          "Who can request", 'Information, shared <span class="serif it">with care.</span>',
          "Lund may facilitate the exchange of social, medical or genetic information, and supports everyone involved in line with Vermont adoption law. All released information is non-identifying.")
    + sec(steps([
        ("Complete the form", 'Fill in the <a href="https://lundvt.org/wordpress/wp-content/uploads/2015/12/Request-for-Non-Identifying-Information.pdf" target="_blank" rel="noopener">Request for Non-Identifying Information</a> form.'),
        ("Add your ID", "Include a legible photocopy of a government-issued photo ID, such as a driver's license or passport."),
        ("Mail it to us", "Lund Search Services, PO Box 4009, Burlington, VT 05406-4009."),
    ]), "How to request", 'Three simple <span class="serif it">steps.</span>', cls="tight")
    + sec('<div class="duo">' + contact("Christina Shuma", "Adoption search help", email="christina.Shuma@partner.vermont.gov")
          + '<div class="panel rv"><h4>Vermont Adoption Registry</h4><p>Lund can help you register with the Vermont Adoption Registry, which helps members of the adoption community access information about Vermont adoptions.</p>'
          + f'<div class="ctas">{btn("About the registry", "https://dcf.vermont.gov/registry/adoption", "ghost", True)}</div></div></div>', cls="tight")
    + related(ADOPTION_REL), "memory-box.png")

# ======================= FAMILY SERVICES =======================
add("family-services", "Child &amp; Family Services", "Lund is a designated Parent Child Center supporting Chittenden County families with young children.",
    phero("Child &amp; family services", 'Expanding what\'s possible for <span class="serif it">children and the adults in their lives.</span>',
          "Being a parent is one of the toughest jobs in the world. As a designated Parent Child Center, Lund supports families with children ages 0 to 5 in Chittenden County.",
          "classroom.png", [("Child &amp; family services", None)],
          btn("Find support", "#programs") + btn("Family resources", "family-resources.html", "ghost"))
    + sec(split("playground.png",
                '<span class="eyebrow">We can help you with</span><h2 class="sec">Support for <span class="serif it">real life.</span></h2>'
                '<p class="lede">We support parents through challenges such as education, employment, parenting stress, parental incarceration and substance use.</p>'
                + checks(["Job skill training", "Removing barriers to employment", "Parenting skills", "Understanding and supporting child development", "Peer connection through playgroups and parent education", "Housing resources for stable family homes", "Reducing the trauma of parental incarceration on children"], 2)))
    + sec(cards([
        {"t": "Early Childhood Education", "p": "5 STAR rated, trauma-informed care and education for children six weeks to five years.", "href": "early-education.html", "img": "classroom.png", "tag": "Ages 6 wks to 5"},
        {"t": "Home Visits", "p": "Free parent coaching and child development education, in your home.", "href": "home-visits.html", "img": "home-visit.png", "tag": "Free"},
        {"t": "Kids-A-Part", "p": "Reducing the effects of parental incarceration on children and families.", "href": "kids-a-part.html", "img": "bicycle.png", "tag": "Families"},
        {"t": "Supervised Visitation &amp; Exchange", "p": "A safe, welcoming place for children to spend time with a parent they do not live with.", "href": "supervised-visitation.html", "img": "playground.png", "tag": "Safe contact"},
        {"t": "Family Resources", "p": "Playgroups, outreach, food pantries, clothing and the Family Advisory Committee.", "href": "family-resources.html", "img": "joy-gifts.png", "tag": "Community"},
        {"t": "First Steps", "p": "A free, semester-long training program for careers in early childhood education.", "href": "first-steps.html", "img": "office.png", "tag": "Free training"},
    ]), "Parent Child Center programs", 'Help for every <span class="serif it">stage.</span>',
        "Our programs also include DULCE, which supports families with newborns during the first six months at well-child visits, and engagement and outreach supports.", id_="programs")
    + HELP_BAND, "classroom.png")

add("early-education", "Early Childhood Education", "Lund's 5 STAR early childhood program for children six weeks to five years old.",
    phero("Early childhood education", 'A strong start makes a <span class="serif it">lifelong difference.</span>',
          "Birth to five is a critical window for brain development. Our 5 STAR rated, play-based program serves children from six weeks to five years old, Monday through Friday.",
          "classroom.png", [("Family services", "family-services.html"), ("Early education", None)],
          btn("Join the waitlist", "mailto:judyh@lundvt.org?subject=Early%20Education%20waitlist"))
    + sec(facts([("5 STAR", "Program rating"), ("6 wks to 5", "Ages served"), ("Mon to Fri", "Program days"), ("Howard Center", "In-classroom therapeutic partner")]), cls="tight")
    + sec(split("playground.png",
                '<span class="eyebrow">Our approach</span><h2 class="sec">Learning through <span class="serif it">play.</span></h2>'
                '<p class="lede">Our curriculum supports social, emotional, physical and cognitive development. Care is built on warmth, acceptance and the recognition that each child is an individual, and on the relationship among teacher, child and family.</p>'
                + checks(["Outdoor time, singing, painting and reading", "Dancing, building and sharing", "Problem-solving and friendship-building", "Curriculum developed with each family's goals", "Regular developmental screening with early intervention", "Parenting support and community connections"], 2)))
    + sec(split("classroom.png",
                '<span class="eyebrow">Why it matters</span><h3 class="h3">The research is clear</h3>'
                '<p>High-quality early childhood programs are linked to better educational attainment, job skills and health coverage, and to lower rates of substance use, arrest and incarceration, especially for children affected by poverty, abuse or early trauma.</p>', flip=True), cls="tight")
    + sec('<div class="duo">' + contact("Judy Harvey", "Enrollment", email="judyh@lundvt.org", note="Email your child's name, date of birth, your phone number and the date you would like care to begin. Because demand is high, we may not reply to every email, but you will be added to the waitlist and contacted when a spot opens.")
          + '<div class="panel rv"><h4>Interested in teaching?</h4><p>First Steps is a free, semester-long training program that prepares adults to work in Vermont\'s early childhood workforce.</p>'
          + f'<div class="ctas">{btn("About First Steps", "first-steps.html", "ghost")}</div></div></div>', "Enrollment", 'Join the <span class="serif it">waitlist.</span>', cls="tight")
    + related(FAMILY_REL), "classroom.png")

add("home-visits", "Home Visits", "Free parent coaching and child development education in your home.",
    phero("Home visits", 'Support that comes <span class="serif it">to your door.</span>',
          "Lund offers free parent coaching and child development education in families' homes, helping parents who may feel isolated or hesitant to ask for help.",
          "home-visit.png", [("Family services", "family-services.html"), ("Home visits", None)],
          btn("Enroll or refer", "mailto:juliannen@lundvt.org"))
    + sec('<div class="duo">'
          '<div class="panel rv"><span class="tag">Model one</span><h4>Responsive Home Visiting</h4><p class="muted">Family Education</p>'
          '<p>Visits respond to time-limited needs and shorter-term goals: identifying needs, setting parenting goals, supporting child development, playing with children and building social connections. One or two visits, or ongoing weekly visits, at home or in the community.</p>'
          + checks(["Confident, supported parents", "Safe children", "Age-appropriate developmental opportunities"]) + "</div>"
          '<div class="panel rv"><span class="tag">Model two</span><h4>Sustained Home Visiting</h4><p class="muted">Parents as Teachers</p>'
          '<p>An internationally recognized, evidence-based program with personal visits, group connections, a resource network and screening, with regular visits through age five.</p>'
          + checks(["Better knowledge of child development", "Early detection of delays and health issues", "Prevention of abuse and neglect", "Improved school readiness"]) + "</div></div>",
          "Two ways to visit", 'Choose what fits <span class="serif it">your family.</span>')
    + sec(split("nursery.png",
                '<span class="eyebrow">Eligibility</span><h3 class="h3">Who can enroll</h3>'
                + checks(["Families during pregnancy or expecting a newborn", "Families at any point postpartum through the child's fifth year", "Families enrolled in Vermont Medicaid or Dr. Dynasaur"])
                + '<p class="note">Referrals come from physicians, schools, social service agencies, faith communities and families themselves. Home visiting is part of Vermont\'s Children\'s Integrated Services network.</p>'), cls="tight")
    + sec(contact("Julianne Nickerson", "Home Visiting", email="juliannen@lundvt.org", note="To enroll, learn more or make a referral, email Julianne. Referral forms can be completed and emailed to her."), cls="tight")
    + related(FAMILY_REL), "home-visit.png")

add("kids-a-part", "Kids-A-Part", "Support for children of incarcerated parents and their families.",
    phero("Kids-A-Part parenting program", 'Keeping families connected <span class="serif it">through incarceration.</span>',
          "Kids-A-Part supports children of parents in prison and their families, with services that depend on the parent's length of stay and the family's relationship.",
          "bicycle.png", [("Family services", "family-services.html"), ("Kids-A-Part", None)],
          btn("Contact Jess", "mailto:jessk@lundvt.org") + btn("Request a training", "mailto:kidsApart@lundvt.org", "ghost"))
    + sec('<div class="tri">'
          '<div class="panel rv"><h4>Parenting Program</h4><p class="muted">At CRCF and NSCF</p>' + checks(["Individual parenting goals from intake through release planning", "In-person and virtual visits in a child-centered space", "Therapeutic, educational and activity groups", "Training for Corrections staff"]) + "</div>"
          '<div class="panel rv"><h4>Community Case Management</h4>' + checks(["Support for children of incarcerated parents and their caregivers", "Help with community resources and the justice system", "Guidance on talking with children about incarceration", "Consultation for community partners"]) + "</div>"
          '<div class="panel rv"><h4>Enhanced Case Coordination</h4>' + checks(["Collaboration with DCF, schools, therapists, Family Court, GALs and Corrections", "Healthy communication between children, caregivers and parents", "Mail, phone and in-person contact in a child-friendly visiting space"]) + "</div></div>",
          "Our services", 'A continuum of <span class="serif it">care.</span>')
    + sec('<div class="duo">' + contact("Jess Kell", "KAP Parenting Program Coordinator", "(802) 207-5507", "jessk@lundvt.org")
          + '<div class="panel rv"><h4>Trainings for your group</h4><p>Kids-A-Part trains groups of any size in Vermont on how parental incarceration affects children. Past audiences include DCF social workers, school nurses, law enforcement, faith organizations, child care providers, foster parents, teachers and guardians ad litem.</p>'
          + f'<div class="ctas">{btn("kidsApart@lundvt.org", "mailto:kidsApart@lundvt.org", "ghost")}</div></div></div>', cls="tight")
    + related(FAMILY_REL), "bicycle.png")

add("supervised-visitation", "Supervised Visitation &amp; Exchange", "A safe, welcoming place for children to spend time with a parent or relative they do not live with.",
    phero("Supervised visitation &amp; exchange", 'Safe time <span class="serif it">together.</span>',
          "Lund gives children a safe, welcoming place to spend time with a non-custodial parent or other relatives they do not live with. The safety and wellness of all children is one of Lund's most important goals.",
          "playground.png", [("Family services", "family-services.html"), ("Supervised visitation", None)],
          btn("Contact Erin", "mailto:erinc@lundvt.org"))
    + sec(split("playground.png",
                '<span class="eyebrow">What we provide</span><h2 class="sec">Visits that put <span class="serif it">children first.</span></h2>'
                + checks(["Visit planning with parents or guardians", "Facilitator support for positive parenting during visits", "Coordination with DCF social workers", "Parenting education", "Overall family support during visits"])
                + '<p class="note">Visits take place in Lund\'s Glen Road play lab and outdoor playground.</p>'))
    + sec(contact("Erin Curley", "Supervised Visitation", "802-448-3614", "erinc@lundvt.org"), cls="tight")
    + related(FAMILY_REL), "playground.png")

add("family-resources", "Family Resources", "Playgroups, outreach, food pantries, low-cost clothing and parent leadership for Chittenden County families.",
    phero("Family resources", 'You are part of <span class="serif it">a community.</span>',
          "As a designated Parent Child Center, Lund offers prevention and early intervention through home visits, parent education, playgroups, resource access and concrete supports.",
          "joy-gifts.png", [("Family services", "family-services.html"), ("Family resources", None)],
          btn("Talk with Mairav", "mailto:mairavs@lundvt.org"))
    + sec('<div class="duo">' + contact("Mairav Simon", "Outreach", "802-861-2154", "mairavs@lundvt.org", "Help with parenting support, playgroups and events; financial support for housing, childcare, food and economic services, plus diapers and emergency aid; and referrals to child development and children's mental health supports. Cell: 802-495-9215.")
          + '<div class="panel rv"><span class="tag">Now recruiting</span><h4>Family Advisory Committee</h4><p>Parents and caregivers advise Lund on programs and services. Members attend at least four of six meetings held every six weeks, complete training and help represent Lund.</p>'
          + checks(["Snacks and a childcare stipend if needed", "An attendance stipend", "Community connections and skill-building"])
          + f'<div class="ctas">{btn("Self-nomination form", "https://lundvt.org/wordpress/wp-content/uploads/2024/05/FAC-Lund-Self-Nomination-Form.pdf", "ghost", True)}</div></div></div>',
          "Outreach", 'Real help, <span class="serif it">right now.</span>')
    + sec(cards([
        {"t": "Richmond Playgroup", "p": "Free weekly playgroup for ages 0 to 5, Wednesdays 9 to 11 AM at Richmond Free Library. June to August at Volunteers' Green.", "href": "contact.html", "tag": "Wednesdays", "go": "Ask us"},
        {"t": "Wacky Wednesday Playgroup", "p": "Free outdoor play, Wednesdays 10:30 AM to 12 PM on the green at 50 Joy Drive. No registration needed; older siblings welcome.", "href": "contact.html", "tag": "Wednesdays", "go": "Ask us"},
        {"t": "Walk and Talk with Eileen", "p": "Free Friday morning walk at 9 AM from the Allen Brook Nature Trail lot, 39 N Williston Rd. Rain or shine. Call or text 802-495-9229.", "href": "tel:+18024959229", "tag": "Fridays", "go": "Call or text"},
    ]), "Playgroups &amp; events", 'Come <span class="serif it">play with us.</span>', cls="tight")
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>Food pantries &amp; free meals</h4><div class="linklist">'
          '<a href="https://feedingchittenden.org/programs/food-shelf/" target="_blank" rel="noopener">Feeding Chittenden County, Burlington</a>'
          '<a href="https://easternusa.salvationarmy.org/northern-new-england/greater-burlington/" target="_blank" rel="noopener">Salvation Army, Burlington</a>'
          '<a href="https://www.auntdotsplace.com/about-us/" target="_blank" rel="noopener">Aunt Dot\'s Place, Essex</a>'
          '<a href="https://northendfoodpantry.org/foodshelfburlington/" target="_blank" rel="noopener">North End Food Pantry, Burlington</a>'
          '<a href="https://www.umcburlington.com/giving/" target="_blank" rel="noopener">First United Methodist Church, Burlington</a>'
          '<a href="https://www.fccej.org/v5/serving-others/heavenly-food-pantry/#visit" target="_blank" rel="noopener">Heavenly Food Pantry, Essex Junction</a></div></div>'
          '<div class="panel rv"><h4>Low-cost clothing</h4><div class="linklist">'
          '<span>Saint Anthony\'s Parish Hall</span>'
          '<a href="https://firstchurchburlington.org/service-outreach/possibilityshop/" target="_blank" rel="noopener">Possibility Shop, First Congregational Church of Burlington</a>'
          '<a href="https://www.umcburlington.com/calendar/" target="_blank" rel="noopener">Every Monday Thrift Shop, First United Methodist Church</a>'
          '<a href="https://www.fccej.org/v5/serving-others/heavenly-cents-thrift-shop/" target="_blank" rel="noopener">Heavenly Cents Thrift Shop, Essex Junction</a></div>'
          f'<div class="ctas">{btn("Full directory (PDF)", "https://lundvt.org/wordpress/wp-content/uploads/2024/03/Food-Pantries-Thrift-Stores.pdf", "ghost", True)}</div></div></div>',
          "Community resources", 'Food, clothing <span class="serif it">and more.</span>', cls="tight")
    + related(FAMILY_REL), "joy-gifts.png")

add("first-steps", "First Steps", "A free, semester-long training program for careers in Vermont early childhood education.",
    phero("First Steps workforce program", 'Start a career that <span class="serif it">shapes futures.</span>',
          "First Steps is a free, semester-long training program that prepares adults for early childhood education jobs in Vermont. Graduates are ready to work as assistant teachers.",
          "office.png", [("Family services", "family-services.html"), ("First Steps", None)],
          btn("Apply online", "https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=SseGlQS7lUuo2FEO9mjzzTchetRyBxVFuXFscOuIPQ9UNk9aT1dKRU5MUk1ZRkVURzhVSkQ1OEdDRi4u", ext=True))
    + sec(facts([("Free", "No cost to participants"), ("$800", "Completion bonus eligibility"), ("45 hrs", "Early Childhood Fundamentals course"), ("Sept 14 to Dec 21", "2026 program dates")]), cls="tight")
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>What you receive</h4>' + checks(["Early Childhood Fundamentals Course (45 hours, cohort-based)", "Pediatric First Aid and CPR certification", "Diversity, Equity &amp; Inclusion training", "Additional early childhood education trainings", "Hands-on classroom observation in a range of settings", "Eligibility for an $800 completion bonus"]) + "</div>"
          '<div class="panel rv"><h4>Who should apply</h4>' + checks(["Chittenden County residents", "Adults with a high school diploma or GED who want to work with young children", "People seeking a career change or new opportunity", "Community members from diverse cultural and linguistic backgrounds", "No prior early childhood experience needed"])
          + '<p class="note">The enrollment deadline for the fall 2026 cohort was August 30, 2026. Contact Lund about future cohorts.</p></div></div>',
          "The program", 'Everything you need <span class="serif it">to begin.</span>')
    + related(FAMILY_REL) + HELP_BAND, "office.png")

# ======================= TREATMENT =======================
add("treatment", "Treatment", "Family-centered treatment for parental substance use and mental health, with the whole family at the center of care.",
    phero("Treatment", 'Helping families <span class="serif it">heal and grow together.</span>',
          "Lund treats parental substance use and mental health disorders with a family-centered approach. The whole family is the focus of care.",
          "residential.png", [("Treatment", None)],
          btn("Make a residential referral", "mailto:Residentialreferralteam@lundvt.org") + btn("Outpatient referral", "mailto:outpatientreferralteam@lundvt.org", "ghost"))
    + sec(cards([
        {"t": "Residential Program", "p": "The only residential facility in Vermont where parents and young children live together during treatment. Now accepting referrals.", "href": "residential.html", "img": "residential.png", "tag": "Openings now"},
        {"t": "Outpatient Treatment", "p": "Assessments, individual, family and group therapy, with telehealth and in-person options.", "href": "outpatient.html", "img": "counseling-room.png", "tag": "Medicaid accepted"},
        {"t": "Regional Partnership Program", "p": "Outreach and assessment that connects parents in child protection cases to treatment.", "href": "regional-partnership.html", "img": "office.png", "tag": "With DCF"},
    ]), "Our treatment services", 'Integrated, <span class="serif it">family-focused care.</span>',
        "Lund clinicians coordinate with our other family support programs, so treatment and parenting support work together.")
    + sec(quote("At Lund I was able to get the help I needed and build a better life for us both.", "Lund client"), cls="tight")
    + HELP_BAND, "residential.png")

add("residential", "Residential Program", "Vermont's only residential treatment program where parents and young children live together.",
    phero("Residential treatment", 'Heal together. <span class="serif it">Stay together.</span>',
          "Lund's Residential Treatment Program in Burlington is the only residential facility in Vermont where pregnant or parenting people live with their young children while the whole family takes part in treatment. The program currently has openings.",
          "residential.png", [("Treatment", "treatment.html"), ("Residential program", None)],
          btn("Make a referral", "mailto:Residentialreferralteam@lundvt.org") + btn("Call 802-864-7467", "tel:+18028647467", "ghost"))
    + sec(facts([("24/7", "Therapeutic and parenting support"), ("Under 5", "Children live on-site with parents"), ("1 year", "Aftercare after discharge"), ("No age limit", "For parents")]), cls="tight")
    + sec(split("residential.png",
                '<span class="eyebrow">What\'s included</span><h2 class="sec">A home base <span class="serif it">for recovery.</span></h2>'
                + checks(["24-hour staffing for therapeutic and parenting support", "Individual and group parenting education", "Developmental screening and support for children", "On-site medical support and care coordination", "Shared bedrooms, living space, bathrooms and laundry", "Communal meals and shared household chores", "Transition planning before discharge", "Aftercare from a Family Engagement Specialist for up to a year"], 2)))
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>Who we serve</h4>' + checks(["Pregnant or parenting people struggling with substance use or mental health", "Families with co-parenting, reunification or full custody arrangements", "Parents of any age", "Children living in the program must be under 5", "Parents must be pregnant or parenting an eligible child at least 51% of the time"])
          + '<p class="note">Parents with older children can get help with ongoing contact and visitation.</p></div>'
          + contact("Residential Referral Team", "76 Glen Road, Burlington", "802-864-7467", "Residentialreferralteam@lundvt.org", "Not sure the program is a good fit? Our staff will walk you through your options.")
          + "</div>", "Eligibility &amp; referrals", 'Is it right <span class="serif it">for you?</span>', cls="tight")
    + related(TREAT_REL), "residential.png")

add("outpatient", "Outpatient Treatment", "Outpatient mental health and substance use treatment for parents, with telehealth and in-person options.",
    phero("Outpatient treatment", 'Care that fits <span class="serif it">your life.</span>',
          "Individual and group mental health and substance use treatment for parents, in person at 50 Joy Drive or by telehealth.",
          "counseling-room.png", [("Treatment", "treatment.html"), ("Outpatient", None)],
          btn("Make a referral", "mailto:outpatientreferralteam@lundvt.org"))
    + sec(split("counseling-room.png",
                '<span class="eyebrow">Services</span><h2 class="sec">Whole-family <span class="serif it">treatment.</span></h2>'
                + checks(["Comprehensive substance use assessments", "Mental health evaluations", "Observed and random urinalysis screenings", "Individual, family and couples therapy", "Child and family therapy", "Clinical group treatment", "Aftercare and peer support", "Telehealth and in-person options"], 2)))
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>Insurance &amp; access</h4>' + checks(["Medicaid and a variety of private insurance accepted", "Hoehl Family Building, 50 Joy Drive, South Burlington", "Free parking and nearby bus stops", "Supported by the United Way of Northwest Vermont"]) + "</div>"
          + contact("Outpatient Referral Team", "Outpatient Clinical", "802-864-7467", "outpatientreferralteam@lundvt.org") + "</div>", cls="tight")
    + related(TREAT_REL), "counseling-room.png")

add("regional-partnership", "Regional Partnership Program", "A voluntary program connecting parents in child protection cases to substance use treatment.",
    phero("Regional Partnership Program", 'Getting families to treatment, <span class="serif it">sooner.</span>',
          "RPP is a voluntary program that improves the well-being and permanency outcomes of children affected by caretaker substance use, by increasing access to treatment and engagement in services.",
          "office.png", [("Treatment", "treatment.html"), ("Regional Partnership", None)])
    + sec('<div class="stats">'
          '<div class="stat rv"><b>919</b><span>Parents referred to RPP in FY23</span></div>'
          '<div class="stat rv"><b>96<sup>%</sup></b><span>Of parents offered services engaged</span></div>'
          '<div class="stat rv"><b>68<sup>%</sup></b><span>Recommended for assessment completed it</span></div>'
          '<div class="stat rv"><b>70<sup>%</sup></b><span>At-risk parents completed RPP and were in treatment at case closure</span></div></div>',
          "FY23 outcomes", 'Results that <span class="serif it">matter.</span>')
    + sec(split("counseling-room.png",
                '<span class="eyebrow">How it works</span><h3 class="h3">Embedded in every DCF district office</h3>'
                '<p>RPP staff are based in each DCF district office. They screen for problematic substance use at the front end of child protection cases and link parents to treatment.</p>'
                + checks(["On-the-spot substance use screens", "Referrals to indicated treatment services", "Help with barriers to engagement", "Consultation for DCF district office staff"])
                + '<p class="note">A partnership of the Department for Children and Families, the Vermont Department of Health Division of Substance Use Programs, and Lund.</p>'), cls="tight")
    + related(TREAT_REL) + HELP_BAND, "office.png")

# ======================= GET HELP =======================
add("pregnant", "Pregnant and Need Help?", "Options counseling, treatment, education and adoption services for pregnant people in Vermont.",
    phero("Pregnant and need help?", 'Making a decision doesn\'t have <span class="serif it">to be scary.</span>',
          "Lund offers nonjudgmental, compassionate support for you and your partner or family, whatever you decide.",
          "nursery.png", [("Get help", None), ("Pregnant", None)],
          btn("Call (802) 864-7467", "tel:+18028647467") + btn("Toll-free (800) 639-1741", "tel:+18006391741", "ghost"))
    + sec(cards([
        {"t": "Options Counseling", "p": "Talk through all of your pregnancy options with someone who will not judge or pressure you.", "href": "options-counseling.html", "img": "counseling-room.png", "tag": "Confidential"},
        {"t": "Treatment", "p": "Services for pregnant people struggling with addiction or mental health, including residential care.", "href": "treatment.html", "img": "residential.png", "tag": "Family-centered"},
        {"t": "Adoption", "p": "If you are considering adoption, we help you make a plan around your hopes and wishes.", "href": "adoption.html", "img": "adoption-hands.png", "tag": "Your plan"},
    ]), "How we can help", 'You are <span class="serif it">not alone.</span>', "We also offer an education program designed to help pregnant participants reach their educational goals.")
    + sec(quote("This place has been a life changer. You are never alone; there is always someone here to talk to.", "Lund client"), cls="tight")
    + HELP_BAND, "nursery.png")

add("parents", "Parents Seeking Help", "Every parent needs support. Lund offers integrated family support, parenting education and treatment.",
    phero("Are you a parent seeking help?", 'Every parent <span class="serif it">needs support.</span>',
          "Caring for a child can be especially hard when life is complicated by substance use, poverty or abuse. Make a new start with Lund's integrated family support services.",
          "home-visit.png", [("Get help", None), ("Parents", None)],
          btn("Call (802) 864-7467", "tel:+18028647467") + btn("Family resources", "family-resources.html", "ghost"))
    + sec(cards([
        {"t": "Family Support Services", "p": "Early education, playgroups, visitation and Parent Child Center services.", "href": "family-services.html", "img": "classroom.png", "tag": "Ages 0 to 5"},
        {"t": "Parenting Education", "p": "Free home visits with parent coaching and child development education.", "href": "home-visits.html", "img": "home-visit.png", "tag": "At home"},
        {"t": "Support for Adoptive Families", "p": "Post-adoption and guardianship support, for life.", "href": "ongoing-support.html", "img": "adoption-hands.png", "tag": "For life"},
        {"t": "Treatment", "p": "Residential and outpatient care for parental substance use and mental health.", "href": "treatment.html", "img": "residential.png", "tag": "Whole family"},
        {"t": "Kids-A-Part", "p": "Support for children and caregivers when a parent is incarcerated.", "href": "kids-a-part.html", "img": "bicycle.png", "tag": "Families"},
        {"t": "Supervised Visitation", "p": "Safe, welcoming visits with a parent or relative.", "href": "supervised-visitation.html", "img": "playground.png", "tag": "Safe contact"},
    ]), "Support for parents", 'A new start <span class="serif it">begins here.</span>')
    + sec(quote("Without you, I could not imagine how my life and the girls' life would be. Thank you!", "Jessica, Family Education participant"), cls="tight")
    + HELP_BAND, "home-visit.png")

# ======================= GIVE =======================
add("give", "Ways to Give", "Support Lund through monthly, corporate, planned, stock and in-kind gifts.",
    phero("Ways to give", 'Every gift is <span class="serif it">a doorway.</span>',
          "Your generosity helps Vermont children grow up in safe, secure and loving families. Give online, by mail or by phone.",
          "lake-event.png", [("Ways to give", None)],
          btn("Donate now", DONATE) + btn("Give monthly", DONATE, "ghost"))
    + sec('<div class="give">'
          f'<a class="g rv" href="{DONATE}"><span class="ic">1</span><h4>One-time gift</h4><p>Give today, or make a pledge paid over time.</p><span class="go">Donate now →</span></a>'
          f'<a class="g rv" href="{DONATE}"><span class="ic">2</span><h4>Monthly giving</h4><p>A secure monthly or bimonthly gift that sustains families all year.</p><span class="go">Give monthly →</span></a>'
          '<a class="g rv" href="mailto:emilyh@lundvt.org"><span class="ic">3</span><h4>Corporate giving</h4><p>Companies that share our commitment to Vermont families can invest in Lund\'s work.</p><span class="go">Contact Emily Hecker →</span></a>'
          '<a class="g rv" href="#planned"><span class="ic">4</span><h4>Planned giving</h4><p>Include Lund in your estate plans, which may offer tax benefits.</p><span class="go">See options →</span></a>'
          '<a class="g rv" href="https://lundvt.org/making-a-gift-of-stock-or-securities-to-lund/"><span class="ic">5</span><h4>Stocks &amp; securities</h4><p>Appreciated securities may provide a deduction at full fair market value and may avoid capital gains, as the law permits.</p><span class="go">Give stock →</span></a>'
          '<a class="g rv" href="in-kind.html"><span class="ic">6</span><h4>In-kind donations</h4><p>Give new items from our current needs list.</p><span class="go">See the needs list →</span></a>'
          "</div>", "Ways to give", 'Choose how you <span class="serif it">give.</span>')
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>Give by mail</h4><p>Send a check payable to "Lund" to:<br><b>Development Office, Lund<br>50 Joy Drive, South Burlington, VT 05403</b></p></div>'
          '<div class="panel rv"><h4>Give by phone</h4><p>Call the Development Office at <a href="tel:+18028647467">(802) 864-7467</a> or email <a href="mailto:development@lundvt.org">development@lundvt.org</a>.</p></div></div>', cls="tight")
    + sec('<div class="cgrid c3">' + "".join(
        f'<a class="tcard rv" href="{h}"><h3>{t}</h3><p>{p}</p><span class="go">{arrow("Learn more")}</span></a>' for t, p, h in [
            ("Wills &amp; living trusts", "Make a bequest to Lund in your will or living trust.", "https://lundvt.org/wills-and-living-trusts/"),
            ("Beneficiary designations", "Name Lund as a beneficiary of life insurance or retirement accounts.", "https://lundvt.org/beneficiary-designations/"),
            ("Charitable gift annuity", "Support Lund and receive income for life.", "https://lundvt.org/charitable-gift-annuities/"),
            ("Charitable lead trust", "Provide income to Lund for a period, then pass assets to heirs.", "https://lundvt.org/charitable-lead-trust/"),
            ("Charitable remainder trust", "Receive income now, with the remainder supporting Lund.", "https://lundvt.org/charitable-remainder-trust/"),
            ("Tangible property or real estate", "Give property or real estate to support Vermont families.", "https://lundvt.org/tangible-property-or-real-estate/"),
        ]) + "</div>"
        + '<div class="legal rv"><span>Name Lund as a beneficiary:</span><span><b>Legal name</b> Lund Family Center, Inc.</span><span><b>EIN</b> 03-0179434</span><span><b>Status</b> 501(c)(3)</span><span><b>Address</b> 50 Joy Drive, South Burlington, VT 05403</span></div>'
        + '<p class="note rv">Planned gifts let you support Lund without a large outright gift, may offer tax advantages, and can be set up at any time, including Qualified Charitable Distributions. This is general information, not legal, accounting or other professional advice. Please consult your advisors.</p>',
        "Planned giving", 'A legacy for <span class="serif it">Vermont families.</span>', id_="planned")
    + sec(split("joy-gifts.png",
                '<span class="eyebrow">More ways to help</span><h3 class="h3">Holiday giving &amp; events</h3>'
                '<p>Brighten the holidays through the JOY Drive, or join us at Lund by the Lake and other fundraising events.</p>'
                + f'<div class="ctas">{btn("JOY Drive", "joy-drive.html")}{btn("Events", "get-involved.html#events", "ghost")}</div>'), cls="tight")
    + GIVE_BAND, "lake-event.png")

needs = {
    "General operations": ["Diapers (especially larger sizes) and pull-ups", "Wipes", "Similac formula", "Reusable water bottles", "Body wash, shampoo and conditioner", "Weighted blankets", "Gift cards ($25, $50 or $100) for Amazon, Target, Walmart and gas stations"],
    "Adoption programs": ["Kinetic Sand and slime-making supplies", "Play-Doh", "Paint canvases and paint sets", "Small or medium Lego sets (ages 7 to 17)", "Battleship games", "Gift cards for Walmart, McDonald's, Target and Amazon"],
    "Early Childhood Education": ["Washable tempera paint (pints or gallons)", "Multicultural baby dolls", "Crib sheets", "Washcloths", "Shatterproof mountable mirrors"],
    "Residential Treatment": ["Room décor and organizers", "Twin bedding and towels", "Beauty and self-care products", "Bags and backpacks", "Household items and toiletries", "Tampons (regular, super, super+)", "Arts and crafts", "Children's toys, baby items and clothing", "Books and journals", "Swim diapers"],
}
add("in-kind", "In-Kind Donations", "Lund's current needs list for new items across our programs.",
    phero("In-kind donations", 'Small things, <span class="serif it">big difference.</span>',
          "New items from our current needs list go straight to the families in our programs. We are not able to accept used items or clothing.",
          "joy-gifts.png", [("Ways to give", "give.html"), ("In-kind", None)],
          btn("Shop our GiftDrive list", "https://www.giftdrive.org/drive/562", ext=True) + btn("Call to drop off", "tel:+18028647467", "ghost"))
    + sec('<div class="duo">' + "".join(f'<div class="panel rv"><h4>{k}</h4>{checks(v)}</div>' for k, v in needs.items()) + "</div>",
          "Current needs", 'What families <span class="serif it">need now.</span>', "All items must be new.")
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>Drop-off</h4><p>Please call <a href="tel:+18028647467">802-864-7467</a> before bringing items so we can schedule a date and time that works.</p></div>'
          + contact("Megan Clodgo", "Diaper and supply drives", email="meganc@lundvt.org") + "</div>", cls="tight")
    + GIVE_BAND, "joy-gifts.png")

add("joy-drive", "JOY Drive", "Lund's holiday gift drive for the families we serve.",
    phero("JOY Drive", 'Make the holidays <span class="serif it">brighter.</span>',
          "Each holiday season, community members and organizations come together to give gifts to Lund families.",
          "joy-gifts.png", [("Ways to give", "give.html"), ("JOY Drive", None)],
          btn("Sign up with Megan", "mailto:meganc@lundvt.org?subject=JOY%20Drive") + btn("Make a gift", DONATE, "ghost"))
    + sec(cards([
        {"t": "Holiday Gift Display", "p": "Host a display of family snowflakes showing each family's wants and needs, so donors can shop for specific requests.", "href": "mailto:meganc@lundvt.org?subject=JOY%20Drive%20display", "tag": "Businesses", "go": "Host a display"},
        {"t": "Be matched with a family", "p": "Request a number of families and we will send you their information.", "href": "mailto:meganc@lundvt.org?subject=JOY%20Drive%20match", "tag": "Individuals", "go": "Get matched"},
        {"t": "Host a gift drive", "p": "Collect items from the wish list. We also accept new, unwrapped items that are not on the list.", "href": "mailto:meganc@lundvt.org?subject=JOY%20Drive%20gift%20drive", "tag": "Groups", "go": "Host a drive"},
        {"t": "Monetary donation", "p": "A gift of money, in addition to gifts, helps us meet every family's needs.", "href": DONATE, "tag": "Everyone", "go": "Donate today"},
    ], 2), "Four ways to give", 'Choose your way <span class="serif it">to give joy.</span>')
    + sec(split("joy-gifts.png",
                '<span class="eyebrow">Wish list highlights</span><h3 class="h3">What families ask for</h3>'
                + checks(["Toys and educational kits", "Kids' clothing and winter gear", "Self-care and beauty products", "Weighted blankets, bedding and towels", "Straight Talk phones and refill cards", "Headphones", "Arts and crafts supplies", "Bags", "Gift cards for gas, groceries, Walmart and Amazon"], 2)
                + '<p class="note">To sign up or confirm drop-off details, contact Megan Clodgo at <a href="mailto:meganc@lundvt.org">meganc@lundvt.org</a> or <a href="tel:+18028612585">802-861-2585</a>. Volunteers also help sort gifts each December.</p>'), cls="tight")
    + GIVE_BAND, "joy-gifts.png")

add("get-involved", "Volunteer &amp; Events", "Volunteer, intern or attend a fundraising event with Lund.",
    phero("Get involved", 'There are many ways <span class="serif it">to help.</span>',
          "Volunteer your time, build your career with an internship, or celebrate Lund families at one of our events.",
          "lake-event.png", [("Get involved", None)],
          btn("Volunteer", "#volunteer") + btn("Events", "#events", "ghost"))
    + sec('<div class="events">'
          f'<div class="event-hero rv">{img("lake-event.png", "A lakeside terrace with string lights")}<div class="body"><span class="date">May 6, 2027 · Hula, 50 Lakeside Ave, Burlington</span><h3>Lund by the Lake</h3><p>Making Waves for Vermont Children and Families. Explore interactive exhibits about Lund\'s work, then hear Lund families share how it changed their lives.</p>{btn("RSVP and donate", "https://givebutter.com/lundbythelake", ext=True)}</div></div>'
          '<div class="ev-list">'
          '<a class="ev rv" href="https://www-vermontcomedyclub-com.seatengine.com/shows/378592" target="_blank" rel="noopener"><div><span class="date">December 19, 2026 · Vermont Comedy Club</span><h4>Good Clean Fun Comedy Show</h4><p>An all-ages improv show for the whole family. Ticket sales support Lund.</p></div><span class="link" style="align-self:flex-start">Get tickets →</span></a>'
          '<a class="ev rv" href="joy-drive.html"><div><span class="date">This holiday season</span><h4>JOY Drive</h4><p>Lund\'s holiday gift drive. Give a gift, or volunteer to help sort gifts in December.</p></div><span class="link" style="align-self:flex-start">Learn more →</span></a>'
          "</div></div>", "Events", 'Gather for <span class="serif it">good.</span>', id_="events")
    + sec(cards([
        {"t": "Respite Provider", "p": "Supervise young children in the Residential Program while parents handle chores or attend meetings.", "href": "https://lundvt.org/wordpress/wp-content/uploads/2025/05/Respite-Providers-Residential-job-descriptions-2024.pdf", "tag": "Ongoing", "go": "Job description"},
        {"t": "Kids-A-Part support", "p": "Attend one or two Saturday morning visits a month at the correctional facility, helping children in and out. One-year commitment and DOC approval required.", "href": "kids-a-part.html", "tag": "Ongoing", "go": "About Kids-A-Part"},
        {"t": "JOY Drive gift sorting", "p": "Help sort holiday gifts for Lund families.", "href": "joy-drive.html", "tag": "December", "go": "About JOY Drive"},
        {"t": "Adoption Picnic", "p": "Help at our fall celebration for adoptive families.", "href": "mailto:volunteer@lundvt.org", "tag": "Fall", "go": "Volunteer"},
        {"t": "Playground clean-up", "p": "Bring your group to refresh our playgrounds.", "href": "mailto:volunteer@lundvt.org", "tag": "Spring &amp; fall", "go": "Bring a group"},
        {"t": "Apply to volunteer", "p": "Complete the Volunteer Information Form and email volunteer@lundvt.org.", "href": "https://lundvt.org/wordpress/wp-content/uploads/2025/05/Volunteer-Information-Form-2025_Fillable.pdf", "tag": "Start here", "go": "Volunteer form"},
    ]), "Volunteer", 'Give your <span class="serif it">time.</span>', id_="volunteer")
    + sec(split("office.png",
                '<span class="eyebrow">Internships</span><h2 class="sec">Grow your career <span class="serif it">with us.</span></h2>'
                '<p class="lede">Academic-year and summer placements across departments for students and emerging professionals from a variety of institutions and backgrounds.</p>'
                + checks(["Social work", "Early childhood education", "Family support", "Adoption", "Nonprofit administration"], 2)
                + f'<div class="ctas">{btn("people@lundvt.org", "mailto:people@lundvt.org")}{btn("802.861.2562", "tel:+18028612562", "ghost")}</div>'), id_="internships", cls="tight")
    + GIVE_BAND, "lake-event.png")

# ======================= ABOUT: CAREERS, NEWS, CONTACT =======================
add("careers", "Careers", "Join Lund's award-winning team serving more than 5,400 Vermonters a year.",
    phero("Careers", 'Work that <span class="serif it">changes lives.</span>',
          "Lund offers hope and opportunity to families through education, treatment, family support and adoption. Our award-winning team serves more than 5,400 people a year.",
          "office.png", [("About", "about.html"), ("Careers", None)],
          btn("View current openings", "https://lundvt.org/about-lund/employment/") + btn("Internships", "get-involved.html#internships", "ghost"))
    + sec(split("classroom.png",
                '<span class="eyebrow">Why Lund</span><h2 class="sec">Family-centered, <span class="serif it">integrated, together.</span></h2>'
                '<p class="lede">For generations, Lund has served Vermont children and families. Our teams in early education, adoption, family support and treatment work side by side, so every family gets care that fits together.</p>'
                + facts([("5,400+", "People served each year"), ("135", "Years of service"), ("4", "Integrated program areas"), ("Award-winning", "Team")])))
    + sec(cards([
        {"t": "Early childhood education", "p": "Teachers and assistant teachers in our 5 STAR program.", "href": "early-education.html", "tag": "Education", "go": "About the program"},
        {"t": "Clinical &amp; treatment", "p": "Clinicians, case managers and residential staff.", "href": "treatment.html", "tag": "Treatment", "go": "About treatment"},
        {"t": "Family support &amp; adoption", "p": "Family educators, social workers and outreach staff.", "href": "family-services.html", "tag": "Family services", "go": "About family services"},
    ]), "Where you could work", 'Find your <span class="serif it">place.</span>', cls="tight")
    + cta_band('Questions about <span class="serif it">working here?</span>', "Reach our People &amp; Culture team.",
               btn("people@lundvt.org", "mailto:people@lundvt.org") + btn("View openings", "https://lundvt.org/about-lund/employment/", "ghost"), "office.png"),
    "office.png")

news = [
    ("Recognition", "Katherine Boise named Vermont's 2026 Congressional Angel in Adoption", "https://lundvt.org/katherine-boise-named-vermonts-2026-congressional-angel-in-adoption/"),
    ("Programs", "Kids-A-Part expansion update", "https://lundvt.org/kids-a-part-expansion-update/"),
    ("Early childhood", "The benefits of outdoor play", "https://lundvt.org/benefits-of-outdoor-play/"),
    ("Meet the team", "Meet Mary, Post Permanency Service Provider", "https://lundvt.org/meet-mary-post-permanency-service-provider/"),
    ("Meet the team", "Meet Su Lin, Post Permanency Service Provider", "https://lundvt.org/meet-su-lin-post-permanency-service-provider/"),
    ("Meet the team", "Meet Katherine, Post Permanency Service Provider", "https://lundvt.org/meet-katherine-post-permanency-service-provider/"),
]
add("news", "News", "Stories and updates from Lund.",
    phero("Lund news", 'Stories from <span class="serif it">the field.</span>',
          "News, recognition and the people behind Lund's work.", "playground.png", [("About", "about.html"), ("News", None)])
    + sec('<div class="news">' + "".join(f'<a class="n-card rv" href="{h}"><span class="k">{k}</span><h4>{t}</h4><span class="link" style="align-self:flex-start">Read →</span></a>' for k, t, h in news)
          + f'</div><div class="ctas" style="margin-top:48px">{btn("News archive", "https://lundvt.org/category/news/", "ghost")}{btn("Press", "https://lundvt.org/about-lund/press/", "ghost")}</div>')
    + GIVE_BAND, "playground.png")

add("contact", "Contact", "Contact Lund in South Burlington and Burlington, Vermont.",
    phero("Contact", 'We are here <span class="serif it">to help.</span>',
          "Not sure which program or staff member to contact? Call our general line and we will connect you.",
          "farmhouse.png", [("Contact", None)],
          btn("(802) 864-7467", "tel:+18028647467") + btn("info@lundvt.org", "mailto:info@lundvt.org", "ghost"))
    + sec('<div class="contact-grid">'
          '<div class="panel rv"><h4>Call or write</h4><div class="clines big">'
          '<span>General information</span><a href="tel:+18028647467">(802) 864-7467</a>'
          '<span>Toll-free</span><a href="tel:+18006391741">(800) 639-1741</a>'
          '<span>Email</span><a href="mailto:info@lundvt.org">info@lundvt.org</a>'
          '<span>Fax</span><b>(802) 864-1619</b>'
          '<span>Adoption fax</span><b>(802) 861-6460</b></div></div>'
          '<form class="panel cform rv" id="contactForm"><h4>Send us a message</h4>'
          '<label>Name<input name="name" required autocomplete="name"></label>'
          '<label>Email<input type="email" name="email" required autocomplete="email"></label>'
          '<label>I\'m reaching out about<select name="topic"><option>General question</option><option>Adoption</option><option>Child &amp; family services</option><option>Treatment</option><option>Giving or volunteering</option><option>Careers</option></select></label>'
          '<label>Message<textarea name="message" rows="5" required></textarea></label>'
          f'<button class="btn btn-primary" type="submit">{arrow("Send message")}</button>'
          '<p class="note">This opens your email app with your message addressed to info@lundvt.org.</p></form></div>',
          "Get in touch", 'Talk with <span class="serif it">Lund.</span>')
    + sec('<div class="duo">'
          '<div class="panel rv"><h4>Hoehl Family Building</h4><p>50 Joy Drive, South Burlington, VT 05403<br>Early Education, Adoption, Community Services, Outpatient Clinical, and Business &amp; Development.</p>'
          '<div class="map"><iframe title="Map of 50 Joy Drive, South Burlington" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=50+Joy+Drive,+South+Burlington,+VT+05403&amp;output=embed"></iframe></div></div>'
          '<div class="panel rv"><h4>Residential Treatment Program</h4><p>76 Glen Road, Burlington, VT<br>Referrals: <a href="mailto:Residentialreferralteam@lundvt.org">Residentialreferralteam@lundvt.org</a></p>'
          '<div class="map"><iframe title="Map of 76 Glen Road, Burlington" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=76+Glen+Road,+Burlington,+VT&amp;output=embed"></iframe></div></div></div>'
          '<p class="note rv">Mailing address: Lund, PO Box 4009, Burlington, VT 05406.</p>', "Locations", 'Visit <span class="serif it">us.</span>', cls="tight")
    + sec('<div class="dir">' + "".join(f'<div class="rv"><b>{a}</b><span>{b}</span>{c}</div>' for a, b, c in [
        ("Options counseling", "Karisa T.", '<a href="mailto:karisat@lundvt.org">karisat@lundvt.org</a>'),
        ("Ongoing adoption support", "Melissa Appleton", '<a href="mailto:melissaa@lundvt.org">melissaa@lundvt.org</a>'),
        ("Early education waitlist", "Judy Harvey", '<a href="mailto:judyh@lundvt.org">judyh@lundvt.org</a>'),
        ("Home visits", "Julianne Nickerson", '<a href="mailto:juliannen@lundvt.org">juliannen@lundvt.org</a>'),
        ("Kids-A-Part", "Jess Kell", '<a href="mailto:jessk@lundvt.org">jessk@lundvt.org</a>'),
        ("Supervised visitation", "Erin Curley", '<a href="mailto:erinc@lundvt.org">erinc@lundvt.org</a>'),
        ("Family outreach", "Mairav Simon", '<a href="mailto:mairavs@lundvt.org">mairavs@lundvt.org</a>'),
        ("Outpatient referrals", "Referral team", '<a href="mailto:outpatientreferralteam@lundvt.org">outpatientreferralteam@lundvt.org</a>'),
        ("Residential referrals", "Referral team", '<a href="mailto:Residentialreferralteam@lundvt.org">Residentialreferralteam@lundvt.org</a>'),
        ("Corporate giving", "Emily Hecker", '<a href="mailto:emilyh@lundvt.org">emilyh@lundvt.org</a>'),
        ("Donations &amp; JOY Drive", "Megan Clodgo", '<a href="mailto:meganc@lundvt.org">meganc@lundvt.org</a>'),
        ("Volunteers", "Volunteer team", '<a href="mailto:volunteer@lundvt.org">volunteer@lundvt.org</a>'),
        ("Careers &amp; internships", "People &amp; Culture", '<a href="mailto:people@lundvt.org">people@lundvt.org</a>'),
        ("Development office", "Giving", '<a href="mailto:development@lundvt.org">development@lundvt.org</a>'),
    ]) + "</div>", "Program directory", 'Reach the right <span class="serif it">person.</span>', cls="tight"),
    "farmhouse.png")

add("404", "Page not found", "This page could not be found.",
    phero("404", 'This page has <span class="serif it">moved home.</span>',
          "We could not find that page. Try one of these, or call us at (802) 864-7467.",
          "farmhouse.png", [("Not found", None)],
          btn("Go home", "index.html") + btn("Contact us", "contact.html", "ghost")))
