"""All words on the Giggles website live here.

Facts only from the centre, ACECQA / Starting Blocks and Services Australia.
Never add fees, ratings, staff names or claims the centre has not confirmed.
"""
import os
from PIL import Image

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_logo = Image.open(os.path.join(_ROOT, "assets", "logo", "giggles-logo-360.png"))

BIZ = dict(
    name="Giggles Early Learning Centre",
    url="https://giggleselc.com",
    phone="(02) 6555 2522", tel="+61265552522",
    email="gigglesinfo@giggleselc.com",
    address=dict(street="9 Karlowan Place", locality="Forster", region="NSW", postcode="2428"),
    approval="SE-00007339",
    register="https://www.acecqa.gov.au/resources/national-registers/services/giggles-early-learning-centre-0",
    facebook="https://www.facebook.com/giggleselc",
    desc="Giggles Early Learning Centre is a small, homely childcare centre at 9 Karlowan Place, Forster NSW, with 29 places. Long day care and a preschool program, Monday to Friday 7am to 6pm.",
    review=dict(
        name="Stephanie K.",
        short="We absolutely love the staff. My girl is always happy to go. Makes going back to work so much easier knowing she is happy, well looked after and loved.",
        text="We absolutely love the staff. They are all so friendly and accommodating and my girl is always happy to go.",
    ),
    logo_h360=_logo.size[1],
    # Meta Pixel ID (numbers only). Leave "" until the ad account pixel exists; events still go to dataLayer.
    meta_pixel="",
    areas=["Forster", "Tuncurry", "Green Point", "Hallidays Point", "Pacific Palms", "Nabiac"],
)

PHOTOS = {
    "fort-slides": dict(w=2048, h=1536, alt="Wooden fort with a green slide and a blue slide on soft grass under a shade sail at Giggles", cap="The fort, with three slides and stairs to climb"),
    "fort-climb": dict(w=1536, h=2048, alt="Timber fort with a rock climbing wall, red slide and green slide in the shaded Giggles yard", cap="Climbing wall, bridge and slides"),
    "yard-wide": dict(w=2048, h=1536, alt="The Giggles backyard with a sandpit, colourful stepping stones and a small slide under shade", cap="The big yard, with sandpit and stepping stones"),
    "yard-slide": dict(w=2048, h=1536, alt="Blue slide coming down from the fort onto green grass, with building blocks on a mat nearby", cap="Slides, blocks and sunshine"),
    "sandpit": dict(w=768, h=1024, alt="Sandpit set up with a yellow dump truck, buckets, spades and baking tins", cap="Sandpit set up for big digging projects"),
    "home-corner": dict(w=1536, h=2048, alt="Outdoor home corner with a wooden play kitchen, fridge and a table set with play food", cap="Home corner, with a kitchen and a table set for friends"),
    "nature-table": dict(w=1080, h=1440, alt="Nature table with toy bugs, dried flowers, wooden trays and a picture book called Slow Down and Be Here Now", cap="Nature table with bugs, flowers and books"),
    "sensory-tub": dict(w=2048, h=1536, alt="Sensory tub filled with small diggers on a low table, with smiling flower cushions beside it", cap="Sensory tub with mini diggers"),
    "reading-tent": dict(w=946, h=820, alt="Cosy cream reading tent with cushions, soft toys and picture books inside", cap="The reading tent, a quiet spot for stories"),
    "bubbles": dict(w=768, h=1024, alt="Smiling toddler blowing bubbles in the Giggles yard", cap="Bubbles in the yard"),
    "sorting": dict(w=2048, h=1536, alt="Two children using tongs to sort colourful pom poms onto plates at a low table", cap="Colour sorting with tongs, great for little hands"),
}

NAV_CARE = [
    ("long-day-care", "Long day care", "Full days, 7am to 6pm", "sun", "purple"),
    ("preschool-program", "Preschool program", "Getting ready for big school", "backpack", "orange"),
]

HOME = dict(
    h1="Childcare in Forster, full of <mark>giggles.</mark>",
    sub="A small early learning centre and preschool near Forster Shopping Village. Just 29 places, so your little one is known, safe and loved by name.",
    cta_note="Free 30 minute visit. No obligation.",
    day_h="A day at Giggles.",
    day_p="A gentle, happy rhythm, so little ones always know what comes next.",
    day=[
        ("reading-tent", "k1", "sun", "7am", "Doors open", "A calm hello, a story or free play while friends arrive."),
        ("home-corner", "k2", "cookie", "Mid morning", "Morning tea", "A healthy snack at a shared table, included every day."),
        ("fort-slides", "k3", "tree", "Late morning", "Outside", "The fort, the slides, the sandpit and lots of soft grass."),
        ("sensory-tub", "k4", "leaf", "Midday", "Quiet time", "Rest, stories and calm sensory play to recharge."),
        ("sorting", "k5", "music-notes", "Afternoon", "Play and afternoon tea", "Hands-on projects, songs and a second snack before pick-up."),
    ],
    trust_cards=[
        ("seal-check", "sun", "A registered service", "Giggles is on the national register of approved early learning services and regulated under the National Quality Framework."),
        ("hand-heart", "lime", "Child Care Subsidy approved", "Eligible families can claim the subsidy, and we will help you work out your gap fee."),
        ("shield-check", "magenta", "Checked, caring educators", "Every educator holds a current NSW Working With Children Check."),
        ("house", "sky", "See it before you decide", "Visit, meet the educators and ask anything. Nothing to sign on the day."),
    ],
    look_h="Take a look around.",
    look_p="Shady yards, soft grass, sandpits and calm, bright rooms. Come and see it in person.",
    look=[("yard-wide", "big"), ("fort-climb", ""), ("sandpit", ""), ("yard-slide", "wide"), ("home-corner", ""), ("nature-table", ""), ("reading-tent", ""), ("bubbles", "")],
    incl_band_h="Leave the snacks and nappies to us.",
    close=dict(h="Come and see the <mark>giggles</mark> for yourself.", p="Meet the educators, see the rooms, and ask anything.", img="yard-wide"),
    facts=[
        ("heart", "magenta", "Only 29 places", "Small and homely"),
        ("clock", "purple", "7am to 6pm", "Monday to Friday"),
        ("cookie", "orange", "Snacks and nappies", "Included in your day"),
        ("backpack", "blue", "Preschool program", "Ready for big school"),
    ],
    small=dict(
        h="Small enough to know your child by name.",
        html="<p class='lede'>With only 29 places, the same friendly faces greet your child every morning. Children settle faster, friendships form quickly, and you always know who to ask about their day.</p>"
             "<p>Our rooms are built around calm and play: sensory spaces, hands-on activities and plenty of room to explore.</p>",
        ticks=["Educators who know every child by name", "Play spaces set up fresh with hands-on activities", "A big shaded yard with a fort, sandpit and slides"],
    ),
    care_h="Long day care and preschool in Forster.",
    care_p="From little ones still in nappies to preschoolers getting ready for big school, there is a place for them at Giggles.",
    care=[
        ("long-day-care", "t1", "Long day care", "Full days of play-based learning from 7am to 6pm, with morning tea, afternoon tea and nappies included.", "sun", "purple", "sorting"),
        ("preschool-program", "t2", "Preschool program", "Confidence, friendships and early literacy so they are ready for big school.", "backpack", "orange", "nature-table"),
    ],
    strip=[
        ("fort-slides", "The fort", "Three slides, stairs and plenty of shade."),
        ("sandpit", "Sandpit diggers", "Trucks, buckets and spades for big projects."),
        ("home-corner", "Home corner", "A play kitchen where lunch for twelve takes all morning."),
        ("nature-table", "Nature table", "Bugs, flowers and books that invite a closer look."),
        ("sensory-tub", "Sensory play", "Hands-on tubs that change with what the children love."),
        ("reading-tent", "The reading tent", "A soft, quiet spot for stories and a breather."),
        ("bubbles", "Bubbles in the yard", "Room to run on soft grass under the shade sails."),
        ("sorting", "Busy little hands", "Tongs, pom poms and colour sorting at the low table."),
    ],
    incl_h="What's included in your day",
    incl_p="Your fee covers more than care. Here is what comes with every day at Giggles.",
    included=[
        ("cookie", "orange", "Morning tea", "A healthy snack to keep little tummies happy until lunch."),
        ("cookie", "magenta", "Afternoon tea", "Something to refuel after rest time, before pick-up."),
        ("baby", "sky", "Nappies", "Supplied while they are with us, so you have one less thing to pack."),
        ("book-open", "purple", "Education program", "Play-based learning guided by the national Early Years Learning Framework."),
        ("bus", "blue", "Incursions and excursions", "Visitors who come to us and outings that bring learning to life."),
        ("leaf", "lime", "Calm and sensory spaces", "Quiet corners and hands-on play for children who need a reset."),
    ],
    steps=[
        ("Book a free tour", "Pick a day and time online. It takes about a minute, or call us if you prefer."),
        ("Come and say hello", "Meet the educators, look around the rooms and the yard, and bring your little one along."),
        ("Enrol and settle in", "We walk you through enrolment and the Child Care Subsidy, then plan a gentle first week together."),
    ],
    trust=dict(
        h="Peace of mind, before your first visit.",
        p="Choosing care is a big decision. Here is what you can check for yourself today.",
        items=["Approved long day care service in Forster", "Learning guided by the Early Years Learning Framework", "Every educator holds a Working With Children Check", "Small groups, with 29 places a day"],
    ),
    faq=[
        ("How much does childcare at Giggles cost?", "Fees depend on the days you book and your Child Care Subsidy, so the best way to get a real number is to call us on (02) 6555 2522 or ask on your tour. The subsidy is paid straight to us and comes off your fee, so you only pay the gap."),
        ("What are your opening hours?", "Giggles is open Monday to Friday from 7am to 6pm."),
        ("Do you have places available?", "We are a small centre with 29 places a day, so popular days can fill quickly. Book a tour or call us to check which days are open for your child."),
        ("What is included in the daily fee?", "Morning tea, afternoon tea, nappies, our education program, and incursions and excursions are all included."),
        ("Can I visit before I enrol?", "Yes, please do. Book a free tour online or call us, and bring your child along so they can have a look too."),
        ("Where is Giggles?", "We are at 9 Karlowan Place, Forster NSW 2428, near Forster Shopping Village. Families from Tuncurry are just over the bridge."),
    ],
)

