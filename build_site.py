"""Generate services/ (14 service pages + hub) and the about/homes/contact pages.
Run: python build_site.py   (standard library only; re-run after editing SERVICES)."""
import json, re
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REVIEWED, REVIEWED_ISO = "9 December 2026", "2026-12-09"
NDIS = "https://www.ndis.gov.au"
SRC = {
    "supports": ("What are NDIS supports", "https://ndis.gov.au/participants/using-your-funding/understanding-your-ndis-funding/what-are-ndis-supports"),
    "rn": ("What is reasonable and necessary", NDIS + "/participants/creating-plan/understanding-plan-meeting/what-reasonable-and-necessary"),
    "groups": ("Registration groups or classes of support (NDIS Commission)", "https://www.ndiscommission.gov.au/provider-registration/apply-registration/registration-groups-or-classes-support"),
    "cb": ("What are capacity building supports", NDIS + "/participants/using-your-funding/different-budget-types/what-are-capacity-building-supports"),
    "rental": ("Rental assistance (Disability Gateway)", "https://www.disabilitygateway.gov.au/housing/rental"),
    "iea": ("Inclusive Employment Australia (DSS)", "https://www.dss.gov.au/inclusive-employment-australia"),
    "emp": ("Guide to employment (NDIS)", NDIS + "/participants/life-transitions/employment-support/guide-employment"),
    "mob": ("Mobility Allowance (Services Australia)", "https://www.servicesaustralia.gov.au/mobility-allowance"),
    "hm": ("What are home modifications (NDIS)", "https://ndis.gov.au/participants/home-and-living/modifying-your-home/what-are-home-modifications"),
    "sil": ("What is supported independent living (NDIS)", NDIS + "/participants/home-and-living/types-home-and-living-supports/what-supported-independent-living-sil"),
    "mand": ("Mandatory registration (NDIS Commission)", "https://www.ndiscommission.gov.au/about-us/ndis-commission-reform-hub/mandatory-registration"),
    "ther": ("What are therapy supports (NDIS)", "https://ndis.gov.au/participants/using-your-funding/other-types-support/what-are-therapy-supports"),
    "health": ("The Australian health system", "https://www.health.gov.au/topics/about-the-department/australian-health-system"),
    "elig": ("NDIS eligibility requirements", "https://ndis.gov.au/applying/eligibility-requirements/what-are-ndis-eligibility-requirements"),
    "roles": ("Roles and responsibilities (Disability Gateway)", "https://www.disabilitygateway.gov.au/ads/roles-responsibilities"),
}
CATS = {"home": "Home & living", "daily": "Daily support", "community": "Community", "skills": "Skills & work", "therapy": "Therapy"}
OLD_IDS = ["accommodation-tenancy", "assist-access-maintain-employ", "assist-life-stage-transition", "assist-personal-activities",
           "assist-travel-transport", "home-modification", "daily-tasks-shared-living", "innov-community-participation",
           "development-life-skills", "household-tasks", "participate-community", "therapeutic-supports", "group-centre-activities"]

