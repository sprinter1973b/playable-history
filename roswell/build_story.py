import json, os
from tour_data import route as tour_route
from chapters import C as CH

sky = '<rect width="320" height="200" fill="#d7e4ea"/>'
ground = '<rect y="150" width="320" height="50" fill="#6d7a62"/>'
def svg(b):
    return f'<svg viewBox="0 0 320 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{sky}{ground}{b}</svg>'

creek = '<rect x="0" y="158" width="320" height="28" fill="#3d6f86"/>'
dam = '<rect x="40" y="130" width="240" height="18" fill="#5c6b73"/><rect x="70" y="148" width="180" height="10" fill="#9fd0e0" opacity=".8"/>'
mill = '<rect x="150" y="78" width="110" height="74" fill="#8d5a45"/><rect x="164" y="92" width="16" height="22" fill="#efe6d6"/><rect x="190" y="92" width="16" height="22" fill="#efe6d6"/><rect x="216" y="92" width="16" height="22" fill="#efe6d6"/><rect x="188" y="118" width="22" height="34" fill="#3b2f2a"/><circle cx="118" cy="130" r="22" fill="none" stroke="#5a4030" stroke-width="6"/>'
house = '<rect x="78" y="78" width="164" height="74" fill="#f4efe4" stroke="#5a4030" stroke-width="2"/><polygon points="70,80 250,80 160,42" fill="#6b4a2f"/>' + ''.join(f'<rect x="{x}" y="84" width="8" height="68" fill="#efe8da" stroke="#5a4030"/>' for x in (86, 118, 194, 226)) + '<rect x="148" y="112" width="24" height="40" fill="#3b2f2a"/>'
church = '<rect x="96" y="86" width="128" height="66" fill="#f4efe4" stroke="#5a4030"/><polygon points="88,88 232,88 160,58" fill="#6b4a2f"/><rect x="146" y="40" width="28" height="36" fill="#f4efe4" stroke="#5a4030"/><polygon points="142,42 178,42 160,22" fill="#6b4a2f"/><rect x="150" y="116" width="20" height="36" fill="#3b2f2a"/>'
square = '<rect x="70" y="70" width="180" height="80" fill="#c5d2b8" stroke="#5a6b4a"/><circle cx="160" cy="110" r="16" fill="#8aa0a8"/><rect x="40" y="100" width="30" height="40" fill="#c4a484"/><rect x="250" y="96" width="30" height="44" fill="#d9c7a4"/>'
cemetery = '<rect x="90" y="70" width="18" height="70" fill="#d9d3c7"/><rect x="140" y="90" width="14" height="50" fill="#cfc6b8"/><rect x="180" y="60" width="22" height="80" fill="#e7e1d6"/><path d="M70 150h180" stroke="#6d7a62" stroke-width="4"/>'
bricks = '<rect x="40" y="78" width="240" height="74" fill="#8d4a3a"/><rect x="40" y="108" width="240" height="6" fill="#6a3428"/>' + ''.join(f'<rect x="{x}" y="88" width="18" height="16" fill="#efe6d6"/>' for x in (58, 100, 200, 242)) + '<rect x="148" y="116" width="22" height="36" fill="#3b2f2a"/>'
street = '<rect x="20" y="70" width="70" height="80" fill="#a3684d"/><rect x="100" y="86" width="60" height="64" fill="#c4a574"/><rect x="170" y="74" width="80" height="76" fill="#8d5a45"/><rect x="40" y="96" width="16" height="20" fill="#efe6d6"/><rect x="190" y="92" width="16" height="20" fill="#efe6d6"/><rect x="220" y="92" width="16" height="20" fill="#efe6d6"/>'
monument = '<rect x="138" y="60" width="44" height="90" fill="#d9d3c7" stroke="#5a4030"/><rect x="120" y="140" width="80" height="12" fill="#b7b1a6"/><circle cx="160" cy="88" r="8" fill="#8aa0a8"/>'
shop = '<rect x="70" y="72" width="180" height="80" fill="#a3684d"/><polygon points="60,74 260,74 230,52 90,52" fill="#4a3a33"/><rect x="96" y="90" width="28" height="36" fill="#efe6d6"/><rect x="196" y="90" width="28" height="36" fill="#efe6d6"/><rect x="146" y="108" width="28" height="44" fill="#3b2f2a"/>'
museum = '<rect x="70" y="60" width="180" height="92" fill="#efe8da" stroke="#5a4030" stroke-width="3"/>' + ''.join(f'<rect x="88" y="{y}" width="70" height="4" fill="#c9b893"/><rect x="170" y="{y}" width="60" height="4" fill="#c9b893"/>' for y in range(80, 140, 14))
book = '<rect x="70" y="55" width="90" height="100" fill="#f8f1e0" stroke="#8a6a45" stroke-width="3"/><rect x="160" y="55" width="90" height="100" fill="#f8f1e0" stroke="#8a6a45" stroke-width="3"/>' + ''.join(f'<rect x="85" y="{y}" width="60" height="3" fill="#c9b893"/><rect x="175" y="{y}" width="60" height="3" fill="#c9b893"/>' for y in range(75, 145, 12))