HOME_PAGE = dict(
    slug="", nav="Home", priority="1.0",
    title="Giggles ELC | Childcare and Preschool in Forster NSW",
    og_title="Giggles Early Learning Centre, Forster",
    desc="Small, homely childcare in Forster NSW with only 29 places. Long day care and a preschool program, open 7am to 6pm. Book a free visit.",
    blocks=[dict(type="faq", items=HOME["faq"])],
    img="fort-slides",
)

REL_CARE = ["long-day-care", "preschool-program"]

def related(*slugs, h=None):
    d = dict(type="related", items=list(slugs))
    if h:
        d["h"] = h
    return d

CTA = dict(type="cta")
QUOTE = dict(type="quote")

PAGES = [
# ---------------------------------------------------------------- care
dict(slug="long-day-care", nav="Long day care", priority="0.9", service="Long day care", img="sorting",
     blurb="Full days of play-based learning, 7am to 6pm.",
     title="Long Day Care in Forster | Giggles Early Learning Centre",
     desc="Long day care in Forster NSW, open 7am to 6pm weekdays. Only 29 places, with morning tea, afternoon tea and nappies included. Book a free tour.",
     h1="Long day care in Forster, open 7am to 6pm",
     lede="Full days of play, learning and care in a small centre where educators know your child by name. Morning tea, afternoon tea and nappies included.",
     blocks=[
        dict(type="answer", text="Long day care at Giggles runs Monday to Friday from 7am to 6pm at 9 Karlowan Place, Forster. With only 29 places a day, children get more one-on-one time. Days follow a play-based program guided by the Early Years Learning Framework, and Child Care Subsidy is available to eligible families."),
        dict(type="split", img="home-corner", h="A full day that feels like a good day", html=
            "<p>Long days can be long for little people. We keep the rhythm gentle: plenty of time outside, play set up with care, regular snacks and a proper rest in the middle of the day.</p>"
            "<p>Inside you might find your child cooking up a storm in home corner, sorting pom poms with tongs or curled up in the reading tent. Outside there is the fort, the sandpit, the stepping stones and lots of soft grass under the shade sails.</p>"
            "<p>The hours work for working families too. Drop off from 7am on your way to work and pick up any time before 6pm.</p>"),
        dict(type="features", band=True, h="What long day care at Giggles includes", items=[
            ("clock", "purple", "Hours that fit work", "Open 7am to 6pm, Monday to Friday, so drop-off and pick-up fit around work."),
            ("cookie", "orange", "Morning and afternoon tea", "Healthy snacks are part of every day."),
            ("baby", "sky", "Nappies supplied", "We provide nappies while your child is with us."),
            ("book-open", "magenta", "A real learning program", "Play-based learning that follows the national Early Years Learning Framework."),
            ("tree", "lime", "Outdoor play every day", "A shaded yard with a fort, three slides, a climbing wall and a sandpit."),
            ("bus", "blue", "Incursions and excursions", "Special visitors and outings that make learning memorable."),
        ]),
        dict(type="faq", items=[
            ("Is Child Care Subsidy available for long day care at Giggles?", "Yes. Giggles is an approved service, so eligible families can claim the Child Care Subsidy through Services Australia. It is paid straight to us and comes off your fee. Our <a href='/fees-and-child-care-subsidy/'>fees and CCS page</a> explains how it works."),
            ("How many days does my child need to attend?", "That is up to you and what you need. Tell us your ideal days when you visit and we will check what is available."),
            ("What should my child bring?", "A hat, a drink bottle and a spare set of clothes are a good start. We will give you the full list when you enrol."),
            ("Can I see the centre first?", "Of course. <a href='/book-a-tour/'>Book a free tour</a> and bring your child along."),
        ]),
        QUOTE,
        related("preschool-program", "long-day-care-vs-preschool", "whats-included", h="More about care at Giggles"),
        CTA,
     ]),

dict(slug="preschool-program", nav="Preschool program", priority="0.9", service="Preschool program in long day care", img="nature-table", pos="50% 40%",
     blurb="Play-based school readiness with full-day hours.",
     title="Preschool in Forster | School Readiness Program | Giggles ELC",
     desc="Preschool in Forster NSW: a play-based school readiness program inside long day care hours, 7am to 6pm. Small groups, 29 places. Book a free visit.",
     h1="Preschool in Forster that gets them ready for big school",
     lede="The year before school is a big one. Our preschool program builds the confidence, friendships and skills that make the first day of Kindergarten easier.",
     blocks=[
        dict(type="answer", text="The preschool program at Giggles is a play-based school readiness program for children in the years before school. It runs inside our long day care hours, 7am to 6pm on weekdays, so it suits working families. Learning follows the Early Years Learning Framework and focuses on independence, friendships, early literacy and numeracy."),
        dict(type="features", h="What school readiness looks like here", intro="Being ready for school is about much more than knowing the alphabet. These are the skills we build every day.", items=[
            ("smiley", "orange", "Confidence and independence", "Opening a lunchbox, putting on shoes, asking for help and having a go at new things."),
            ("users-three", "purple", "Friendships", "Taking turns, sharing ideas, working through disagreements and joining in group play."),
            ("book-open", "magenta", "Early literacy", "Stories in the reading tent, songs, rhymes and noticing letters and sounds in everyday play."),
            ("sparkle", "sky", "Early numeracy", "Counting, sorting, patterns and measuring, often in the sandpit or at the sorting table."),
            ("paint-brush", "lime", "Fine motor skills", "Using tongs, pencils, scissors and play dough to strengthen little hands for writing."),
            ("leaf", "blue", "Curiosity", "Nature tables, bug hunts and questions that lead to bigger questions."),
        ]),
        dict(type="split", band=True, img="sorting", rev=True, h="Preschool learning with long day care hours", html=
            "<p>A standalone preschool usually runs school hours during school terms. Our preschool program runs inside long day care, so your child gets a full school readiness program and you get care from 7am to 6pm.</p>"
            "<p>Small numbers help here. With 29 places, educators can see where each child is at and plan the next step for them, whether that is writing their name or feeling brave enough to join a group game.</p>"
            "<p>Ask us about NSW Government Start Strong fee relief for preschool-aged children when you visit, so we can tell you what applies to your family.</p>"),
        dict(type="faq", items=[
            ("What age is the preschool program for?", "It is for children in the year or two before they start school. Talk to us about your child's age and we will explain where they fit."),
            ("Is the preschool program extra on top of long day care?", "The program is part of the day for preschool-aged children at Giggles. Call us on (02) 6555 2522 to talk through fees for your days."),
            ("How do I know if my child is ready for school?", "Educators can share what they are seeing in your child's play, friendships and independence. Our <a href='/school-readiness/'>school readiness guide</a> covers the NSW starting age and the skills that matter most."),
        ]),
        related("school-readiness", "long-day-care-vs-preschool", "long-day-care"),
        CTA,
     ]),

# ---------------------------------------------------------------- service guides (SEO cluster for the 2 services)
dict(slug="school-readiness", nav="School readiness", priority="0.8", article=True, img="reading-tent",
     blurb="Is your child ready for Kindergarten? A NSW guide.",
     title="Is My Child Ready for School? NSW Guide | Giggles Forster",
     desc="When can my child start Kindergarten in NSW, and are they ready? A clear school readiness guide for Forster parents, with the skills that matter most.",
     h1="Is my child ready for big school?",
     lede="A simple guide for Forster and Great Lakes parents: when your child can start Kindergarten in NSW, and the skills that really help on day one.",
     blocks=[
        dict(type="answer", text="In NSW, a child can start Kindergarten at the start of the school year if they turn 5 on or before 31 July that year, and every child must be enrolled in school by their 6th birthday. School readiness is less about reading and writing and more about independence, friendships, managing feelings and following simple routines. A play-based preschool program builds these skills in the year or two before school."),
        dict(type="table", h="When can my child start Kindergarten in NSW?", intro="<p>Use your child's birthday to see which school year they can start. Families with a birthday between January and July often weigh up whether to start or wait a year.</p>",
             head=["Your child's birthday", "Can start Kindergarten", "Must be at school by"],
             rows=[["1 January to 31 July", "The year they turn 5 (or the next year)", "Their 6th birthday"],
                   ["1 August to 31 December", "The year after they turn 5", "Their 6th birthday"]],
             note="Source: <a href='https://education.nsw.gov.au/early-childhood-education/information-for-parents-and-carers/starting-kindergarten/starting-kindergarten-FAQs' target='_blank' rel='noopener'>NSW Department of Education, Starting Kindergarten FAQs</a>. Check with your school for enrolment dates."),
        dict(type="features", band=True, h="The skills that matter most on day one", intro="Teachers rarely worry about whether a child can read. These are the things that make the first weeks of Kindergarten easier.", items=[
            ("smiley", "orange", "Looking after themselves", "Going to the toilet alone, opening a lunchbox, putting on shoes and a hat, and knowing which bag is theirs."),
            ("users-three", "purple", "Getting along with others", "Taking turns, sharing, joining a game and sorting out small disagreements with words."),
            ("heart", "magenta", "Managing big feelings", "Saying goodbye to a parent, coping when things do not go their way and asking an adult for help."),
            ("chat-circle-dots", "sky", "Listening and following routines", "Sitting for a short story, following two or three step instructions and moving between activities."),
            ("book-open", "lime", "Loving stories and sounds", "Enjoying books, rhymes and songs, and noticing letters, especially the ones in their own name."),
            ("paint-brush", "blue", "Strong little hands", "Holding a pencil, using scissors, threading and squeezing play dough, all ready for writing later."),
        ]),
        dict(type="split", img="sorting", rev=True, h="How the Giggles preschool program helps", html=
            "<p>Our <a href='/preschool-program/'>preschool program</a> builds every one of these skills through play, inside long day care hours from 7am to 6pm. Colour sorting with tongs strengthens fingers for writing. Group games teach turn taking. Packing away teaches routines.</p>"
            "<p>With only 29 places, educators notice where each child is at, and can share what they see with you. That is useful when you are deciding whether your child should start school this year or next.</p>"
            "<p>Ask about NSW Government Start Strong fee relief for preschool-aged children in long day care when you visit, so we can tell you what applies to your family.</p>"),
        dict(type="prose", h="Starting school or waiting a year?", html=
            "<p>If your child's birthday falls between January and July, you can usually choose. There is no single right answer. Things families often think about:</p>"
            "<ul><li><strong>Independence.</strong> Can they manage the toilet, their lunch and their belongings without much help?</li>"
            "<li><strong>Social confidence.</strong> Do they join in with other children and cope with a busy room?</li>"
            "<li><strong>Stamina.</strong> A school day is long. How do they handle a full day of activity now?</li>"
            "<li><strong>Interest.</strong> Are they curious, asking questions and keen to learn new things?</li></ul>"
            "<p>Talk with your child's educators. They see your child every day, in a group, and can give you an honest picture. You can also read the <a href='https://www.nsw.gov.au/life-events/schooling/starting-primary-school' target='_blank' rel='noopener'>NSW Government guide to starting primary school</a>.</p>"),
        dict(type="faq", band=True, items=[
            ("What age do children start Kindergarten in NSW?", "Children can start Kindergarten at the beginning of the school year if they turn 5 on or before 31 July that year. All children must be enrolled in school by their 6th birthday."),
            ("Does my child need to read before starting school?", "No. Teachers do not expect children to read or write before Kindergarten. Independence, getting along with others and a love of stories and sounds matter far more."),
            ("Is a preschool program in long day care as good as a standalone preschool?", "Both can prepare children well for school. A preschool program in long day care follows the same national Early Years Learning Framework, with the bonus of longer hours for working families. Our guide to <a href='/long-day-care-vs-preschool/'>long day care vs preschool</a> compares them."),
            ("Can Giggles help me decide if my child is ready for school?", "Yes. Educators can share what they are seeing in your child's play, friendships and independence. <a href='/book-a-tour/'>Book a free visit</a> or call (02) 6555 2522 to talk it through."),
        ]),
        related("preschool-program", "long-day-care-vs-preschool", "starting-childcare", h="More for preschool families"),
        CTA,
     ]),

dict(slug="long-day-care-vs-preschool", nav="Long day care vs preschool", priority="0.8", article=True, img="yard-wide",
     blurb="The real differences, explained simply.",
     title="Long Day Care vs Preschool in NSW Explained | Giggles",
     desc="Long day care or preschool? Compare hours, ages, costs, Child Care Subsidy and Start Strong in NSW, and find the right fit for your family in Forster.",
     h1="Long day care vs preschool: what's the difference?",
     lede="Both are great for children. The real differences are hours, ages, weeks of the year and how fees and subsidies work. Here is a plain English comparison for NSW families.",
     blocks=[
        dict(type="answer", text="In NSW, long day care is open most of the year for long hours, usually around 7am to 6pm, and cares for children from babies to school age, with fees reduced by the Child Care Subsidy. A standalone community preschool usually runs shorter days during school terms for children aged about 3 to 5, and is funded through the NSW Start Strong program. Many long day care centres, including Giggles in Forster, run a preschool program inside long day care hours, so children get school readiness and families get full-day care."),
        dict(type="table", h="Long day care and preschool side by side", intro="<p>A general guide for NSW. Every service is a little different, so always check with the centre.</p>",
             head=["", "Long day care", "Standalone preschool"],
             rows=[["Hours", "Long days, usually around 7am to 6pm", "Shorter days, often around school hours"],
                   ["Weeks of the year", "Open most of the year, including school holidays", "Usually school terms only"],
                   ["Ages", "From babies through to school age", "Usually about 3 to 5 years"],
                   ["Help with fees", "Child Care Subsidy, plus Start Strong fee relief for eligible preschool-aged children", "Start Strong funding paid to the preschool"],
                   ["Learning framework", "Early Years Learning Framework", "Early Years Learning Framework"],
                   ["Best for", "Working families who need full days", "Families who can do school hours and terms"]],
             note="Sources: <a href='https://www.servicesaustralia.gov.au/child-care-subsidy' target='_blank' rel='noopener'>Services Australia, Child Care Subsidy</a> and <a href='https://education.nsw.gov.au/early-childhood-education/operating-an-early-childhood-education-service/grants-and-funded-programs/start-strong-funding/start-strong-for-long-day-care' target='_blank' rel='noopener'>NSW Department of Education, Start Strong for Long Day Care</a>."),
        dict(type="split", band=True, img="nature-table", h="At Giggles, you do not have to choose", html=
            "<p>Giggles is a small <a href='/long-day-care/'>long day care</a> centre in Forster with a <a href='/preschool-program/'>preschool program</a> built in. Preschool-aged children get a play-based school readiness program, and you get care from 7am to 6pm, Monday to Friday.</p>"
            "<p>That means no rushing out of work at 3pm, no juggling a second service for the afternoons, and one familiar place for your child from their first day of care until big school.</p>"
            "<p>With only 29 places, your child is known by name, and so are you.</p>"),
        dict(type="features", h="Questions to help you decide", items=[
            ("clock", "purple", "What hours do you need?", "If you work full days or need care in school holidays, long day care usually fits best."),
            ("calendar-check", "orange", "How old is your child?", "Younger than 3? Long day care. In the years before school? Either can work."),
            ("cardholder", "lime", "What will you actually pay?", "Ask each service for a quote after the Child Care Subsidy or Start Strong. Our <a href='/fees-and-child-care-subsidy/'>fees and CCS page</a> explains how subsidies work."),
            ("heart", "magenta", "Where will your child feel at home?", "Visit both. Watch how educators talk to children and trust how the place feels."),
        ]),
        dict(type="faq", band=True, items=[
            ("Is preschool the same as long day care?", "Not quite. Long day care offers long hours for most of the year and cares for babies to school age. A standalone preschool usually runs shorter days in school terms for children aged about 3 to 5. Many long day care centres also run a preschool program."),
            ("Can I get the Child Care Subsidy for preschool?", "The Child Care Subsidy applies to approved long day care, including a preschool program run in long day care. Standalone community preschools are usually funded through the NSW Start Strong program instead."),
            ("Does a preschool program in long day care prepare children for school?", "Yes. It follows the same national Early Years Learning Framework and focuses on the skills children need for Kindergarten. Read our <a href='/school-readiness/'>school readiness guide</a> for what matters most."),
            ("Does Giggles offer long day care and preschool?", "Yes. Giggles in Forster offers long day care from 7am to 6pm and a preschool program for children in the years before school, all under one roof. <a href='/book-a-tour/'>Book a free visit</a> to see both."),
        ]),
        related("long-day-care", "preschool-program", "school-readiness", h="Explore care at Giggles"),
        CTA,
     ]),

dict(slug="about", nav="About us", priority="0.8", img="home-corner", pos="50% 60%",
     blurb="Who we are and why we kept Giggles small.",
     title="About Giggles Early Learning Centre | Forster NSW",
     desc="Giggles is a small, homely early learning centre in Forster NSW with 29 places. Learn how we care for children and why families love the size.",
     h1="A small centre with a big backyard",
     lede="Giggles Early Learning Centre is a family-friendly childcare centre at 9 Karlowan Place, Forster, with room for 29 children a day.",
     blocks=[
        dict(type="answer", text="Giggles Early Learning Centre is an approved long day care service in Forster, NSW (service approval SE-00007339). It cares for up to 29 children a day, Monday to Friday from 7am to 6pm, and offers long day care and a preschool program."),
        dict(type="split", img="nature-table", h="Why we kept it small", html=
            "<p>Big centres have their place. We wanted something different for Forster families: a centre where the educators know every child, every parent and every little quirk.</p>"
            "<p>In our words: <strong>our spaces are shaped around children's needs.</strong> Each area is set up with intention, from the nature table with its bugs and picture books to the sensory tub full of mini diggers.</p>"
            "<p>Being small also means calmer days. Fewer children means less noise, fewer transitions and more time for the moments that matter.</p>"),
        dict(type="features", band=True, h="What you'll notice when you visit", items=[
            ("sparkle", "orange", "Spaces set up with care", "Invitations to play are laid out ready for the children: sensory tubs, home corner, nature tables and building."),
            ("tree", "lime", "Outdoors every day", "A shaded yard with a fort, three slides, a climbing wall, a sandpit and water play."),
            ("leaf", "sky", "Quiet places to reset", "The reading tent and calming sensory spaces give children somewhere soft to land."),
            ("music-notes", "magenta", "Singing and celebrations", "Songs through the day and community and themed days through the year."),
        ]),
        QUOTE,
        related("our-centre", "a-day-at-giggles", "enrolment"),
        CTA,
     ]),

dict(slug="our-centre", nav="Our centre", priority="0.8", img="yard-wide",
     blurb="The yard, the fort and every play space.",
     title="Our Centre | Yard, Fort and Play Spaces at Giggles Forster",
     desc="Take a look around Giggles in Forster: a shaded yard with a fort, three slides and a sandpit, plus home corner, a reading tent and sensory play.",
     h1="Take a look around before you visit",
     lede="These are real photos of Giggles. A big shaded yard, a fort with three slides and indoor spaces set up for curious little minds.",
     blocks=[
        dict(type="answer", text="Giggles has a fully shaded backyard with soft grass, a timber fort with three slides and a climbing wall, a large sandpit and colourful stepping stones. Inside and on the verandah there is a home corner kitchen, a reading tent, nature tables, sensory tubs and low tables for hands-on activities."),
        dict(type="split", img="fort-slides", h="The yard and the fort", html=
            "<p>The yard is where a lot of the giggling happens. Shade sails cover the play area and the soft grass is kind to knees.</p>"
            "<p>The timber fort has stairs, a bridge, a climbing wall and three slides in green, blue and red. Children practise climbing, balancing and taking turns, then do it all again.</p>"),
        dict(type="split", img="sandpit", rev=True, band=True, h="Sandpit and stepping stones", html=
            "<p>The sandpit is set up with trucks, buckets, spades and baking tins, ready for roads, cakes and castles. Rainbow stepping stones wind across the grass for balancing games.</p>"
            "<p>Digging, pouring and building are serious work. They grow strength, coordination and the kind of teamwork that comes from moving a lot of sand together.</p>"),
        dict(type="features", h="Inside and on the verandah", items=[
            ("house", "orange", "Home corner", "A wooden kitchen, fridge and a table set with play food, where children cook, host and role-play."),
            ("book-open", "purple", "The reading tent", "A soft, cosy tent with cushions and picture books for quiet moments."),
            ("leaf", "lime", "Nature tables", "Toy bugs, dried flowers, wooden trays and books that invite a closer look."),
            ("drop", "sky", "Sensory play", "Tubs of textures and mini diggers that change with the children's interests."),
        ]),
        dict(type="html", html="<section class='sec-tight' style='padding-top:0'><div class='wrap'><a class='link-arrow' href='/gallery/'>See every photo in the gallery @@ARROW@@</a></div></section>"),
        related("gallery", "a-day-at-giggles", "about"),
        CTA,
     ]),

dict(slug="a-day-at-giggles", nav="A day at Giggles", priority="0.7", img="bubbles", pos="50% 30%",
     blurb="The rhythm of a typical day, from 7am to 6pm.",
     title="A Day at Giggles | Daily Routine at Our Forster Centre",
     desc="What a typical day looks like at Giggles Early Learning Centre in Forster, from 7am arrivals to 6pm pick-up: play, snacks, outdoor time and rest.",
     h1="What a day at Giggles looks like",
     lede="Every day is a little different, because it follows what the children are into. Here is the gentle rhythm that holds it together.",
     blocks=[
        dict(type="timeline", h="The rhythm of the day", intro="Times move a little with the weather, the season and the children.", items=[
            ("From 7am", "Morning hellos", "Families arrive, educators greet each child and the day starts slowly with quiet play."),
            ("Morning", "Play and discovery", "Indoor and outdoor spaces open up with activities set out ready: sensory tubs, home corner, building and art."),
            ("Mid-morning", "Morning tea", "A healthy snack together, then more play."),
            ("Late morning", "Outside time", "Climbing the fort, digging in the sandpit, water play and games on the grass."),
            ("Middle of the day", "Rest and quiet time", "A sleep for those who need it and a calm, quiet time for those who do not."),
            ("Afternoon", "Afternoon tea and play", "Something to refuel, then stories, songs and more time outside."),
            ("Until 6pm", "Home time", "A chat at pick-up about their day, and home for dinner."),
        ]),
        dict(type="strip", h="Some of the things they get up to", p="Real photos from our play spaces."),
        related("whats-included", "long-day-care", "starting-childcare"),
        CTA,
     ]),

dict(slug="whats-included", nav="What's included", priority="0.7", img="sensory-tub",
     blurb="Snacks, nappies, the program and outings.",
     title="What's Included | Childcare at Giggles Forster",
     desc="Every day at Giggles in Forster includes morning tea, afternoon tea, nappies, a play-based education program, and incursions and excursions.",
     h1="What's included in every day",
     lede="Your daily fee covers more than care. Here is what comes with every day at Giggles, and what to pack.",
     blocks=[
        dict(type="answer", text="Every day at Giggles includes morning tea, afternoon tea, nappies, a play-based education program guided by the Early Years Learning Framework, and incursions and excursions. Families pack a hat, a drink bottle and spare clothes. The centre confirms the full list at enrolment."),
        dict(type="features", h="Included at Giggles", items=HOME["included"]),
        dict(type="prose", band=True, h="What to pack", html=
            "<ul><li>A broad-brimmed hat for outdoor play</li><li>A named drink bottle</li><li>A spare set of clothes (or two for toilet trainers)</li><li>Any comforter or sleep toy your child needs for rest time</li><li>Any medication, with the right forms filled in</li></ul>"
            "<p>We will confirm the full list, including anything else your child needs, when you enrol. Label everything with your child's name.</p>"),
        related("fees-and-child-care-subsidy", "a-day-at-giggles", "enrolment"),
        CTA,
     ]),

dict(slug="gallery", nav="Photo gallery", priority="0.6",
     blurb="Real photos of the yard and play spaces.",
     title="Photo Gallery | Giggles Early Learning Centre Forster",
     desc="Real photos of Giggles Early Learning Centre in Forster: the fort and slides, sandpit, home corner, reading tent, nature table and sensory play.",
     h1="Photos of Giggles",
     lede="A peek at the real Giggles: the yard, the fort and the play spaces your child will explore. Tap any photo to see it bigger.",
     blocks=[
        dict(type="gallery", items=["fort-slides", "sorting", "fort-climb", "nature-table", "yard-wide", "home-corner", "sensory-tub", "bubbles", "sandpit", "reading-tent", "yard-slide"]),
        CTA,
     ]),

# ---------------------------------------------------------------- parents
dict(slug="fees-and-child-care-subsidy", nav="Fees and CCS", priority="0.9",
     blurb="How fees and the Child Care Subsidy work.",
     title="Childcare Fees and Child Care Subsidy | Giggles Forster",
     desc="How childcare fees and the Child Care Subsidy work at Giggles in Forster. CCS comes off your fee, so you only pay the gap. Call us for your estimate.",
     h1="Fees and the Child Care Subsidy",
     lede="Your out-of-pocket cost depends on your days and your subsidy. Here is how it works, and how to get a real number for your family.",
     blocks=[
        dict(type="answer", text="Giggles is an approved childcare service, so eligible families can get the Child Care Subsidy (CCS). The government pays it straight to the centre and it comes off your fee, so you only pay the gap. Your gap depends on your family income and the days you book. Call (02) 6555 2522 for an estimate."),
        dict(type="prose", h="How the Child Care Subsidy works", html=
            "<p>The Child Care Subsidy is an Australian Government payment that helps with the cost of approved childcare. A few things are worth knowing:</p>"
            "<ul><li><strong>It is paid to us, not to you.</strong> Services Australia sends the subsidy to Giggles and we take it off your fee.</li>"
            "<li><strong>Your rate depends on family income.</strong> Lower and middle income families can get up to 90% of the fee covered, up to the hourly rate cap.</li>"
            "<li><strong>You get at least 3 days a fortnight.</strong> Under the 3 Day Guarantee that started in January 2026, eligible families get at least 72 hours of subsidised care a fortnight, whatever their work hours. Families with more than 48 hours of work, study or volunteering a fortnight, and First Nations children, can get up to 100 hours.</li>"
            "<li><strong>5% is held back until tax time.</strong> Services Australia withholds a small part of your subsidy and balances it once your income is confirmed.</li></ul>"
            "<p class='note'>This is general information, current in December 2026. Check <a href='https://www.servicesaustralia.gov.au/child-care-subsidy' target='_blank' rel='noopener'>Services Australia</a> for the latest rules and your own rate.</p>"),
        dict(type="steps", band=True, h="How to claim CCS at Giggles", items=[
            ("Make your claim", "Sign in to myGov, link Centrelink and submit a Child Care Subsidy claim. You will need your and your child's details."),
            ("Enrol with us", "Choose your days and complete the Giggles enrolment forms. You will need your and your child's Customer Reference Numbers."),
            ("Confirm your enrolment", "We lodge your enrolment with Services Australia. Confirm it in your Centrelink online account."),
            ("Pay only the gap", "Your subsidy comes off each statement, so you pay the difference."),
        ]),
        dict(type="prose", h="Why our fees are not listed online", html=
            "<p>Two families booking the same days at Giggles can pay very different amounts once the subsidy is applied. A single number on a website would only confuse things.</p>"
            "<p>Call us on <a href='tel:+61265552522'>(02) 6555 2522</a> or ask on your tour and we will work out a realistic estimate with you. You can also use the government's <a href='https://www.startingblocks.gov.au/' target='_blank' rel='noopener'>Starting Blocks</a> website to estimate your subsidy.</p>"
            "<p>If your child is preschool age, ask us about NSW Government Start Strong fee relief too.</p>"),
        dict(type="faq", band=True, items=[
            ("Do I need to be working to get the Child Care Subsidy?", "No. Since 5 January 2026 the 3 Day Guarantee gives eligible families at least 72 hours of subsidised care a fortnight, no matter how many hours they work, study or volunteer."),
            ("How much will childcare at Giggles cost me?", "It depends on your days and your subsidy rate. Call us on (02) 6555 2522 for an estimate based on your family."),
            ("Who pays the subsidy to the centre?", "Services Australia pays the Child Care Subsidy directly to Giggles, and we take it off your fee."),
            ("Can I get help with the CCS paperwork?", "Yes. We are happy to walk you through the steps when you enrol."),
        ]),
        related("enrolment", "whats-included", "book-a-tour"),
        CTA,
     ]),

dict(slug="enrolment", nav="How to enrol", priority="0.8", img="reading-tent",
     blurb="Four simple steps from tour to first day.",
     title="How to Enrol | Giggles Early Learning Centre Forster",
     desc="How to enrol at Giggles Early Learning Centre in Forster: book a tour, choose your days, complete the forms and settle in. Here is what you will need.",
     h1="How to enrol at Giggles",
     lede="Four simple steps from your first visit to your child's first day, plus a checklist of what you will need.",
     blocks=[
        dict(type="steps", h="From hello to first day", items=[
            ("Book a free tour", "Pick a time online or call us. Bring your child along to look around."),
            ("Choose your days", "Tell us which days you need and we will check availability. If they are full, we will talk through your options."),
            ("Complete the forms", "Fill in the enrolment forms and confirm your Child Care Subsidy enrolment in Centrelink."),
            ("Settle in", "We plan a gentle start with you, so your child can get to know us at their own pace."),
        ], cta=True),
        dict(type="prose", band=True, h="What you will need to enrol", html=
            "<ul><li>Your child's birth certificate details</li>"
            "<li>An up-to-date <strong>Immunisation History Statement</strong> from the Australian Immunisation Register. NSW law requires this before your child can start.</li>"
            "<li>Your and your child's Customer Reference Numbers (CRNs) for the Child Care Subsidy</li>"
            "<li>Medicare details</li>"
            "<li>Contacts who can collect your child and emergency contacts</li>"
            "<li>Details of any allergies, medical conditions or action plans</li>"
            "<li>Copies of any parenting or court orders that apply</li></ul>"
            "<p>Not sure about something? Call us on <a href='tel:+61265552522'>(02) 6555 2522</a> and we will help.</p>"),
        dict(type="faq", items=[
            ("Is there a waiting list?", "With 29 places a day, some days fill up. If the days you want are full, we will talk through what is available and let you know when a place opens."),
            ("How early should I enrol?", "As early as you can, especially if you need particular days. A tour is the best first step."),
            ("Can my child have a settling-in visit?", "Yes. We will plan your child's first days with you so the start feels gentle. Read our <a href='/starting-childcare/'>starting childcare guide</a> for ideas."),
        ]),
        related("fees-and-child-care-subsidy", "starting-childcare", "book-a-tour"),
        CTA,
     ]),

dict(slug="starting-childcare", nav="Starting childcare", priority="0.6", article=True, pagetype="WebPage", img="sandpit", pos="50% 55%",
     blurb="A gentle guide to the first weeks of care.",
     title="Starting Childcare: A Gentle Guide for Parents | Giggles",
     desc="Practical tips for starting childcare, from the weeks before to the first goodbye. A simple guide for parents from Giggles Early Learning Centre, Forster.",
     h1="Starting childcare: a gentle guide for parents",
     lede="Starting care is a big step for your child and for you. These simple tips help the first weeks go smoothly.",
     blocks=[
        dict(type="answer", text="Most children settle into childcare more easily with a short visit together first, a predictable goodbye routine and a familiar comfort item. Keep first days shorter if you can, stay calm and confident at drop-off, and talk with educators about how your child is going. Some tears are normal and usually pass quickly."),
        dict(type="prose", h="In the weeks before", html=
            "<ul><li><strong>Visit together.</strong> A tour lets your child see the space and the faces before their first day.</li>"
            "<li><strong>Talk about it in a positive way.</strong> Mention the slides, the sandpit and the new friends they will meet.</li>"
            "<li><strong>Practise little skills.</strong> Opening a lunchbox, drinking from a bottle and putting on a hat all help.</li>"
            "<li><strong>Pack and label together.</strong> Let your child help choose their hat and drink bottle.</li></ul>"
            "<h3>On the first day</h3>"
            "<ul><li><strong>Keep the goodbye short and warm.</strong> A hug, a clear goodbye and a promise of when you will be back.</li>"
            "<li><strong>Do not sneak out.</strong> It can make the next goodbye harder. A clear goodbye builds trust.</li>"
            "<li><strong>Bring a comforter.</strong> A soft toy or blanket from home can help at rest time.</li>"
            "<li><strong>Call us any time.</strong> We are happy to tell you how they are going.</li></ul>"
            "<h3>The first few weeks</h3>"
            "<ul><li><strong>Expect some ups and downs.</strong> Many children settle quickly, then have a wobbly week. That is normal.</li>"
            "<li><strong>Keep days consistent.</strong> Regular days help your child learn the rhythm.</li>"
            "<li><strong>Look after yourself too.</strong> It is normal to feel emotional. Ask the educators how the day really went.</li></ul>"),
        dict(type="faq", band=True, items=[
            ("How long does it take a child to settle into childcare?", "Every child is different. Some settle in days and others take a few weeks. A consistent routine and a calm goodbye help most children."),
            ("Is it normal for my child to cry at drop-off?", "Yes. Tears at goodbye are common and usually stop soon after you leave. Educators can let you know how they went."),
            ("Should I stay with my child on the first day?", "A visit together before the first day helps. On the day itself, a short, warm goodbye usually works best. We will plan this with you."),
        ]),
        related("enrolment", "a-day-at-giggles", "choosing-a-childcare-centre"),
        CTA,
     ]),

dict(slug="choosing-a-childcare-centre", nav="Choosing a centre", priority="0.6", article=True,
     blurb="Questions to ask on any childcare tour.",
     title="How to Choose a Childcare Centre: Questions to Ask | Giggles",
     desc="A practical checklist for choosing childcare in Forster and the Great Lakes: what to check before you tour, what to look for and the questions to ask.",
     h1="How to choose a childcare centre",
     lede="A practical checklist for touring any childcare centre, so you can compare properly and feel sure about your choice.",
     blocks=[
        dict(type="answer", text="To choose a childcare centre, check it is approved on the national ACECQA register, visit in person, and watch how educators talk to children. Ask about educator-to-child ratios, daily routines, what is included in the fee, how they settle new children and how they keep in touch with parents. Then trust how the place feels."),
        dict(type="prose", h="Before you visit", html=
            "<ul><li><strong>Check the national register.</strong> Every approved service is listed on the <a href='https://www.acecqa.gov.au/resources/national-registers' target='_blank' rel='noopener'>ACECQA national register</a>, with its approval details.</li>"
            "<li><strong>Work out your must-haves.</strong> Hours, days, location and budget narrow things down fast.</li>"
            "<li><strong>Estimate your subsidy.</strong> The Child Care Subsidy changes what you will actually pay. Our <a href='/fees-and-child-care-subsidy/'>fees and CCS page</a> explains it.</li></ul>"
            "<h3>What to look for on a tour</h3>"
            "<ul><li>Are the children busy and happy, or waiting around?</li>"
            "<li>Do educators get down to the children's level and speak warmly?</li>"
            "<li>Is there shade, space and interesting things to do outside?</li>"
            "<li>Are play spaces set up with care, with things to explore?</li>"
            "<li>Is it calm enough for a child who needs a quiet moment?</li></ul>"),
        dict(type="table", h="Educator-to-child ratios in NSW", intro="<p>Ratios are set by law. These are the minimum ratios for long day care in NSW. Ask any centre how they staff each room.</p>",
             head=["Age of children", "Educators to children"],
             rows=[["Birth to 24 months", "1 educator to 4 children"], ["Over 24 months to 36 months", "1 educator to 5 children"], ["Over 36 months to preschool age", "1 educator to 10 children"], ["Over preschool age", "1 educator to 15 children"]],
             note="Source: <a href='https://www.acecqa.gov.au/nqf/educator-to-child-ratios' target='_blank' rel='noopener'>ACECQA educator-to-child ratios</a>. Check ACECQA for current requirements."),
        dict(type="prose", band=True, h="Questions to ask", html=
            "<ul><li>How many children are here each day, and in each group?</li>"
            "<li>What does a typical day look like?</li>"
            "<li>What is included in the fee: meals, snacks, nappies, excursions?</li>"
            "<li>How do you help new children settle in?</li>"
            "<li>How will I hear about my child's day?</li>"
            "<li>How do you handle sleep, allergies and medication?</li>"
            "<li>Which days are available, and is there a waitlist?</li></ul>"
            "<p>At Giggles we are happy to answer all of these on your tour. <a href='/book-a-tour/'>Book a time that suits you</a>.</p>"),
        related("book-a-tour", "starting-childcare", "about"),
        CTA,
     ]),

dict(slug="faq", nav="FAQ", priority="0.7",
     blurb="Answers to the questions parents ask most.",
     title="Childcare FAQ | Giggles Early Learning Centre Forster",
     desc="Answers to common questions about Giggles Early Learning Centre in Forster: hours, fees, Child Care Subsidy, what's included, enrolment and tours.",
     h1="Questions parents ask",
     lede="Quick answers about hours, fees, enrolment and day-to-day life at Giggles. Can't find yours? Call us on (02) 6555 2522.",
     blocks=[
        dict(type="faq", h="About Giggles", items=[
            ("Where is Giggles Early Learning Centre?", "9 Karlowan Place, Forster NSW 2428, near Forster Shopping Village."),
            ("What are your opening hours?", "Monday to Friday, 7am to 6pm."),
            ("How many children attend each day?", "Giggles is approved for 29 places a day, which keeps it small and homely."),
            ("What types of care do you offer?", "Long day care and a preschool program, Monday to Friday from 7am to 6pm."),
            ("Is Giggles an approved service?", "Yes. Giggles is approved under the National Quality Framework, service approval SE-00007339. You can find us on the <a href='https://www.acecqa.gov.au/resources/national-registers/services/giggles-early-learning-centre-0' target='_blank' rel='noopener'>national register</a>."),
        ]),
        dict(type="faq", h="Fees and the subsidy", band=True, items=[
            ("How much does it cost?", "It depends on your days and your Child Care Subsidy. Call us on (02) 6555 2522 for an estimate."),
            ("Do you accept the Child Care Subsidy?", "Yes. It is paid directly to us and comes off your fee."),
            ("What is included in the fee?", "Morning tea, afternoon tea, nappies, our education program, and incursions and excursions."),
        ]),
        dict(type="faq", h="Enrolment and tours", items=[
            ("How do I book a tour?", "<a href='/book-a-tour/'>Book online</a> in about a minute or call us on (02) 6555 2522."),
            ("Can my child come on the tour?", "Yes, please bring them. It helps them get to know the space."),
            ("Do you have places available?", "Popular days can fill quickly. Call us or book a tour to check availability for your child."),
            ("What do I need to enrol?", "Your child's Immunisation History Statement, Customer Reference Numbers for the subsidy, Medicare details and emergency contacts. See <a href='/enrolment/'>how to enrol</a> for the full list."),
        ]),
        CTA,
     ]),

# ---------------------------------------------------------------- local
dict(slug="childcare-forster", nav="Childcare in Forster", priority="0.8", img="fort-slides",
     blurb="Small, homely care in the heart of Forster.",
     title="Childcare in Forster NSW | Giggles Early Learning Centre",
     desc="Looking for childcare in Forster? Giggles is a small centre at 9 Karlowan Place with 29 places, open 7am to 6pm weekdays. Book a free tour today.",
     h1="Childcare in Forster, close to everything",
     lede="Giggles is a small, homely early learning centre in Forster, near Forster Shopping Village. Easy for drop-off on the way to work.",
     blocks=[
        dict(type="answer", text="Giggles Early Learning Centre offers childcare in Forster NSW at 9 Karlowan Place, near Forster Shopping Village. It has 29 places, opens 7am to 6pm on weekdays and offers long day care and a preschool program. Families can book a free tour online."),
        dict(type="split", img="yard-wide", h="Why Forster families choose Giggles", html=
            "<p>Forster has a few childcare options. Giggles is the small one, and that is exactly why families pick it. With 29 places, your child is known and noticed, and you know who is looking after them.</p>"
            "<p>Our location near Forster Shopping Village makes drop-off easy for families living in Forster, Forster Keys and nearby, and for parents working in town.</p>"
            "<p>The hours suit working families too: doors open at 7am and pick-up is any time before 6pm.</p>"),
        dict(type="features", band=True, h="Childcare at Giggles at a glance", items=[
            ("map-pin", "magenta", "Central Forster", "9 Karlowan Place, Forster NSW 2428."),
            ("clock", "purple", "7am to 6pm", "Monday to Friday."),
            ("heart", "orange", "29 places", "Small numbers and familiar faces."),
            ("cookie", "lime", "Included", "Morning tea, afternoon tea and nappies."),
        ]),
        dict(type="visit"),
        related("long-day-care", "preschool-program", "our-centre", h="Care for Forster families"),
        CTA,
     ]),

dict(slug="childcare-tuncurry", nav="Childcare near Tuncurry", priority="0.7", img="fort-climb", pos="50% 30%",
     blurb="Just over the bridge for Tuncurry families.",
     title="Childcare Near Tuncurry | Giggles Early Learning Centre",
     desc="Childcare for Tuncurry families just over the bridge in Forster. Giggles has 29 places, open 7am to 6pm weekdays, with snacks and nappies included.",
     h1="Childcare for Tuncurry families, just over the bridge",
     lede="Live in Tuncurry? Giggles is a short trip across the bridge in Forster, with care from 7am to 6pm on weekdays.",
     blocks=[
        dict(type="answer", text="Giggles Early Learning Centre is in Forster at 9 Karlowan Place, a short drive over the bridge from Tuncurry. It is a small centre with 29 places, open 7am to 6pm on weekdays, offering long day care and a preschool program, with snacks and nappies included."),
        dict(type="split", img="sensory-tub", h="Worth the trip over the bridge", html=
            "<p>Plenty of Tuncurry families work in Forster or pass through it every day. Giggles fits neatly into that drive, with drop-off from 7am and pick-up until 6pm.</p>"
            "<p>What makes it worth it is the size. With only 29 places, your child gets a calm, homely day with educators who know them well, plus a big shaded yard with a fort, three slides and a sandpit.</p>"),
        dict(type="visit", h="Getting here from Tuncurry"),
        related("long-day-care", "preschool-program", "a-day-at-giggles", h="Care for Tuncurry families"),
        CTA,
     ]),

# ---------------------------------------------------------------- conversion
dict(slug="book-a-tour", nav="Book a tour", priority="0.9", custom_hero=True,
     blurb="Pick a time to visit. Free, no obligation.",
     title="Book a Free Tour | Giggles Early Learning Centre Forster",
     desc="Book a free tour of Giggles Early Learning Centre in Forster. Choose a time online in about a minute, meet the educators and see the yard.",
     h1="Book a free tour", lede="",
     blocks=[
        dict(type="book", h1=True, eager=True, h="Book a free visit to Giggles",
             p="Pick a time below. Takes under a minute, and there is no obligation to enrol.",
             ticks=["Free, with no obligation to enrol", "Bring your child along", "Talk through days and your fee estimate"]),
        dict(type="steps", band=True, h="What happens on your tour", items=[
            ("We show you around", "See the rooms, the play spaces and the big shaded yard with the fort and sandpit."),
            ("You ask anything", "Fees, subsidy, routines, sleep, food, settling in. No question is too small."),
            ("We check your days", "We look at availability for the days you need and explain the next steps."),
        ]),
        dict(type="faq", h="Before you book", items=[
            ("Is the visit really free?", "Yes. Visits are free and there is no obligation to enrol."),
            ("How long does a visit take?", "About 30 minutes. Stay longer if you have more questions."),
            ("Can I bring my child?", "Please do. It helps them get to know the space and the educators too."),
            ("What if no time suits me?", "Call us on (02) 6555 2522 and we will find a time that works for you."),
        ]),
        QUOTE,
        dict(type="visit"),
     ]),

dict(slug="contact", nav="Contact", priority="0.8", custom_hero=False,
     blurb="Phone, email, address and hours.",
     title="Contact Giggles Early Learning Centre | Forster NSW",
     desc="Contact Giggles Early Learning Centre, 9 Karlowan Place, Forster NSW 2428. Call (02) 6555 2522 or email us. Open Monday to Friday, 7am to 6pm.",
     h1="Get in touch",
     lede="Call, email or pop in. We are at 9 Karlowan Place, Forster, Monday to Friday from 7am to 6pm.",
     blocks=[
        dict(type="visit", h="Contact details"),
        dict(type="book", h="Prefer to see it for yourself?", p="Book a free tour and we will show you around."),
     ]),

dict(slug="privacy-policy", nav="Privacy policy", priority="0.3",
     blurb="How we look after your information.",
     title="Privacy Policy | Giggles Early Learning Centre Forster",
     desc="How Giggles Early Learning Centre in Forster NSW collects, uses, shares and protects personal information, in line with the Australian Privacy Principles.",
     h1="Privacy policy", hero_ctas=False,
     lede="How Giggles Early Learning Centre collects, uses, shares and looks after personal information, including what you share when you book a visit on this website.",
     blocks=[
        dict(type="prose", h="Who we are", html=
            "<p>This policy applies to Giggles Early Learning Centre, an approved education and care service (service approval SE-00007339) at 9 Karlowan Place, Forster NSW 2428, and to this website, giggleselc.com. In this policy, \"we\", \"us\" and \"our\" means Giggles Early Learning Centre.</p>"
            "<p>We handle personal information in line with the <em>Privacy Act 1988</em> (Cth), the Australian Privacy Principles (APPs) and our obligations under the Education and Care Services National Law and Regulations.</p>"
            "<h3>What we collect</h3>"
            "<ul><li><strong>When you book a visit:</strong> your name, mobile number, email address, your child's age (if you choose to share it) and the visit time you pick.</li>"
            "<li><strong>When you call, email or message us:</strong> the details you give us and notes about what you asked.</li>"
            "<li><strong>When you use the website:</strong> technical information such as your IP address, browser and device type, pages viewed, the page that referred you and campaign tags in the link you followed (for example from a Facebook or Instagram ad). This is collected through cookies and similar tools.</li>"
            "<li><strong>If you enrol:</strong> further information about your child and family, including health and other sensitive information, as required by law. This is covered by the privacy procedures we give you at enrolment.</li></ul>"
            "<p>You can contact us without giving your name, for example by calling to ask a general question, but we need contact details to book a visit.</p>"
            "<h3>How we use it</h3>"
            "<ul><li>To book, confirm and remind you about your visit, and to contact you about it</li><li>To answer your questions about care, availability, fees and the Child Care Subsidy</li><li>To manage enrolment and meet our legal obligations</li><li>To understand how people use our website and to measure and improve our advertising</li><li>To send you information you have asked for</li></ul>"
            "<p>We do not sell your personal information.</p>"),
        dict(type="prose", band=True, h="Who we share it with", html=
            "<p>We use a small number of trusted service providers to run our booking system and website. They may only use your information to provide their service to us.</p>"
            "<ul><li><strong>HighLevel (LeadConnector):</strong> our booking calendar and customer relationship system. Your booking details are stored there, and it may send you booking confirmations and reminders by email or SMS.</li>"
            "<li><strong>Meta Platforms (Facebook and Instagram):</strong> we use the Meta Pixel and Conversions API to measure how well our ads work and to show our ads to people likely to be interested. When you book, we may share an encrypted (hashed) version of your email address and phone number, plus technical information such as your IP address and browser, so Meta can match the booking to an ad. Meta cannot read the hashed details.</li>"
            "<li><strong>Google:</strong> our map is provided by Google Maps, which may set its own cookies when it loads.</li>"
            "<li><strong>Our website host:</strong> which keeps standard server logs for security.</li></ul>"
            "<p><strong>Overseas disclosure:</strong> these providers may store or process information outside Australia, including in the United States. We take reasonable steps to make sure they handle it in a way that is consistent with the APPs.</p>"
            "<p>We may also share information where the law requires or allows it, for example with the NSW Department of Education as the regulatory authority, or with Services Australia for the Child Care Subsidy once you enrol.</p>"),
        dict(type="prose", h="Cookies and your choices", html=
            "<p>Cookies are small files saved by your browser. We use them to keep the website working, to understand visits and to measure advertising. You can block or delete cookies in your browser settings, and the site will still work.</p>"
            "<ul><li>To control the ads you see on Facebook and Instagram, visit your <a href='https://www.facebook.com/adpreferences' target='_blank' rel='noopener'>Meta ad preferences</a>.</li>"
            "<li>To stop marketing messages from us, reply STOP to an SMS, use the unsubscribe link in an email, or tell us. We will still contact you about a visit you have booked.</li></ul>"
            "<h3>Keeping it safe</h3>"
            "<p>We take reasonable steps to protect personal information from misuse, loss and unauthorised access, including using secure (HTTPS) connections and limiting access to staff who need it. We keep booking enquiries only for as long as we need them, and we keep enrolment records for the periods set by law. If a data breach is likely to cause serious harm, we will follow the Notifiable Data Breaches scheme.</p>"
            "<h3>Access, correction and complaints</h3>"
            "<p>You can ask to see or correct the personal information we hold about you. If you have a privacy question or complaint, contact us on <a href='tel:+61265552522'>(02) 6555 2522</a>, email <a href='mailto:gigglesinfo@giggleselc.com'>gigglesinfo@giggleselc.com</a> or write to 9 Karlowan Place, Forster NSW 2428. We aim to respond within 30 days. If you are not happy with our response, you can contact the <a href='https://www.oaic.gov.au/' target='_blank' rel='noopener'>Office of the Australian Information Commissioner</a> on 1300 363 992.</p>"
            "<h3>Changes to this policy</h3>"
            "<p>We may update this policy from time to time. The latest version is always on this page.</p>"
            "<p class='updated'>Last updated: 3 December 2026</p>"),
     ]),

dict(slug="thank-you", nav="Visit booked", noindex=True, custom_hero=True,
     blurb="", title="Your Visit Is Booked | Giggles Early Learning Centre",
     desc="Thanks for booking a tour of Giggles Early Learning Centre in Forster.", h1="Your tour is booked", lede="",
     blocks=[
        dict(type="html", html="TY_HERO"),
        dict(type="steps", band=True, h="Before your visit", items=[
            ("Check your phone and inbox", "You will get a confirmation with your tour time. Save it so you have our details handy."),
            ("Bring your little one", "Children are welcome on tours. It helps them get to know the space too."),
            ("Bring your questions", "Fees, subsidy, days, routines. Jot them down and ask us anything."),
        ]),
        dict(type="visit", h="Finding us"),
     ]),
]

# thank-you hero
for p in PAGES:
    if p["slug"] == "thank-you":
        p["blocks"][0]["html"] = (
            "<section class='ty-hero'><div class='wrap'><span class='tick'>@@TICK@@</span><h1>Your visit is booked. We can't wait to meet you.</h1><p class='ty-time' data-ty-time hidden>@@CAL@@<span>See you <b></b></span></p>"
            "<p class='lede'>Thanks for choosing to visit Giggles. If anything changes, call us on <a href='tel:+61265552522'>(02) 6555 2522</a> and we will find another time.</p></div></section>")