# h1 = (plain part, emphasised part). vs = (this label, this text, other label, other text, other code or None).
SERVICES = [
 dict(code="0101", slug="ndis-accommodation-tenancy-assistance", short="Accommodation & Tenancy", cat="home",
  official="Accommodation/tenancy assistance", h1=("NDIS Accommodation and", "Tenancy Assistance"),
  title="NDIS Accommodation & Tenancy Assistance", kw="NDIS accommodation assistance",
  desc="Get practical disability-related help to find, apply for and maintain suitable housing through NDIS accommodation and tenancy assistance.",
  intro="Accommodation and tenancy assistance is disability-related support that can help you find, apply for and maintain a suitable place to live. NDIS funding may cover practical support such as preparing rental applications or building tenancy skills, but it does not generally pay your rent, rental bond or ordinary household expenses.",
  why=("How accommodation and tenancy support can help", "Finding and keeping a home can involve applications, paperwork, inspections, communication with housing providers and learning how to manage tenancy responsibilities. Support can be tailored to the disability-related barriers you experience and the goals in your NDIS plan."),
  who="This support may suit an NDIS participant who wants to move from the family home, is having difficulty maintaining a tenancy because of disability-related barriers, needs support understanding housing choices, or wants to strengthen independent-living skills.",
  items=["Understanding your housing options", "Preparing rental applications", "Developing tenancy and household-management skills", "Preparing for rental inspections", "Communicating with landlords, agents or housing organisations", "Exploring accessible housing options", "Planning a move within the scope of your funding"],
  vs=("Accommodation & tenancy assistance", "Helps you navigate housing and tenancy matters, such as applications, inspections and tenancy skills.", "State and territory housing programs", "Public and social housing, bond loans and rental assistance are run separately by state and territory governments.", None),
  vs_h="NDIS support and government housing programs",
  fund="Your NDIS plan must contain suitable funding and the support must meet current NDIS funding rules. Rent, bonds and ordinary living costs are generally not NDIS supports. State or territory housing programs may separately help with social housing or rental assistance.",
  yes=["Disability-related help finding and applying for housing", "Building tenancy and household-management skills", "Support communicating with housing providers"],
  no=["Rent and rental bond", "Ordinary household bills and living costs", "A guaranteed property or funding approval"],
  faqs=[("Does the NDIS pay my rent?", "Generally, no. Rent and other ordinary living costs remain your responsibility. State or territory programs may offer rental assistance or social housing."),
        ("Can this help me apply for social housing?", "It may help with disability-related barriers to applying, such as preparing documents. The housing itself is managed by state or territory programs."),
        ("Can you guarantee housing?", "No. No provider should guarantee a property or NDIS funding approval.")],
  cta="Talk with our team about your housing goals and the accommodation or tenancy supports included in your plan.",
  related=["0111", "0106", "0117", "0120"], src=["supports", "rental", "roles"]),

 dict(code="0102", slug="ndis-employment-education-support", short="Employment & Education", cat="skills",
  official="Assistance to access and maintain employment or higher education", h1=("NDIS Employment and", "Education Support"),
  title="NDIS Employment & Education Support", kw="NDIS employment support",
  desc="Build work and study skills with disability-related employment and education support tailored to your goals, abilities and NDIS plan.",
  intro="NDIS employment and education support can help eligible participants overcome disability-related barriers to preparing for work, finding employment, maintaining a job or participating in further education. NDIS employment support is distinct from the Australian Government's Inclusive Employment Australia program.",
  why=("Support built around your work or study goals", "Your goals may involve entering the workforce for the first time, building confidence after a long break, learning workplace routines, developing communication skills or participating more independently in further education."),
  who="This support may suit school leavers, people returning to work, people who want to keep a current job, and students whose disability creates barriers to study.",
  items=["Work-readiness skills", "Understanding workplace expectations", "Job-related capacity building", "Support to learn work tasks", "Disability-related workplace assistance", "Travel skills connected with employment", "Moving from school to work", "Employment-related assessments by qualified professionals"],
  vs=("NDIS employment support", "Addresses disability-related needs connected with work or study, where it meets NDIS funding criteria.", "Inclusive Employment Australia", "A Commonwealth program (which replaced DES on 1 November 2025) helping people with disability, injury or health conditions prepare for, find and keep work.", None),
  vs_h="NDIS support and mainstream employment services",
  fund="What can be funded depends on your NDIS plan, your disability-related support needs and whether the proposed support satisfies current funding criteria. The NDIS does not replace every employment program, and the two systems can sometimes complement one another.",
  yes=["Disability-related work and study capacity building", "Support beyond ordinary employer responsibilities", "School-to-work transition support"],
  no=["Wages or ordinary employer obligations", "Education-provider responsibilities such as standard course support", "Generic job-search services available to everyone"],
  faqs=[("Can the NDIS support me at work?", "It may fund disability-related support beyond ordinary employer responsibilities."),
        ("Is this the same as Inclusive Employment Australia?", "No. They are separate systems that can sometimes complement one another."),
        ("Can support include university or TAFE?", "Disability-related supports associated with higher education may be possible, but ordinary education-provider responsibilities are not automatically shifted to the NDIS.")],
  cta="Discuss your employment or further-education goals and the disability-related support you may need to work towards them.",
  related=["0117", "0106", "0108", "0128"], src=["emp", "iea", "supports"]),

 dict(code="0106", slug="ndis-life-stage-transition-support", short="Life Stage & Transition", cat="skills",
  official="Assistance in coordinating or managing life stages, transitions and supports", h1=("Life Stage and", "Transition Support"),
  title="NDIS Life Stage & Transition Support", kw="NDIS transition support",
  desc="Plan disability-related life changes with practical transition support for moving, leaving school, changing routines and connecting services.",
  intro="Life-stage and transition support helps people with disability plan and manage significant changes in everyday life, such as leaving school, moving home, establishing new routines or connecting with suitable services. It is not the same as specialist support coordination, which is a separate registration group.",
  why=("Make change easier to understand and manage", "Transitions often involve many practical decisions at once. The aim is to break the process into manageable steps, strengthen your ability to make informed choices and connect the people or services involved in your transition."),
  who="This support may suit young people leaving school, people moving into a new home or living arrangement, and anyone facing a major change in routine who wants structured, practical help.",
  items=["Planning a move", "Preparing for a change in living arrangements", "Moving from school into adult life", "Building routines around a new situation", "Identifying mainstream, community or disability supports", "Organising practical transition steps", "Building confidence to manage future changes"],
  vs=("Life stage & transition support", "Practical help planning and managing disability-related changes in everyday life.", "Specialist support coordination", "A separately classified registration group (0132) with its own requirements. Plan management and therapy are also different supports.", None),
  vs_h="What this service is not",
  fund="Funding depends on the supports included in your plan and current NDIS funding criteria. Your NDIA planner determines which NDIS supports are included in your plan.",
  yes=["Disability-related transition planning", "Building routines and confidence through change", "Connecting with relevant supports"],
  no=["Ordinary moving or removal costs", "Housing costs such as rent or bond", "Specialist support coordination (separate group)"],
  faqs=[("Can this help when I move home?", "It may help with disability-related transition planning and routines, but it does not automatically pay ordinary moving or housing expenses."),
        ("Is this support coordination?", "Not necessarily. Specialist support coordination is separately classified."),
        ("Can my family be involved?", "Yes, where you choose and where it supports your goals.")],
  cta="Tell us about the change you are planning and the support you want around you.",
  related=["0101", "0117", "0125", "0120"], src=["groups", "rn"]),

 dict(code="0107", slug="ndis-daily-personal-activities", short="Daily Personal Activities", cat="daily",
  official="Assistance with daily personal activities", h1=("Assistance With", "Daily Personal Activities"),
  title="NDIS Daily Personal Activities Support", kw="NDIS personal care",
  desc="Get respectful, person-centred assistance with daily personal activities such as self-care, routines and everyday tasks where funded in your plan.",
  intro="Daily personal activities support provides disability-related assistance with everyday self-care and personal routines, helping you participate in daily life with greater safety, dignity and choice. Assistance can be hands-on, prompting or supervision, depending on your needs and funded support.",
  why=("Support that follows your routine", "Personal support should start with the way you prefer to do things. Assistance can be hands-on, prompting or supervision depending on your needs, abilities and funded support."),
  who="This support may suit people who need disability-related help with self-care tasks at home or in the community and want that help delivered around their own preferences and routines.",
  items=["Showering, dressing and grooming", "Toileting assistance", "Support with eating and drinking where appropriate", "Morning and evening routines", "Transfers and mobility assistance within the worker's authorised scope", "Building participation in your own self-care"],
  vs=("Daily personal activities", "Disability support with self-care and personal routines.", "Clinical treatment and therapy", "Medical, nursing and allied-health treatment have separate purposes and professional requirements; the health system remains responsible for health treatment.", "0128"),
  vs_h="Personal support is not clinical treatment",
  fund="Your NDIS plan and individual support needs determine what assistance can be funded. Services involving higher-risk or high-intensity supports can involve additional regulatory, competency and provider requirements.",
  yes=["Disability-related personal care and self-care support", "Prompting or supervision for routines", "Support to build independence in self-care"],
  no=["Medical or nursing treatment (health system)", "General household cleaning (see household tasks)", "Ordinary personal purchases"],
  faqs=[("Can I choose how my personal support is delivered?", "Yes. Choice and control are core NDIS principles, subject to safety and lawful practice."),
        ("Is cleaning included?", "General household tasks are better addressed under household-task supports."),
        ("Is personal care the same as therapy?", "No. Therapy is delivered by qualified allied-health professionals and has a different purpose.")],
  cta="Talk with us about the personal routines you want support with and how you prefer that support to be provided.",
  related=["0120", "0115", "0128", "0117"], src=["supports", "health"]),

 dict(code="0108", slug="ndis-travel-transport-assistance", short="Travel & Transport", cat="daily",
  official="Assistance with travel/transport arrangements", h1=("NDIS Travel and", "Transport Assistance"),
  title="NDIS Travel & Transport Assistance", kw="NDIS transport assistance",
  desc="Build confidence getting where you need to go with disability-related travel, transport assistance and transport skill development.",
  intro="Travel and transport assistance can help eligible participants overcome disability-related barriers to getting to work, appointments, community activities and other destinations connected with their goals. For many people the long-term aim is travelling more independently.",
  why=("More confidence getting around", "Transport support can involve more than a ride. For some people, the long-term goal is developing the confidence and practical skills to use public transport or navigate familiar journeys more independently."),
  who="This support may suit people whose disability makes travel difficult and who need to reach work, study, appointments or community activities connected with their plan goals.",
  items=["Planning routes", "Supported travel", "Learning to use buses, trains or other public transport", "Getting to community activities or appointments", "Building safety and confidence during journeys"],
  vs=("NDIS travel & transport assistance", "Disability-related transport support and travel skills connected with your goals.", "Other government transport help", "State and territory public-transport and subsidy schemes, and Services Australia's Mobility Allowance for eligible people travelling for work, study or job seeking.", None),
  vs_h="Other transport systems may also apply",
  fund="Funding arrangements differ by participant and support type. Confirm the relevant support with your NDIS plan and the current pricing and support catalogue before booking.",
  yes=["Disability-related transport linked to your plan goals", "Travel training and journey planning", "Supported travel to activities"],
  no=["Every trip you take", "Ordinary fares where no disability-related need exists", "Activity costs at your destination"],
  faqs=[("Does NDIS transport funding pay for every trip?", "No. Funding depends on your plan and the purpose and type of support."),
        ("Can I learn to use public transport?", "Disability-related travel skill development may be appropriate."),
        ("Is transport to a group activity automatically free?", "No. Transport charges and activity costs should be explained separately.")],
  cta="Tell us where you want to go and what currently makes travel difficult.",
  related=["0125", "0102", "0117", "0136"], src=["mob", "supports"]),

 dict(code="0111", slug="ndis-home-modifications", short="Home Modifications", cat="home",
  official="Home modifications", h1=("NDIS Home", "Modifications"),
  title="NDIS Home Modifications & Accessibility", kw="NDIS home modifications",
  desc="Explore disability-related home modifications that can improve safety, access and independence, from minor changes to complex modifications.",
  intro="Home modifications are custom changes that improve disability-related access, safety or usability in a participant's home. They may range from straightforward changes such as lever handles or simple ramps to complex structural modifications that need assessment, design and approvals.",
  why=("Making your home work better for you", "A home modification should solve an identified disability-related access or safety problem rather than simply renovate or upgrade a property."),
  who="This support may suit people whose home creates disability-related barriers to entering, moving around, bathing or completing daily activities safely.",
  items=["Accessible entrances", "Ramps", "Bathroom accessibility changes", "Door and handle changes", "Non-slip surfaces", "Structural access solutions", "Lifts or other complex works where approved"],
  vs=("Home modifications", "Physical changes to the property, such as ramps, bathroom alterations or access changes.", "Household tasks", "Ongoing assistance with activities such as cleaning and laundry. No change is made to the building.", "0120"),
  vs_h="Assessment, design and building are different roles",
  vs_note="An appropriate home-modification assessor (often an occupational therapist) may need to identify the functional need. Complex projects can involve a construction practitioner and an independent project manager, and builders and tradespeople must be appropriately qualified for the work.",
  fund="The NDIS can fund qualifying minor or complex modifications. Owner consent is required where the participant does not own the property, and assessments, qualified trades and building approvals can be required.",
  yes=["Disability-specific access and safety changes", "Assessment and design for complex works", "Minor modifications such as rails or lever handles"],
  no=["Routine repairs and ordinary maintenance", "Cosmetic upgrades or swimming pools", "Changes unrelated to disability needs"],
  faqs=[("Is a home modification the same as household tasks?", "No. A home modification changes the physical property; household tasks are ongoing assistance with activities such as cleaning."),
        ("Can I modify a rental property?", "Only where the owner agrees and applicable requirements are met."),
        ("Does every modification require NDIS approval?", "Requirements depend on the support, its cost and its complexity.")],
  cta="Discuss the access or safety problem you need your home to solve.",
  related=["0128", "0120", "0107", "0101"], src=["hm", "supports"], extra='<p>Planning a build? Read our <a href="accessible-construction.html">accessible construction guide</a>.</p>'),

 dict(code="0115", slug="ndis-shared-living-daily-support", short="Shared Living Daily Support", cat="home",
  official="Assistance with daily life tasks in a group or shared living arrangement", h1=("Daily Living Support in", "Shared Arrangements"),
  title="NDIS Shared Living Daily Support", kw="shared living disability support",
  desc="Receive disability-related daily living assistance in a group or shared arrangement, tailored to your routines, choices and support needs.",
  intro="This service provides disability-related assistance with everyday tasks when support is delivered in a group or shared-living arrangement. It should not be marketed as Supported Independent Living simply because it is delivered in shared housing: since 1 July 2026, SIL has its own registration group, 0138.",
  why=("Everyday assistance in a shared environment", "Support can be structured around individual routines while recognising that some assistance may be shared with other people living or participating in the same arrangement."),
  who="This support may suit people living in, or considering, a group or shared arrangement who need disability-related help with everyday tasks.",
  items=["Personal routines", "Meal preparation", "Household routines", "Organising the day", "Skill building", "Shared activities", "Participating in everyday life"],
  vs=("0115 shared-living daily support", "Daily-life assistance delivered in a group or shared-living context.", "0138 Supported Independent Living (SIL)", "Since 1 July 2026 SIL has its own mandatory registration group. SIL is support-worker assistance in the home, often for people requiring substantial daily support.", None),
  vs_h="Important: 0115 is not the new SIL registration group",
  fund="The exact supports and shared-support arrangements must align with the participant's plan and current NDIS requirements, including assessed need and the living arrangement.",
  yes=["Disability-related help with daily tasks in shared settings", "Shared or individual support, depending on assessed need", "Skill building within daily routines"],
  no=["Rent, board or household bills", "The housing itself, such as rent or purchase costs", "SIL, unless separately registered under 0138"],
  faqs=[("Does this include the housing?", "No. This service is about daily support; rent and housing costs are arranged separately."),
        ("Is this automatically SIL?", "No. SIL is now regulated separately under registration group 0138."),
        ("Can support be shared?", "Some arrangements involve shared support, depending on assessed need, plan funding and the living arrangement.")],
  cta="Talk with us about your daily living needs and the type of shared arrangement you are considering.",
  related=["0107", "0120", "0101", "0117"], src=["mand", "sil", "groups"]),

 dict(code="0116", slug="ndis-innovative-community-participation", short="Innovative Community Participation", cat="community",
  official="Innovative community participation", h1=("Innovative Community", "Participation"),
  title="NDIS Innovative Community Participation", kw="innovative community participation NDIS",
  desc="Explore flexible community participation support designed to build confidence, connection, independence and meaningful community involvement.",
  intro="Innovative community participation focuses on flexible, person-centred ways to build confidence, skills and meaningful involvement in community life. Rather than starting with a fixed activity list, support begins with your interests, goals and the barriers that make participation difficult.",
  why=("Participation based on what matters to you", "Rather than starting with a fixed activity list, this type of support should begin with your interests, goals and the barriers that make participation difficult."),
  who="People who want to broaden their community connections, build social confidence, explore volunteering or develop practical participation skills may benefit where the support aligns with their plan.",
  items=["Trying new community activities", "Developing social confidence", "Volunteering", "Communication and teamwork skills in real settings", "Finding inclusive community groups", "Accessing local opportunities independently", "A tailored approach around a specific goal"],
  vs=("Innovative community participation", "Individualised, community-based capacity building designed around your goal.", "Group and centre-based activities", "Organised programs that begin from a venue or timetable. Many people use both.", "0136"),
  vs_h="Is this just a day program?",
  fund="Funding must align with an eligible NDIS support and your individual plan. NDIS funding may pay for eligible disability support, but ordinary costs are not automatically NDIS supports.",
  yes=["Disability support to take part in the community", "Capacity building for confidence and independence", "Flexible, goal-based participation planning"],
  no=["Event tickets and entry fees", "Meals and holidays", "Everyday recreational expenses"],
  faqs=[("Is this just a day program?", "No. It can involve individualised community-based capacity building rather than a fixed centre program."),
        ("Can I choose activities?", "Yes. Your interests and goals should guide support planning."),
        ("Does the NDIS pay entry fees?", "Ordinary entry and recreation costs are generally not automatically funded.")],
  cta="Tell us what you would like to do, learn or become more confident doing in your community.",
  related=["0125", "0117", "0108", "0136"], src=["rn", "groups"]),

 dict(code="0117", slug="ndis-life-skills-development", short="Life Skills Development", cat="skills",
  official="Development of daily living and life skills", h1=("NDIS Life Skills", "Development"),
  title="NDIS Life Skills Development", kw="NDIS life skills",
  desc="Build practical everyday skills for greater independence, including cooking, budgeting, routines, transport skills and community living.",
  intro="Life-skills support helps you learn and practise practical skills for everyday living so you can increase independence, confidence and participation over time. Good capacity-building support works alongside you, at your pace, rather than simply completing tasks for you.",
  why=("Learn by doing", "Good capacity-building support does not simply complete tasks for you. It works alongside you to practise skills in real situations at a pace that suits you."),
  who="This support may suit people preparing to live more independently, young adults building everyday skills, and anyone wanting to rely less on others for daily tasks.",
  items=["Meal planning and cooking", "Shopping", "Budgeting and money routines", "Household organisation", "Personal routines", "Communication", "Using public transport", "Planning appointments", "Time management and decision-making"],
  vs=("Life-skills development", "Learning and building capacity, so you can do more yourself over time.", "Household-task assistance", "Help completing disability-related household activities you cannot reasonably complete yourself.", "0120"),
  vs_h="Life-skills training and household assistance are different",
  fund="Capacity-building supports are intended to develop independence and must relate to the participant's disability, goals and NDIS plan.",
  yes=["Training and practice for everyday skills", "Travel and money-skills development", "Support tied to independence goals"],
  no=["Groceries and ordinary household purchases", "Course fees unrelated to disability", "Therapy (delivered by qualified allied-health professionals)"],
  faqs=[("Can someone teach me to cook?", "Cooking skills may form part of disability-related daily-living capacity building."),
        ("Can support include public transport training?", "It may, where appropriate to your goals."),
        ("Is this therapy?", "Not necessarily. Therapy is delivered by qualified allied-health professionals and has separate requirements.")],
  cta="Choose the everyday skills you would most like to build and discuss a practical approach with our team.",
  related=["0120", "0108", "0125", "0102"], src=["cb", "supports"]),

 dict(code="0120", slug="ndis-household-tasks", short="Household Tasks", cat="daily",
  official="Household tasks", h1=("NDIS Household", "Tasks Assistance"),
  title="NDIS Household Tasks & Home Support", kw="NDIS household tasks",
  desc="Get disability-related assistance with household tasks such as cleaning, laundry and everyday home routines where supported by your NDIS plan.",
  intro="Household-task support provides disability-related assistance with everyday activities needed to keep a home safe, clean and functional where disability makes those tasks difficult to complete independently. It focuses on tasks linked to your plan rather than replacing ordinary household expenditure.",
  why=("Practical help around your home", "Support should focus on tasks connected with the disability-related assistance identified in your plan rather than replacing ordinary household expenditure."),
  who="This support may suit people who cannot complete some household tasks independently because of disability, at home or in their own tenancy.",
  items=["Cleaning", "Laundry", "Changing linen", "Basic household organisation", "Meal-related household tasks", "Other approved everyday tasks linked to support needs"],
  vs=("Household tasks", "Recurring activities such as cleaning and laundry.", "Home modifications", "Physical changes to the building such as ramps, bathroom alterations or access changes.", "0111"),
  vs_h="Household tasks are not home modifications",
  fund="NDIS funding does not generally cover ordinary household purchases or general day-to-day living expenses simply because the participant has disability. Funding must relate to disability and be in line with the participant's plan.",
  yes=["Disability-related help with cleaning and laundry", "Assistance with household routines", "Tasks linked to your assessed support needs"],
  no=["Cleaning products and household consumables", "General day-to-day living expenses", "Building work or repairs"],
  faqs=[("Can household support include cleaning?", "It may, where disability-related assistance with cleaning is included in appropriate funding."),
        ("Will the NDIS pay for cleaning products?", "Ordinary household consumables are not automatically funded."),
        ("Can a support worker teach me household skills instead?", "Where the goal is skill development, life-skills support may be more appropriate.")],
  cta="Tell us which household tasks are difficult because of your disability and what level of assistance you want.",
  related=["0117", "0107", "0111", "0115"], src=["supports", "rn"]),

 dict(code="0125", slug="ndis-social-community-participation", short="Social & Community Participation", cat="community",
  official="Participation in community, social and civic activities", h1=("Social and Community", "Participation"),
  title="NDIS Social & Community Participation", kw="NDIS community participation",
  desc="Take part in social, community and civic life with personalised disability support shaped around your interests, choices and participation goals.",
  intro="Social and community participation support helps you take part in activities, relationships and community life when disability-related assistance is needed. Support can be one-to-one or group-based, and it should reflect your preferences and goals within your funding.",
  why=("Participate in ways that are meaningful to you", "Community participation does not need to look the same for everyone. You may want support to pursue a hobby, attend an event, meet people, volunteer, visit community facilities or become more confident doing everyday activities outside home."),
  who="This support may suit anyone whose disability makes it harder to take part in social, recreational, cultural or civic life without assistance.",
  items=["One-to-one community access", "Attending clubs, groups or classes", "Participating in recreation", "Volunteering", "Civic or cultural activities", "Developing social confidence", "Accessing local opportunities more independently"],
  vs=("Core support", "Provides the practical assistance you need to participate.", "Capacity-building support", "Focuses on increasing your skills and independence. NDIS plans may fund participation through different budgets depending on the purpose.", "0116"),
  vs_h="Core and capacity-building approaches",
  fund="Core and/or capacity-building funding may assist with participation. The disability support may be funded while ordinary personal costs remain your responsibility.",
  yes=["Support worker assistance to participate", "Capacity building for social confidence", "One-to-one or group participation support"],
  no=["Food and admission fees", "Holiday expenses", "Tickets and personal costs"],
  faqs=[("Can I choose the activities?", "Yes. Participation should reflect your preferences and goals within your funding."),
        ("Can support be one-to-one?", "Depending on your plan and needs, participation support can be individual or group-based."),
        ("Is transport included?", "Transport arrangements may be separately funded or charged and should be clarified beforehand.")],
  cta="Tell us what being more connected to your community would look like for you.",
  related=["0116", "0136", "0108", "0117"], src=["cb", "rn"]),

 dict(code="0128", slug="ndis-therapeutic-supports", short="Therapeutic Supports", cat="therapy",
  official="Therapeutic supports", h1=("NDIS Therapeutic", "Supports"),
  title="NDIS Therapeutic Supports", kw="NDIS therapeutic supports",
  desc="Access evidence-based therapeutic supports focused on functional capacity, everyday skills, independence and disability-related goals.",
  intro="NDIS therapeutic supports are evidence-based allied-health services designed to improve or maintain functional capacity, everyday skills and independence related to disability. They must be delivered by appropriately qualified professionals and are not the same as general support work or mainstream medical treatment.",
  why=("Therapy focused on everyday function", "Depending on assessed needs and available professionals, NDIS therapy can involve disciplines such as occupational therapy, physiotherapy, speech pathology, psychology, social work, developmental education, counselling and other recognised therapeutic supports."),
  who="The NDIS states that therapeutic supports must be provided by appropriately qualified allied-health professionals who are registered with AHPRA where relevant, or accredited through the appropriate professional body for self-regulated professions.",
  who_h="Who can provide NDIS therapy",
  items=["Communication", "Mobility and movement", "Self-care", "Social interaction", "Decision-making and psychosocial functioning", "Community living", "Functional assessments", "Assistive-technology recommendations", "Maintaining existing functional ability"],
  items_h="Therapy may support",
  vs=("NDIS therapeutic supports", "Disability-related functional supports that meet NDIS funding criteria.", "Health treatment", "Diagnosis and treatment that primarily belong to the health system (hospitals, GPs, Medicare-funded services) remain mainstream responsibilities.", None),
  vs_h="Therapy versus health treatment",
  fund="The NDIS only funds therapies that meet its funding criteria and are eligible supports. Treatment that is primarily the responsibility of the health system remains mainstream.",
  yes=["Allied-health therapy for functional capacity", "Functional and home-modification assessments", "Assistive-technology recommendations"],
  no=["Medical diagnosis and treatment", "Therapy without evidence or NDIS eligibility", "Therapy delivered by unqualified workers"],
  faqs=[("Is every therapy funded by the NDIS?", "No. It must meet NDIS funding criteria and be an eligible support."),
        ("Can a disability support worker deliver therapy?", "Therapy requires appropriately qualified professionals. Support workers may assist with activities within their lawful role but should not be represented as therapists."),
        ("Can therapy include a home-modification assessment?", "Occupational therapy may assess functional needs and recommend modifications, while construction remains a separate role.")],
  cta="Ask about the therapy discipline relevant to your goals and whether it is available in your area.",
  related=["0111", "0117", "0102", "0107"], src=["ther", "health"]),

 dict(code="0136", slug="ndis-group-centre-activities", short="Group & Centre Activities", cat="community",
  official="Group and centre based activities", h1=("NDIS Group and", "Centre-Based Activities"),
  title="NDIS Group & Centre-Based Activities", kw="NDIS group activities",
  desc="Join accessible group and centre-based disability activities designed around connection, skill building, interests and individual NDIS goals.",
  intro="Group and centre-based activities provide supported opportunities to learn, socialise, pursue interests and participate with other people in an organised setting. A good program connects activities to each participant's interests and funded goals rather than simply following a timetable.",
  why=("Activities with a purpose", "A good group program should not be defined only by a timetable. Activities should connect to participants' interests and funded goals, with opportunities to make choices and build skills."),
  who="This support may suit people who enjoy learning and socialising with others in a structured, accessible setting.",
  items=["Creative programs", "Cooking", "Music", "Recreation", "Technology", "Fitness or movement within appropriate scopes", "Social groups", "Everyday life-skills practice", "Community outings linked to the program"],
  items_h="Activities may include",
  vs=("Group & centre-based activities", "Begin from an organised program or venue.", "Community participation support", "May occur one-to-one or directly in mainstream community settings. A participant may use both when their plan and goals support them.", "0125"),
  vs_h="Group activities versus community participation",
  fund="Funding depends on the participant's plan and applicable support items. NDIS funding can pay for eligible disability support, but personal purchases and ordinary activity costs may remain the participant's responsibility.",
  yes=["Disability support within a group program", "Skill building in a centre setting", "Program-linked community outings"],
  no=["Meals and personal purchases", "Event tickets", "Other ordinary activity costs"],
  faqs=[("Do I have to attend a full day?", "Availability and session structures depend on the program and should be stated clearly rather than assumed."),
        ("Can group activities include community outings?", "They can, where this forms part of an appropriate program and funding arrangement."),
        ("Is transport included?", "Transport should be clarified separately before enrolment.")],
  cta="Ask about current group activities, accessibility, support ratios and how a program could connect with your goals.",
  related=["0125", "0116", "0117", "0108"], src=["rn", "groups"]),
]
BY = {s["code"]: s for s in SERVICES}