I = {
 "cover": {"alt": "Simple drawing of a mill, a water wheel, and a dam on a creek", "svg": svg(creek + dam + mill)},
 "mill": {"alt": "Simple drawing of a brick mill and water wheel beside a creek", "svg": svg(creek + mill)},
 "house": {"alt": "Simple drawing of a columned house", "svg": svg(house)},
 "church": {"alt": "Simple drawing of a church with a short square tower", "svg": svg(church)},
 "square": {"alt": "Simple drawing of an open town square", "svg": svg(square)},
 "cemetery": {"alt": "Simple drawing of gravestones", "svg": svg(cemetery)},
 "bricks": {"alt": "Simple drawing of a two-story brick row", "svg": svg(bricks)},
 "street": {"alt": "Simple drawing of a row of shop buildings", "svg": svg(street)},
 "monument": {"alt": "Simple drawing of a stone monument", "svg": svg(monument)},
 "shop": {"alt": "Simple drawing of a two-story mill building", "svg": svg(shop)},
 "museum": {"alt": "Simple drawing of an open record book", "svg": svg(museum)},
 "book": {"alt": "Simple drawing of an open memory book", "svg": svg(book)},
}

SRC = [
 {"id": "nge", "title": "New Georgia Encyclopedia – Roswell", "url": "https://www.georgiaencyclopedia.org/articles/counties-cities-neighborhoods/roswell/"},
 {"id": "nge-king", "title": "New Georgia Encyclopedia – Roswell King (1765–1844)", "url": "https://www.georgiaencyclopedia.org/articles/history-archaeology/roswell-king-1765-1844/"},
 {"id": "nge-deport", "title": "New Georgia Encyclopedia – Deportation of Roswell Mill Women", "url": "https://www.georgiaencyclopedia.org/articles/history-archaeology/deportation-of-roswell-mill-women/"},
 {"id": "visit", "title": "Visit Roswell – Historic District Sites", "url": "https://www.visitroswellga.com/things-to-do/history-tours/historic-sites/"},
 {"id": "visit-homes", "title": "Visit Roswell – Historic House Museum Tours", "url": "https://www.visitroswellga.com/things-to-do/history-tours/historic-home-tours/"},
 {"id": "rpc", "title": "Roswell Presbyterian Church – History", "url": "https://www.roswellpres.org/rpc-history"},
 {"id": "presidency", "title": "American Presidency Project – Theodore Roosevelt, Remarks in Roswell, Georgia, October 20, 1905", "url": "https://www.presidency.ucsb.edu/documents/remarks-roswell-georgia"},
 {"id": "rhs-tr", "title": "Roswell Historical Society – President Roosevelt Visits Roswell in 1905", "url": "https://www.roswellhistoricalsociety.org/post/president-roosevelt-visits-roswell-in-1905"},
 {"id": "nr-barrington", "title": "National Register of Historic Places – Barrington Hall (NRIS 71000275)", "url": "https://npgallery.nps.gov/AssetDetail/NRIS/71000275"},
 {"id": "bulloch", "title": "Bulloch Hall – History", "url": "https://www.bullochhall.org/history.html"},
 {"id": "city-museums", "title": "City of Roswell – Historic House Museums", "url": "https://www.roswellgov.com/discover-us/historic-house-museums/"},
 {"id": "city-smith", "title": "City of Roswell – Archibald Smith Plantation", "url": "https://www.roswellgov.com/facilities/archibald-smith-plantation/"},
 {"id": "dlg-founders", "title": "Digital Library of Georgia – Founders' Cemetery historical marker (text of the 1977 Roswell Woman's Club marker)", "url": "https://dlg.usg.edu/record/dlg_ghm_founders-cemetery"},
 {"id": "or-garrard", "title": "Official Records transcription – Garrard to Sherman, July 6, 1864 (7th Pennsylvania Cavalry)", "url": "https://7thpennsylvaniacavalry.com/from-brigadier-general-kenner-garrard-to-major-general-william-t-sherman-july-6-1864/"},
 {"id": "or-sherman", "title": "Official Records transcription – Sherman to Garrard, July 7, 1864 (7th Pennsylvania Cavalry)", "url": "https://7thpennsylvaniacavalry.com/from-major-general-william-t-sherman-to-brigadier-general-kenner-garrard-july-7-1864/"},
 {"id": "hmdb", "title": "Historical Marker Database – The Lost Mill Workers of Roswell (Georgia Civil War Commission marker)", "url": "https://www.hmdb.org/m.asp?m=284173"},
]