FONTS = '<link href="https://fonts.googleapis.com" rel="preconnect" /><link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect" /><link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&amp;family=Manrope:wght@400;600;700;800&amp;family=Playfair+Display:ital,wght@1,500;1,600&amp;display=swap" rel="stylesheet" />'
HEADER = '''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<header class="header"><div class="nav shell"><a aria-label="Australia Home Solution home" class="brand" href="{p}index.html"><img alt="Australia Home Solution logo" decoding="async" height="140" src="{p}assets/logo.png" width="140" /><span>Australia Home<br />Solution</span></a><button aria-controls="links" aria-expanded="false" class="menu">Menu ☰</button>
<nav aria-label="Main navigation" id="links"><a href="{p}index.html">Home</a><a href="{p}about.html"{c_about}>About</a><div class="services-nav"><a href="{p}services/index.html"{c_services}>Services</a></div><a href="{p}accessible-homes.html"{c_homes}>Our homes</a><a href="{p}contact.html#faq">FAQs</a><a class="btn" href="{p}contact.html"{c_contact}>Enquire now ↗</a></nav></div></header>'''


def header(p, cur):
    d = {"c_" + k: (' aria-current="page"' if k == cur else "") for k in ("about", "services", "homes", "contact")}
    return HEADER.format(p=p, **d)
FOOTER = '''<footer class="dark"><div class="shell foot"><a class="brand" href="{p}index.html"><img alt="Australia Home Solution logo" decoding="async" height="140" loading="lazy" src="{p}assets/logo.png" width="140" /><span>Australia Home Solution</span></a>
<div><a href="{p}services/index.html">Services</a><a href="{p}accessible-homes.html">Our homes</a><a href="{p}contact.html">Enquiries</a><a href="{p}services/accessible-construction.html">Construction guide</a><a href="{p}privacy.html">Privacy</a><a href="{p}accessibility.html">Accessibility</a></div><small>© <span id="year">2026</span> Australia Home Solution.</small></div></footer>'''
ORG = {"@type": "Organization", "@id": "#organisation", "name": "Australia Home Solution", "logo": "assets/logo.png"}


def head(title, desc, graph, p="../"):
    t, d = esc(title), esc(desc)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8" /><meta content="width=device-width,initial-scale=1" name="viewport" />
<title>{t}</title><meta content="{d}" name="description" /><meta content="#07594c" name="theme-color" /><link href="{p}assets/logo.png" rel="icon" />
{FONTS}<link href="{p}style.css" rel="stylesheet" /><script defer="" src="{p}app.js"></script>
<meta content="index, follow, max-image-preview:large" name="robots" /><meta content="article" property="og:type" /><meta content="en_AU" property="og:locale" /><meta content="Australia Home Solution" property="og:site_name" />
<meta content="{t}" property="og:title" /><meta content="{d}" property="og:description" /><meta content="summary_large_image" name="twitter:card" /><meta content="{t}" name="twitter:title" /><meta content="{d}" name="twitter:description" />
<script type="application/ld+json">{ld}</script></head>'''


def page(s):
    url = s["slug"] + ".html"
    title = f'{s["title"]} | Australia Home Solution'
    if len(title) > 60:  # keep under Google's ~60-character display limit
        title = s["title"]
    graph = [ORG,
        {"@type": "WebPage", "@id": "#webpage", "name": s["title"], "description": s["desc"], "dateModified": REVIEWED_ISO, "inLanguage": "en-AU",
         "about": {"@id": "#service"}, "publisher": {"@id": "#organisation"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".answer"]}},
        {"@type": "Service", "@id": "#service", "name": s["h1"][0] + " " + s["h1"][1], "alternateName": f'NDIS registration group {s["code"]}: {s["official"]}',
         "serviceType": s["kw"], "description": s["intro"], "provider": {"@id": "#organisation"}, "audience": {"@type": "Audience", "audienceType": "NDIS participants, families, support coordinators"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "index.html"},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": "services/index.html"},
            {"@type": "ListItem", "position": 3, "name": s["short"], "item": "services/" + url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]]}]
    tiles = "".join(f'<li style="--i:{i}"><span>{i + 1:02d}</span>{esc(t)}</li>' for i, t in enumerate(s["items"]))
    a_lab, a_txt, b_lab, b_txt, b_code = s["vs"]
    b_link = f'<a class="textlink" href="{BY[b_code]["slug"]}.html">Explore {esc(BY[b_code]["short"])} →</a>' if b_code else ""
    vs_note = f'<p>{esc(s["vs_note"])}</p>' if s.get("vs_note") else ""
    yes = "".join(f"<li>{esc(x)}</li>" for x in s["yes"])
    no = "".join(f"<li>{esc(x)}</li>" for x in s["no"])
    faqs = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in s["faqs"])
    rel = "".join(f'<a class="rel-card" data-tilt="" href="{BY[c]["slug"]}.html"><span class="number">{c} / {esc(CATS[BY[c]["cat"]])}</span><h3>{esc(BY[c]["short"])}</h3><p>{esc(BY[c]["desc"])}</p><b aria-hidden="true">↗</b></a>' for c in s["related"])
    srcs = "".join(f'<li><a href="{SRC[k][1]}" rel="noopener" target="_blank">{esc(SRC[k][0])}</a></li>' for k in s["src"] + ["elig"])
    words = s["official"].split()
    face_label = esc(" ".join(words[:3]) + ("…" if len(words) > 3 else ""))
    v = SERVICES.index(s) % 4
    cat = esc(CATS[s["cat"]])
    visual = [f'<div class="cube"><b class="f1">{s["code"]}</b><b class="f2">NDIS</b><b class="f3">{face_label}</b><b class="f4">{cat}</b><b class="f5"></b><b class="f6"></b></div><div class="cube-shadow"></div>',
        f'<div class="stack"><b style="--z:0">{cat}</b><b style="--z:1">NDIS</b><b style="--z:2">{s["code"]}</b></div>',
        f'<div class="orbit"><b>{s["code"]}</b><i style="--o:-30px;--t:14s;--ry:0deg"></i><i style="--o:-62px;--t:22s;--ry:24deg"></i><i style="--o:-10px;--t:9s;--ry:-30deg"></i></div>',
        f'<div class="flip"><div><b><strong>{s["code"]}</strong>NDIS registration group</b><b class="back"><strong>{cat}</strong>{face_label}</b></div></div>'][v]
    bal = '<div class="balance reveal"><div class="beam"><i></i></div>' if v in (0, 2) else '<div class="balance split reveal">'
    sec = {
     "overview": f'''<section id="overview" class="reveal"><h2>{esc(s["why"][0])}</h2><p>{esc(s["why"][1])}</p>
   <div class="who"><h3>{esc(s.get("who_h", "Who may benefit"))}</h3><p>{esc(s["who"])}</p></div></section>''',
     "includes": f'''<section id="includes"><h2 class="reveal">{esc(s.get("items_h", "Support may include"))}</h2><ol class="tiles reveal">{tiles}</ol>
   <p class="fine">Inclusion depends on your NDIS plan, assessed need and current funding rules.</p></section>''',
     "difference": f'''<section id="difference" class="reveal"><h2>{esc(s["vs_h"])}</h2>
   <div class="vs"><div class="vs-card a"><small>This service</small><h3>{esc(a_lab)}</h3><p>{esc(a_txt)}</p></div><span class="vs-badge">vs</span>
   <div class="vs-card b"><small>Not the same as</small><h3>{esc(b_lab)}</h3><p>{esc(b_txt)}</p>{b_link}</div></div>{vs_note}{s.get("extra", "")}</section>''',
     "funding": f'''<section id="funding"><h2 class="reveal">Access and funding</h2><p class="reveal">{esc(s["fund"])}</p>
   {bal}
    <div class="pan yes"><h3>NDIS may fund</h3><ul>{yes}</ul></div><div class="pan no"><h3>Usually not funded</h3><ul>{no}</ul></div></div></section>''',
     "start": '''<section id="start" class="reveal"><h2>How to get started</h2><ol class="path">
   <li><b>1</b><h3>Check your plan</h3><p>Look for funding that matches this support, or ask your support coordinator or plan manager.</p></li>
   <li><b>2</b><h3>Contact us</h3><p>Share your goals and what makes this area of life difficult. Avoid sending sensitive health details online.</p></li>
   <li><b>3</b><h3>Agree the details</h3><p>Discuss what support involves, how it is delivered and any costs not covered by the NDIS.</p></li>
   <li><b>4</b><h3>Review together</h3><p>Check regularly that the support still matches your goals and plan.</p></li></ol></section>'''}
    order = [["overview", "includes", "difference", "funding", "start"], ["overview", "funding", "includes", "start", "difference"],
             ["overview", "difference", "includes", "funding", "start"], ["overview", "start", "includes", "difference", "funding"]][v]
    names = {"overview": "Overview", "includes": "What it may include", "difference": "How it differs", "funding": "Funding", "start": "Getting started"}
    toc = "".join(f'<li><a href="#{k}">{names[k]}</a></li>' for k in order)
    body = "\n  ".join(sec[k] for k in order)
    return head(title, s["desc"], graph) + f'''