def credit(author, license_name, license_url, source_url, caption, alt):
    return {
        "src": None, "alt": alt, "caption": caption,
        "credit": f"{author}, {license_name}, via Wikimedia Commons. Resized.",
        "license": license_name, "licenseUrl": license_url, "sourceUrl": source_url,
    }

CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
BY25 = "https://creativecommons.org/licenses/by/2.5/"
BYSA3 = "https://creativecommons.org/licenses/by-sa/3.0/"
BYSA4 = "https://creativecommons.org/licenses/by-sa/4.0/"
PD = "https://creativecommons.org/publicdomain/mark/1.0/"

PHOTOS = {
 1: credit("Thomson200", "CC0 1.0", CC0,
    "https://commons.wikimedia.org/wiki/File:Roswell_GA_Town_Square,_Nov_2017.jpg",
    "Roswell Town Square.", "The town square in Roswell, Georgia, with trees and a central fountain"),
 2: credit("Galen Parks Smith", "CC BY 2.5", BY25,
    "https://commons.wikimedia.org/wiki/File:Barrington_Hall_NW_sun.JPG",
    "Barrington Hall.", "Barrington Hall, a white Greek Revival house with columns, in Roswell"),
 3: credit("Roswell native", "CC BY-SA 4.0", BYSA4,
    "https://commons.wikimedia.org/wiki/File:PrimroseCottage1.jpg",
    "The fence at Primrose Cottage.", "White baluster fence and grounds at Primrose Cottage in Roswell"),
 4: credit("JT", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:RoswellOldPresbChurch.JPG",
    "Roswell Presbyterian Church.", "The historic sanctuary of Roswell Presbyterian Church"),
 6: credit("JT", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:BullochHallFront2.JPG",
    "Bulloch Hall.", "The front of Bulloch Hall, a white columned house"),
 7: credit("JT", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:RoswellFoundersCemetery.JPG",
    "Founders Cemetery.", "Gravestones at Founders Cemetery in Roswell"),
 8: credit("JT", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:RoswellBricks.JPG",
    "The Old Bricks.", "The Old Bricks, a two-story brick row built for mill workers"),
 11: credit("Roswell native", "CC BY-SA 4.0", BYSA4,
    "https://commons.wikimedia.org/wiki/File:RoswellMill02.jpg",
    "Mill ruins in Old Mill Park.", "Stone ruins and old mill machinery beside a boardwalk"),
 12: credit("Thomson200", "CC0 1.0", CC0,
    "https://commons.wikimedia.org/wiki/File:Downtown_Roswell_GA,_Dec_2016_2.jpg",
    "Canton Street.", "Brick storefronts along a downtown Roswell street"),
 13: credit("Bleak23", "Public domain", PD,
    "https://commons.wikimedia.org/wiki/File:ArchibaldSmithPlantationHome.jpg",
    "Archibald Smith Plantation Home.", "The Archibald Smith Plantation house, a white farmhouse with a porch"),
}