<body class="svc-page sv{v}">{header("../", "services")}
<main id="main">
<section class="svc-hero shell">
 <div class="reveal">
  <nav aria-label="Breadcrumb" class="crumbs"><ol><li><a href="../index.html">Home</a></li><li><a href="index.html">Services</a></li><li aria-current="page">{esc(s["short"])}</li></ol></nav>
  <p class="eyebrow">NDIS REGISTRATION GROUP {s["code"]} / {esc(CATS[s["cat"]]).upper()}</p>
  <h1>{esc(s["h1"][0])} <em>{esc(s["h1"][1])}</em></h1>
  <div class="answer"><span class="answer-tag">Quick answer</span><p>{esc(s["intro"])}</p></div>
  <div class="actions"><a class="btn" href="../contact.html">Talk to our team ↗</a><a class="textlink" href="#faqs">Read the FAQs →</a></div>
 </div>
 <div class="cube-stage reveal" aria-hidden="true">{visual}
  <p class="reviewed-badge">Last reviewed<br /><strong>{REVIEWED}</strong></p></div>
</section>
<div class="svc-layout shell">
 <aside class="toc" aria-label="On this page"><p class="eyebrow">ON THIS PAGE</p><ol>
  {toc}<li><a href="#faqs">FAQs</a></li><li><a href="#related">Related services</a></li></ol></aside>
 <article class="svc-body">
  {body}
  <section id="faqs" class="faq reveal"><h2>Frequently asked questions</h2>{faqs}</section>
  <section id="related"><h2 class="reveal">Related services</h2><div class="rel-grid reveal">{rel}</div></section>
  <section class="sources reveal" aria-labelledby="src-h"><h2 id="src-h">Official sources</h2><ul>{srcs}</ul>
   <p class="fine">Last reviewed: <time datetime="{REVIEWED_ISO}">{REVIEWED}</time>. Official registration-group name: {esc(s["official"])} ({s["code"]}). This page is general information, not advice; NDIS funding decisions are made by the NDIA and no provider can guarantee approval.</p></section>
 </article>
</div>
<section class="dark svc-cta"><div class="shell reveal"><p class="eyebrow">NEXT STEP</p><h2>{esc(s["cta"])}</h2><a class="btn gold" href="../contact.html">Enquire now ↗</a></div></section>
</main>{FOOTER.format(p="../")}</body></html>
'''


def hub():
    desc = "Explore 14 NDIS support areas, from accommodation and tenancy to therapy and home modifications, with plain-language guides on what the NDIS may and may not fund."
    graph = [ORG, {"@type": "CollectionPage", "@id": "#webpage", "name": "NDIS services", "description": desc, "dateModified": REVIEWED_ISO, "publisher": {"@id": "#organisation"}},
             {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["title"], "url": "services/" + s["slug"] + ".html"} for i, s in enumerate(SERVICES)]},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "index.html"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": "services/index.html"}]}]
    filters = '<button data-filter="all" aria-pressed="true">All 13</button>' + "".join(f'<button data-filter="{k}" aria-pressed="false">{esc(v)}</button>' for k, v in CATS.items())
    cards = "".join(f'<li id="{OLD_IDS[i]}" data-category="{s["cat"]}" class="hub-card" style="--i:{i}"><a href="{s["slug"]}.html" data-tilt=""><span class="code">{s["code"]}</span><small>{esc(CATS[s["cat"]])}</small><h3>{esc(s["h1"][0])} {esc(s["h1"][1])}</h3><p>{esc(s["desc"])}</p><b aria-hidden="true">↗</b></a></li>' for i, s in enumerate(SERVICES))
    return head("NDIS Services Guide | Australia Home Solution", desc, graph) + f'''