story = {
 "schemaVersion": 1,
 "meta": {
  "title": "Cloth on Vickery Creek",
  "museum": "Roswell, Georgia",
  "expectedSteps": 5,
  "coverImage": "cover",
  "intro": "It is 1839. You are Lila Carr, 14, whose family has come to a new mill town on Vickery Creek for work. You are not one of the coastal families building mansions, and you are not a real person. Make a handful of choices and follow the town from its square to the mills, and on to July 1864. About 5 minutes.",
  "characterNote": "Lila Carr, in this story, and Ruthie Cole, in the stop stories, are fictional. They are not names from the mill-worker rolls. Real people are not given invented words or actions. Every “True history” note cites its sources. Enslaved people and the deported mill workers were real.",
  "cta": {"label": "Plan a visit: City of Roswell historic house museums", "url": "https://www.roswellgov.com/discover-us/historic-house-museums/"},
  "credits": "Story illustrations are original drawings. Tour photographs are public-domain or Creative Commons images, credited on each photo and in IMAGE-CREDITS.md. Historical notes are cited on each screen. Sponsored by HomeSalesForce.com.",
 },
 "images": I, "sources": SRC, "start": "s1", "route": [],
 "scenes": {
  "s1": {"title": "A Square in a New Town", "when": "1839", "image": "square", "stop": 1,
   "text": ["Your family has come up from the low country for mill work, not for a mansion lot. The square is the open center of a town that is still being paced out.", "Your father asks which way you should walk first."],
   "fact": "After gold was found in the Cherokee Nation in 1828, Roswell King saw waterpower where Vickery Creek meets the Chattahoochee. The State of Georgia distributed those Cherokee lands in the 1832 lottery. King returned in the mid-1830s with his sons Barrington and Ralph, and the Roswell Manufacturing Company was incorporated in 1839. He died in 1844, before the town was incorporated in 1854.",
   "sources": ["nge", "nge-king"],
   "choices": [{"label": "Walk up toward the house Barrington King is building", "next": "s2a"},
               {"label": "Go to Primrose Cottage, where families are meeting", "next": "s2b"}]},
  "s2a": {"title": "The House above the Square", "when": "1842", "image": "house", "stop": 2,
   "text": ["A few years on, the columned house stands on the high ground. Barrington King runs the mill company. You are a mill child. You look from the road and do not go in.", "The town is no longer only a plan."],
   "fact": "Barrington Hall was completed in 1842 for Barrington King. Willis Ball designed the Greek Revival house. Barrington was president of the Roswell Manufacturing Company from 1839 until his death in 1866. The house is on the National Register of Historic Places.",
   "sources": ["nge", "nge-king", "nr-barrington"],
   "prompt": "Where does the next year take you?",
   "choices": [{"label": "Stay in town until you hear of a wedding at Bulloch Hall", "next": "s3"},
               {"label": "Walk down to the mills on the creek", "next": "s_mill"}]},
  "s2b": {"title": "A Meeting at the Cottage", "when": "October 20, 1839", "image": "house", "stop": 3,
   "text": ["At Primrose Cottage the coastal families are indoors, organizing a church. Your family waits outside. This house is the first permanent home in the colony, built for Roswell King's widowed daughter.", "You will not be asked to join the meeting."],
   "fact": "On October 20, 1839, the Reverend Nathaniel Pratt met the organizing families at Primrose Cottage, the home of Eliza King Hand. Services were held there until the sanctuary was built. The original members included the Dunwodys, Bullochs, Kings, and Smiths. John Dunwody, Barrington King, and Archibald Smith were elected elders.",
   "sources": ["rpc", "visit"],
   "prompt": "Where do you go next?",
   "choices": [{"label": "Come back when the church on the hill is finished", "next": "s_church"},
               {"label": "Follow the path down to Vickery Creek", "next": "s_mill"}]},
  "s_church": {"title": "A Bell for the Hill", "when": "1840", "image": "church", "stop": 4,
   "text": ["The sanctuary is up, white and plain, with a short tower. When the bell rings you think of a ship, not of a steeple.", "Years will pass before soldiers use this room."],
   "fact": "The sanctuary was built in 1840 and is called the oldest public building in Roswell. Its bell was cast in Philadelphia in 1827. The church was incorporated on December 23, 1840. In 1854 the new town's limit was a one-mile radius from the church. The building included a gallery for enslaved members.",
   "sources": ["rpc", "visit"],
   "prompt": "The years move. Where do you stand?",
   "choices": [{"label": "Listen, in 1853, for news from Bulloch Hall", "next": "s3"},
               {"label": "Take work that keeps you near the mills", "next": "s_mill"}]},
  "s_mill": {"title": "Where the Creek Falls", "when": "The 1850s", "image": "mill", "stop": 11,
   "text": ["Vickery Creek drops at the dam, and the millrace feeds the wheels. Cloth, yarn, rope, and tenting leave this place. By 1860 it is the largest cotton mill in north Georgia.", "You are older now. The work is loud, and it is about to become a military target."],
   "fact": "Enslaved laborers helped build the mill complex. The people hired to run the looms were mostly poor white women and children, paid less than men and often in company-store scrip. A dam about 30 feet high and a millrace supplied the power. In 1860 the company made cotton cloth, yarn, rope, and tenting.",
   "sources": ["nge", "nge-king", "visit", "hmdb"],
   "prompt": "It is July 1864. Soldiers are in Roswell. Where do you go?",
   "choices": [{"label": "Stay near the mills and the people who work them", "next": "s4m"},
               {"label": "Go up to the church", "next": "s4c"}]},
  "s3": {"title": "A Wedding on the Hill", "when": "December 1853", "image": "house", "stop": 6,
   "text": ["News comes from Bulloch Hall. Martha Bulloch, called Mittie, has married Theodore Roosevelt of New York in the house where she grew up. You are not a guest. You hear the talk on the way back from an errand.", "Their son will one day be president. In 1864, that is still ahead of you, and the mills are not."],
   "fact": "Bulloch Hall's history page says enslaved people held by Major James Stephens Bulloch built the house in 1839. Mittie Bulloch married Theodore Roosevelt Sr. there in December 1853. The house museum dates the wedding December 22; the church history dates it December 23. Their son Theodore became the 26th president. Their son Elliott was the father of Eleanor Roosevelt.",
   "sources": ["bulloch", "rpc", "nge", "visit-homes"],
   "prompt": "Eleven years later the war reaches the creek. Where are you?",
   "choices": [{"label": "At the mills, with the workers", "next": "s4m"},
               {"label": "At the church on the hill", "next": "s4c"}]},
  "s4m": {"title": "The Mills Burn", "when": "July 6–7, 1864", "image": "mill", "stop": 9,
   "text": ["Cavalry are in town. The mills, which have been making cloth and rope for the Confederacy, are set on fire. Word spreads that everyone connected with the factories is to be arrested and charged with treason.", "Most of the people on the mill floor are women. Children are with them. You are a fictional witness, not one of the women whose names the rolls failed to keep."],
   "fact": "On July 6, 1864, General Kenner Garrard reported to Sherman that he had burned the mills, including a woolen factory flying a French flag, and that some 400 women were employed in the cotton factory. On July 7 Sherman ordered the owners and employees, men and women, arrested, charged with treason, and sent under guard to Marietta, then north by rail.",
   "sources": ["or-garrard", "or-sherman", "nge-deport"],
   "prompt": "What do you do?",
   "choices": [{"label": "Go with the workers who are ordered north", "next": "e_north"},
               {"label": "Stay hidden in the mill village", "next": "e_hid"}]},
  "s4c": {"title": "The Church Becomes a Hospital", "when": "July 1864", "image": "church", "stop": 4,
   "text": ["Union troops occupy the church and use it for wounded men. Someone has painted a checkerboard on a cabinet door. The minister's family has not left their house; they are living upstairs while officers use the rooms below.", "Down at the square, the mill workers are being held."],
   "fact": "During the twelve-day occupation, Union troops used Roswell Presbyterian Church as a hospital. A soldier wrote in the church Bible, \"Run, John run, the Yanks will get you.\" The Reverend and Mrs. Pratt stayed and lived upstairs in their home while officers were quartered below. Several houses were used as headquarters and hospitals; the New Georgia Encyclopedia says little harm was done to them.",
   "sources": ["rpc", "visit", "nge"],
   "prompt": "Where do you go from here?",
   "choices": [{"label": "Stay and help carry water for the wounded", "next": "e_hosp"},
               {"label": "Go to the square, where the workers are held", "next": "e_square"}]},
 },
 "endings": {
  "e_north": {"title": "Ending: Sent North", "image": "monument",
   "text": ["You walk with the fictional license of a story, beside people who were real. Wagons take the workers to Marietta. From there the railroad carries them north. You are not a name on that train. They were."],
   "history": ["The New Georgia Encyclopedia writes that about 400 Roswell mill workers, mostly women, were arrested as traitors and shipped north with their children. They were taken by wagon to Marietta, held, and put on boxcars with a few days' rations. Some died on the way. Louisville, Kentucky, was the end of the line for many; others were sent on to Indiana. There is little evidence that more than a few ever returned. A monument to the women and children was unveiled in July 2000 in the park on Sloan Street. A marker says the wagons began leaving on July 9."],
   "sources": ["nge-deport", "visit", "hmdb"]},
  "e_hid": {"title": "Ending: The Village Still Standing", "image": "bricks",
   "text": ["You stay in the mill village and watch the smoke. The brick rooms are still here when the fire dies. The people who were marched away mostly are not."],
   "history": ["The Old Bricks, company apartments rented to mill workers, still stand at Sloan Street and Mill Street and are private property now. After the war one cotton mill and the woolen factory were rebuilt, and another cotton mill was built in 1882. The deportation was widely reported at the time and then nearly forgotten for a century. Individual fates stayed unknown until late-20th-century research found some of the descendants, many of whom had remained in the North."],
   "sources": ["visit", "nge", "nge-deport"]},
  "e_hosp": {"title": "Ending: Twelve Days", "image": "church",
   "text": ["You carry water and stay out of the way. The occupation is twelve days. The church is still standing when the soldiers leave. The mill workers are not still in the square."],
   "history": ["The New Georgia Encyclopedia says that during the occupation several houses and other buildings were used as headquarters and hospitals, but little harm was done to them. The church kept the checkerboard cabinet door and the marked Bible. The mills themselves had been destroyed. One cotton mill and the woolen factory were rebuilt after the war."],
   "sources": ["nge", "rpc"]},
  "e_square": {"title": "Ending: Overnight in the Square", "image": "square",
   "text": ["You reach the square. The workers, mostly women, and their children are held under guard, waiting for wagons. This is as far as a fictional witness should go."],
   "history": ["Visit Roswell writes that the workers were held overnight under guard in the town square, then sent by wagon to Marietta and by train north. On October 20, 1905, President Theodore Roosevelt returned to his mother's hometown, spoke to the people of Roswell, and visited Bulloch Hall. The Roswell Historical Society writes that a reception was held at Roswell Presbyterian Church and that Barrington Hall was the last stop of the day."],
   "sources": ["visit", "presidency", "rhs-tr", "nge-deport"]},
 },
}