<body class="svc-page">{header("../", "services")}
<main id="main">
<section class="svc-hero shell hub-hero"><div class="reveal">
 <nav aria-label="Breadcrumb" class="crumbs"><ol><li><a href="../index.html">Home</a></li><li aria-current="page">Services</li></ol></nav>
 <p class="eyebrow">13 NDIS SUPPORT AREAS / LAST REVIEWED {REVIEWED.upper()}</p>
 <h1>Our <em>services.</em></h1>
 <div class="answer"><span class="answer-tag">Quick answer</span><p>These 13 services are NDIS provider registration groups: classes of support that providers deliver and participants may fund through their NDIS plan. The NDIS does not fund everything in each area, so each guide explains what it may fund, what it usually does not, and how it differs from related supports.</p></div></div>
 <div class="system reveal" aria-label="Who does what in the NDIS">
  <div class="node n1"><b>NDIA</b><span>Decides access, plans and funding</span></div>
  <div class="node n2"><b>NDIS Commission</b><span>Regulates providers and safeguards</span></div>
  <div class="node n3"><b>Providers</b><span>Deliver funded supports</span></div>
  <div class="node n4"><b>Mainstream systems</b><span>Health, housing, transport, education</span></div>
  <div class="core">You</div></div>
</section>
<section class="section shell" id="all-services"><div class="section-head reveal"><h2>Find the right <em>support.</em></h2><p>Filter by area of life. Each page answers the most common questions participants, families and support coordinators ask.</p></div>
 <div class="filters reveal" role="group" aria-label="Filter services">{filters}</div><ul class="hub-grid reveal">{cards}</ul>
 <div class="hub-guide reveal"><h2>How to choose the right <em>support.</em></h2>
 <ol class="tiles"><li style="--i:0"><span>01</span>Start with your goal: what do you want to do more easily or more independently?</li><li style="--i:1"><span>02</span>Check your NDIS plan for funding that matches the type of support, core or capacity building.</li><li style="--i:2"><span>03</span>Read the "how it differs" section on each page so you do not confuse related supports.</li><li style="--i:3"><span>04</span>Ask us about availability, how support is delivered and any costs not covered by the NDIS.</li></ol>
 <p>Each guide begins with a short answer, then explains what support may include, what the NDIS usually does not fund, common questions and links to official NDIS sources. Core supports help with everyday activities, such as personal care, household tasks and community access. Capacity-building supports help you develop skills and independence over time, such as life skills, employment support and therapy. Home modifications change the physical home itself.</p></div>
 <div class="notice reveal"><h2>Shared living and SIL are different</h2><p>Supported Independent Living (SIL) funds support workers who help with daily life in the home. Since 1 July 2026, SIL has its own registration group (0138), separate from shared-living daily support (0115).</p>
 <p>To apply for the NDIS, a person generally must be aged 0–64 at application, meet residency requirements and meet the disability or early-intervention requirements. <a class="textlink" href="{SRC["elig"][1]}" rel="noopener" target="_blank">Check NDIS eligibility ↗</a></p></div>
</section>
</main>{FOOTER.format(p="../")}</body></html>
'''


OUT = ROOT / "services"
OUT.mkdir(exist_ok=True)
for s in SERVICES:
    (OUT / (s["slug"] + ".html")).write_text(page(s), encoding="utf-8")
(OUT / "index.html").write_text(hub(), encoding="utf-8")

# Main pages: reuse homepage sections so content stays in one place (index.html).
from urllib.parse import quote
MAIN = {
 "about": ("AboutPage", "About Us | Australia Home Solution", "Australia Home Solution brings together NDIS supports and accessible building services to create safe, comfortable and accessible homes.",
           ("About", "us."), "We work with individuals, families and support providers to explore housing and construction solutions that support everyday independence.", ["about", "why", "process"]),
 "accessible-homes": ("CollectionPage", "Accessible Living Options | Australia Home Solution", "Explore NDIS home and living supports and accessible construction options, and see how thoughtful design supports everyday independence.",
           ("Our", "homes."), "Explore home and living supports and accessible construction options, and see how each room is designed around everyday living.", ["homes", "experience", "resources"]),
 "contact": ("ContactPage", "Contact & Enquiries | Australia Home Solution", "Enquire about NDIS supports, accessible construction or a participant referral, and find answers to common questions.",
           ("Get in", "touch."), "Whether you are exploring NDIS supports, planning accessible construction or supporting a participant, start with a conversation.", ["referral", "contact", "faq"]),
}
EXTRA = {
 "about": '''<section class="section shell article-page reveal"><h2>Our approach</h2>
<p>Australia Home Solution supports NDIS participants, families and support coordinators with clear information and practical help. We start by listening to each person's goals, routines and the barriers they face at home and in the community, then explain which supports may fit and what the NDIS usually does and does not fund.</p>
<h2>Who we work with</h2><ul><li>NDIS participants exploring daily living, community and skill-building supports.</li><li>Families and carers planning a move, a transition or changes to the home.</li><li>Support coordinators and plan managers looking for clear service information.</li><li>Home owners planning accessible new builds, renovations or modifications.</li></ul>
<h2>What guides our work</h2><p>We use plain language, avoid promising funding outcomes and point to official NDIS sources so people can check information for themselves. Every service page is reviewed regularly against current NDIS guidance.</p>
<p><a class="textlink" href="services/index.html">Explore our 13 NDIS services →</a></p></section>''',
 "accessible-homes": '''<section class="section shell article-page reveal"><h2>What makes a home accessible?</h2>
<p>An accessible home lets people move, rest, cook, bathe and socialise safely and with as much independence as possible. Common features include step-free entries, wider doorways, open circulation space, accessible bathrooms, reachable storage and good lighting.</p>
<h2>Supports that can help at home</h2><ul><li><a href="services/ndis-home-modifications.html">Home modifications</a> for disability-related access and safety changes.</li><li><a href="services/ndis-accommodation-tenancy-assistance.html">Accommodation and tenancy assistance</a> to find and keep a suitable home.</li><li><a href="services/ndis-shared-living-daily-support.html">Shared living daily support</a> for everyday tasks in group arrangements.</li><li><a href="services/ndis-household-tasks.html">Household tasks</a> such as cleaning and laundry.</li></ul>
<h2>Planning a build or renovation</h2><p>Start with how you use each room, measure equipment, and get professional advice before work begins. Our <a href="services/accessible-construction.html">accessible construction guide</a> covers new builds, renovations and a project checklist.</p></section>''',
}
def faq_ld(html):
    qa = [(re.sub(r"<[^>]+>|\\s+", " ", q).strip(), re.sub(r"\\s+", " ", re.sub(r"<[^>]+>", "", a)).strip()) for q, a in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", html, re.S)]
    return [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}] if qa else []


ANCH = {"about": "about.html", "homes": "accessible-homes.html", "contact": "contact.html", "faq": "contact.html#faq", "services": "services/index.html"}
src = (ROOT / "index.html").read_text(encoding="utf-8")
secs = {}
for m in re.finditer(r"<section\b([^>]*)>.*?</section>", src, re.S):
    sid = re.search(r'id="([^"]+)"', m.group(1))
    secs[sid.group(1) if sid else ("referral" if "referral" in m.group(1) else "process")] = m.group(0)
for name, (ptype, title, desc, h1, lead, ids) in MAIN.items():
    body = "\n".join(secs[i] for i in ids) + EXTRA.get(name, "")
    if "contact" not in ids:
        body = re.sub(r'data-interest="([^"]+)"(\s+)href="#contact"', lambda m: f'data-interest="{m.group(1)}"{m.group(2)}href="contact.html?interest={quote(m.group(1))}"', body)
    body = re.sub(r'href="#([\w-]+)"', lambda m: m.group(0) if m.group(1) in ids else f'href="{ANCH.get(m.group(1), "index.html#" + m.group(1))}"', body)
    graph = [ORG, {"@type": ptype, "@id": "#webpage", "name": title.split(" | ")[0], "description": desc, "dateModified": REVIEWED_ISO, "publisher": {"@id": "#organisation"}},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "index.html"}, {"@type": "ListItem", "position": 2, "name": h1[0] + " " + h1[1].rstrip("."), "item": name + ".html"}]}] + faq_ld(body)
    (ROOT / (name + ".html")).write_text(head(title, desc, graph, "") + f'''
<body class="main-page">{header("", name.replace("accessible-", ""))}
<main id="main"><section class="page-hero shell reveal"><div class="hero-bg" aria-hidden="true"><i></i><i></i><i></i></div>
<nav aria-label="Breadcrumb" class="crumbs"><ol><li><a href="index.html">Home</a></li><li aria-current="page">{esc(h1[0])} {esc(h1[1].rstrip("."))}</li></ol></nav>
<h1>{esc(h1[0])} <em>{esc(h1[1])}</em></h1><p class="lead">{esc(lead)}</p></section>
{body}
</main>{FOOTER.format(p="")}</body></html>
''', encoding="utf-8")
print(f"Built {len(SERVICES)} service pages, services/index.html and {', '.join(MAIN)}")