# Main-story stops, for the blue dots and the "continue the story" button.
DEPOT = {1: "s1", 2: "s2a", 3: "s2b", 4: "s4c", 6: "s3", 9: "s4m", 11: "s_mill"}

story["chapters"] = {}
for n, img, title, when, intro, prompt, br, keep in CH:
    p = f"c{n}_"
    e = p + "end"
    story["scenes"][p + "a"] = {
        "title": title, "when": when, "image": img, "stop": n, "text": intro, "prompt": prompt,
        "choices": [{"label": br[i][0], "next": p + "b" + str(i)} for i in range(2)],
    }
    for i, (lab, t, txt, ch) in enumerate(br):
        story["scenes"][p + "b" + str(i)] = {
            "title": t, "when": when, "image": img, "stop": n, "text": [txt],
            "choices": [{"label": c, "next": e} for c in ch],
        }
    r = next(x for x in tour_route() if x["stop"] == n)
    story["endings"][e] = {
        "title": "Memory saved: " + keep, "image": img, "chapter": n,
        "text": [f"You add a memory to the book you carry on the walk: {keep}."],
        "history": [r["blurb"]], "sources": r["sources"],
    }
    story["chapters"][str(n)] = {"title": title, "start": p + "a", "keepsake": keep, "steps": 2}
    if n in DEPOT:
        story["chapters"][str(n)]["depotScene"] = DEPOT[n]

story["finale"] = {
    "title": "The Memory Book Is Full", "image": "book",
    "text": [
        "You have walked the Roswell historic district and saved a memory at each stop, from the square King laid out to the ruins on Vickery Creek.",
        "Lila Carr and Ruthie Cole were fictional. The mills, the houses, the church, the cemetery, and the people who were enslaved here or sent north in 1864 were real.",
    ],
    "cta": {"label": "Plan a visit: Roswell historic district sites", "url": "https://www.visitroswellga.com/things-to-do/history-tours/historic-sites/"},
}

story["route"] = tour_route()
for r in story["route"]:
    photo = PHOTOS.get(r["stop"])
    if photo:
        photo = dict(photo)
        photo["src"] = f"images/{r['stop']}.jpg"
        r["photo"] = photo

os.makedirs("stories", exist_ok=True)
with open("stories/roswell.json", "w") as f:
    json.dump(story, f, indent=1, ensure_ascii=False)
    f.write("\n")
print("wrote stories/roswell.json", "stops", len(story["route"]), "scenes", len(story["scenes"]))
