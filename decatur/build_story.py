import json, os
from tour_data import route as tour_route
from chapters import C as CH

sky = '<rect width="320" height="200" fill="#d7e4ea"/>'
ground = '<rect y="150" width="320" height="50" fill="#6d7a62"/>'
def svg(b):
    return f'<svg viewBox="0 0 320 200" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{sky}{ground}{b}</svg>'

river = '<rect x="0" y="150" width="320" height="36" fill="#3d6f86"/>'
bank = '<rect x="70" y="70" width="180" height="82" fill="#8d4a3a"/><polygon points="58,72 262,72 160,36" fill="#d9d3c7"/>' + ''.join(f'<rect x="{x}" y="78" width="10" height="70" fill="#efe8da"/>' for x in (86, 118, 150, 182, 214))
house = '<rect x="78" y="78" width="164" height="74" fill="#cfc6b8" stroke="#5a4030" stroke-width="2"/><polygon points="70,80 250,80 160,48" fill="#6b4a2f"/><rect x="148" y="112" width="24" height="40" fill="#3b2f2a"/>'
street = '<rect x="20" y="70" width="70" height="80" fill="#a3684d"/><rect x="100" y="86" width="60" height="64" fill="#c4a574"/><rect x="170" y="74" width="80" height="76" fill="#8d5a45"/>'
library = '<rect x="80" y="64" width="160" height="88" fill="#efe8da" stroke="#5a4030" stroke-width="3"/><rect x="140" y="108" width="40" height="44" fill="#3b2f2a"/>'
depot = '<rect x="40" y="78" width="240" height="70" fill="#efe8da" stroke="#5a4030"/><rect x="40" y="148" width="240" height="8" fill="#5a6a62"/><rect x="130" y="100" width="60" height="48" fill="#3b2f2a"/>'
court = '<rect x="50" y="58" width="220" height="94" fill="#d9d3c7" stroke="#5a4030"/><rect x="140" y="112" width="40" height="40" fill="#3b2f2a"/>'
park = '<circle cx="90" cy="110" r="22" fill="#6d8a4a"/><circle cx="160" cy="100" r="28" fill="#5d7a42"/><circle cx="230" cy="112" r="20" fill="#6d8a4a"/>'
theatre = '<rect x="70" y="70" width="180" height="82" fill="#6b3a4a"/><rect x="100" y="58" width="120" height="16" fill="#e7c56a"/>'
refuge = '<ellipse cx="160" cy="120" rx="70" ry="18" fill="#3d6f86"/><path d="M120 90 q20 -30 40 0" fill="none" stroke="#5a6a62" stroke-width="4"/>'
book = '<rect x="70" y="55" width="90" height="100" fill="#f8f1e0" stroke="#8a6a45" stroke-width="3"/><rect x="160" y="55" width="90" height="100" fill="#f8f1e0" stroke="#8a6a45" stroke-width="3"/>'

I = {
 "cover": {"alt": "Simple drawing of a river landing and a columned bank", "svg": svg(river + bank)},
 "river": {"alt": "Simple drawing of a river", "svg": svg(river)},
 "house": {"alt": "Simple drawing of a house", "svg": svg(house)},
 "bank": {"alt": "Simple drawing of a bank with columns", "svg": svg(bank)},
 "street": {"alt": "Simple drawing of a row of shop buildings", "svg": svg(street)},
 "library": {"alt": "Simple drawing of a library building", "svg": svg(library)},
 "depot": {"alt": "Simple drawing of a railroad depot", "svg": svg(depot)},
 "court": {"alt": "Simple drawing of a courthouse", "svg": svg(court)},
 "park": {"alt": "Simple drawing of trees in a park", "svg": svg(park)},
 "theatre": {"alt": "Simple drawing of a theatre with a marquee", "svg": svg(theatre)},
 "refuge": {"alt": "Simple drawing of water and a bird in flight", "svg": svg(refuge)},
 "book": {"alt": "Simple drawing of an open memory book", "svg": svg(book)},
}

SRC = [
 {"id": "eoa-decatur", "title": "Encyclopedia of Alabama – Decatur", "url": "https://encyclopediaofalabama.org/article/decatur/"},
 {"id": "eoa-bank", "title": "Encyclopedia of Alabama – Old State Bank", "url": "https://encyclopediaofalabama.org/article/old-state-bank/"},
 {"id": "eoa-battle", "title": "Encyclopedia of Alabama – Battle of Decatur", "url": "https://encyclopediaofalabama.org/article/battle-of-decatur/"},
 {"id": "eoa-depot", "title": "Encyclopedia of Alabama – Decatur Union Depot Museum", "url": "https://encyclopediaofalabama.org/article/decatur-union-depot-museum/"},
 {"id": "eoa-carnegie", "title": "Encyclopedia of Alabama – Carnegie Visual Arts Center", "url": "https://encyclopediaofalabama.org/article/carnegie-visual-arts-center/"},
 {"id": "old-decatur", "title": "City of Decatur – Old Decatur Historic District tour (2024)", "url": "https://www.decatur-al.gov/Documents/Explore/Things%20to%20Do/Museums%20and%20Tours/Historic%20District%20Tours/Old%20Decatur%20Tour.pdf"},
 {"id": "albany", "title": "City of Decatur – Albany Historic District tour", "url": "https://www.decatur-al.gov/Documents/Explore/Things%20to%20Do/Museums%20and%20Tours/Historic%20District%20Tours/Albany%20Tour.pdf"},
 {"id": "nps-rhodes", "title": "National Park Service – Rhodes Ferry Park, Trail of Tears National Historic Trail", "url": "https://home.nps.gov/places/rhodes-ferry-park.htm"},
 {"id": "nps-tcd", "title": "National Park Service – The Tuscumbia, Courtland & Decatur Railroad and Cherokee Removal", "url": "https://www.nps.gov/articles/000/the-tuscumbia-courtland-decatur-railroad-transportation-during-the-cherokee-removal-1837-1839.htm"},
 {"id": "nr-bank", "title": "National Register – State Bank Building, Decatur Branch (NRIS 72000176)", "url": "https://npgallery.nps.gov/AssetDetail/NRIS/72000176"},
 {"id": "nr-dancy", "title": "National Register nomination – Dancy-Polk House (NRIS 80000732)", "url": "https://npgallery.nps.gov/NRHP/GetAsset/NRHP/80000732_text"},
 {"id": "nr-rhea", "title": "National Register nomination – Rhea-McEntire House (NRIS 84000715)", "url": "https://npgallery.nps.gov/NRHP/GetAsset/NRHP/84000715_text"},
 {"id": "nr-depot", "title": "National Register nomination – Southern Railway Depot (NRIS 80004470)", "url": "https://npgallery.nps.gov/NRHP/GetAsset/NRHP/80004470_text"},
 {"id": "habs-rhea", "title": "Library of Congress – HABS AL-364, Rhea-Burleson-McEntire House", "url": "https://www.loc.gov/item/al0669/"},
 {"id": "city-bank", "title": "City of Decatur – Old State Bank", "url": "https://www.cityofdecatural.com/departments/old-state-bank/"},
 {"id": "abt-tour", "title": "American Battlefield Trust – Old State Bank and Civil War Walking Tour", "url": "https://www.battlefields.org/visit/heritage-sites/old-state-bank-and-civil-war-walking-tour"},
 {"id": "abt-al", "title": "American Battlefield Trust – Alabama battlefield priorities (Decatur, AL004, Class C)", "url": "https://www.battlefields.org/sites/default/files/atoms/files/al.pdf"},
 {"id": "sb-chron", "title": "Famous Trials – The Scottsboro Boys Trials: A Chronology", "url": "https://law2.umkc.edu/faculty/projects/fTrials/scottsboro/SB_chron.html"},
 {"id": "designing", "title": "Alabama Historical Commission – Designing Decatur (City of Decatur, 2020)", "url": "https://ahc.alabama.gov/CLG_PDFs/Designing%20Decatur%20Booklet.pdf"},
 {"id": "courthouse-close", "title": "Morgan County Commission – Courthouse closing details", "url": "https://morgancounty-al.gov/courthouse-closing-details/"},
 {"id": "alacourt", "title": "Alabama Administrative Office of Courts – Morgan County Courthouse, 302 Lee Street NE", "url": "https://morgan.alacourt.gov/"},
 {"id": "princess", "title": "The Princess Theatre – official site", "url": "https://princesstheatre.org/"},
 {"id": "city-princess", "title": "City of Decatur – Princess Theatre", "url": "https://www.cityofdecatural.com/play/princess-theatre/"},
 {"id": "daily-mallard", "title": "Decatur Daily – Celebrating 52 years of the Point Mallard water park", "url": "https://www.decaturdaily.com/news/morgan_county/decatur/celebrating-52-years-behind-the-creation-of-decaturs-water-park/article_257d5e98-6ab2-558e-b1da-77e739335eaa.html"},
 {"id": "parks-mallard", "title": "Decatur Parks and Recreation – Point Mallard Park", "url": "https://decaturparks.com/locations/point-mallard-park/"},
 {"id": "fws-about", "title": "U.S. Fish and Wildlife Service – About Wheeler National Wildlife Refuge", "url": "https://www.fws.gov/locations/wheeler-national-wildlife-refuge/about-us"},
 {"id": "fws-refuge", "title": "U.S. Fish and Wildlife Service – Wheeler National Wildlife Refuge visitor information", "url": "https://www.fws.gov/refuge/wheeler"},
 {"id": "fws-birds", "title": "U.S. Fish and Wildlife Service – Winter Birding at Wheeler NWR (visitor center coordinates)", "url": "https://www.fws.gov/sites/default/files/documents/2026-09/winter-birding-at-wheeler-nwr-guide-2026.pdf"},
 {"id": "eo-7926", "title": "American Presidency Project – Executive Order 7926, July 7, 1938", "url": "https://www.presidency.ucsb.edu/documents/executive-order-7926-establishing-wheeler-migratory-waterfowl-refuge"},
]

def credit(author, license_name, license_url, source_url, caption, alt):
    return {
        "src": None, "alt": alt, "caption": caption,
        "credit": f"{author}, {license_name}, via Wikimedia Commons. Resized.",
        "license": license_name, "licenseUrl": license_url, "sourceUrl": source_url,
    }

BYSA3 = "https://creativecommons.org/licenses/by-sa/3.0/"
BYSA4 = "https://creativecommons.org/licenses/by-sa/4.0/"
PD = "https://creativecommons.org/publicdomain/mark/1.0/"

PHOTOS = {
 1: credit("National Park Service", "Public domain", PD,
    "https://commons.wikimedia.org/wiki/File:A_viewpoint,_near_railroad_tracks,_overlooking_Wheeler_Lake_in_Decatur,_Alabama_(78ac9754-fb11-4827-91e2-6e18c6ec329b).JPG",
    "River overlook at Rhodes Ferry Park.", "A brick path leading to a railed overlook above the Tennessee River at Rhodes Ferry Park"),
 2: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Rhea-McEntire_House_July_2010_01.jpg",
    "Rhea-Burleson-McEntire House.", "The Rhea-McEntire House, a two-story house with tall columns, behind an iron fence"),
 3: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Dancy-Polk_House_June_2013_1.jpg",
    "Dancy-Polk House.", "The Dancy-Polk House in Decatur"),
 4: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Old_State_Bank_Decatur_July_2010_01.jpg",
    "Old State Bank.", "The Old State Bank, a brick building with five tall columns"),
 5: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Bank_Street_Decatur_July_2010_01.jpg",
    "Bank Street.", "Buildings along Bank Street in Decatur"),
 7: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Southern_Railway_Depot_Decatur_July_2010_01.jpg",
    "Decatur Union Depot.", "The former Southern Railway depot in Decatur"),
 9: credit("WeaponizingArchitecture", "CC BY-SA 4.0", BYSA4,
    "https://commons.wikimedia.org/wiki/File:Morgan_County,_Alabama_Courthouse.jpg",
    "Morgan County Courthouse, the 1975–1976 building. The 1933 trials were held in the earlier courthouse.", "The Morgan County Courthouse in Decatur, a concrete building with a sign over the entrance"),
 10: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Delano_Park_Rose_Garden_June_2013.jpg",
    "Rose garden at Delano Park.", "The rose garden at Delano Park in Decatur"),
 12: credit("Chris Pruitt", "CC BY-SA 3.0", BYSA3,
    "https://commons.wikimedia.org/wiki/File:Princess_Theatre_July_2010_01.jpg",
    "Princess Theatre.", "The Princess Theatre on Second Avenue in Decatur"),
 13: credit("Carol M. Highsmith", "Public domain", PD,
    "https://commons.wikimedia.org/wiki/File:Hot_Air_Balloon_Jubilee_Festival,_Decatur,_Alabama.png",
    "Alabama Jubilee balloon festival at Point Mallard Park, 2010. The balloon carries the Tennessee flag.", "A red, white, and blue hot air balloon with three stars, at the balloon festival in Decatur"),
 14: credit("U.S. Fish and Wildlife Service", "Public domain", PD,
    "https://commons.wikimedia.org/wiki/File:Juvenile_Whooping_Cranes_Leaving_a_Holding_Pen_(6852823869).jpg",
    "Juvenile whooping cranes at Wheeler National Wildlife Refuge, 2012.", "Young whooping cranes beside a holding pen and water at Wheeler National Wildlife Refuge"),
}

story = {
 "schemaVersion": 1,
 "meta": {
  "title": "Four Days at the River",
  "museum": "Decatur, Alabama",
  "expectedSteps": 5,
  "coverImage": "cover",
  "intro": "It is October 1864. You are Tess Mabry, 15, a fictional young person in Decatur, on the Tennessee River. You are not a soldier and not a real person. Make a handful of choices as Hood's army tries to cross the river, and see which buildings the sources say survived. About 5 minutes.",
  "characterNote": "Tess Mabry, in this story, and Cal Reed, in the stop stories, are fictional. Real people are not given invented words or actions. Every “True history” note cites its sources. The Cherokee who were forced through Decatur, the enslaved people who built the bank, the soldiers of both armies, and the Scottsboro defendants were real.",
  "cta": {"label": "Plan a visit: Decatur historic walking tours", "url": "https://www.decatur-al.gov/explore/things_to_do/museums_and_tours/historic_district_tours.php"},
  "credits": "Story illustrations are original drawings. Tour photographs are public-domain or Creative Commons images, credited on each photo and in IMAGE-CREDITS.md. Historical notes are cited on each screen. Sponsored by HomeSalesForce.com.",
 },
 "images": I, "sources": SRC, "start": "s1", "route": [],
 "scenes": {
  "s1": {"title": "Rain on the River", "when": "October 26, 1864", "image": "river", "stop": 1,
   "text": ["Heavy rain is falling. Word moves through town that a Confederate army is surrounding Decatur. You are Tess Mabry, a fictional witness. You stay off the riverbank and out of the soldiers' way.", "Your family asks whether you should go toward the bank or toward the brick house by the river."],
   "fact": "The Encyclopedia of Alabama says that on October 26, 1864, in heavy rain, Confederate general John Bell Hood ordered his army to surround Decatur. He wanted to cross the Tennessee River and move into Tennessee. A federal pontoon bridge and the railroad junction made the town a likely crossing.",
   "sources": ["eoa-battle"],
   "choices": [{"label": "Go toward the Old State Bank", "next": "s2a"},
               {"label": "Go toward the brick house on Sycamore Street", "next": "s2b"}]},
  "s2a": {"title": "The Bank as a Hospital", "when": "October 1864", "image": "bank", "stop": 4,
   "text": ["The Old State Bank has thick walls. Union troops have used it as a hospital, a storehouse, and headquarters. You are not a nurse and not a soldier. You carry water only as far as the story allows, and you do not invent what the wounded said.", "The columns already carry marks from earlier fighting."],
   "fact": "The Encyclopedia of Alabama says that from 1861 the bank was occupied by Union troops and used as a field hospital, storehouse, and headquarters. The vault's 22-inch walls sheltered an operating room. The columns still show scars from cannon and bullets, and initials carved by Union soldiers.",
   "sources": ["eoa-bank"],
   "prompt": "Where do you go as the fighting continues?",
   "choices": [{"label": "Stay near the bank and listen for news of the river", "next": "s3"},
               {"label": "Go back toward the houses that are still standing", "next": "s_house"}]},
  "s2b": {"title": "The House Called Burleson", "when": "October 1864", "image": "house", "stop": 2,
   "text": ["The brick house on Sycamore Street sits near the river. During the war it has been used as a command post. You stay outside. You do not repeat stories that famous generals slept here.", "From this ground the river is close."],
   "fact": "The National Register nomination says the house, known in wartime records as the Burleson house, served more than once as a command post for Federal and Confederate forces that occupied Decatur between 1862 and 1865. Legends that Sherman, Grant, or Albert Sidney Johnston occupied it cannot be substantiated.",
   "sources": ["nr-rhea"],
   "prompt": "The army is still outside the town. Where do you go?",
   "choices": [{"label": "Go to the Old State Bank", "next": "s2a"},
               {"label": "Wait and see whether the river crossing holds", "next": "s3"}]},
  "s_house": {"title": "A House from 1829", "when": "October 1864", "image": "house", "stop": 3,
   "text": ["The Dancy house, later called the Dancy-Polk House, was built in 1829. The city tour says Union forces used the site as headquarters. You look from a distance. The house is not yours to enter.", "Around it, the town is under fire."],
   "fact": "The National Register nomination says the Dancy-Polk House was built in 1829 and is one of two early homes in Decatur to survive the Civil War. The city tour says Union forces commandeered the site for headquarters.",
   "sources": ["nr-dancy", "old-decatur"],
   "prompt": "What do you do next?",
   "choices": [{"label": "Go toward the river defenses", "next": "s3"},
               {"label": "Stay outside and wait for news from the river", "next": "s3"}]},
  "s3": {"title": "The Garrison Holds", "when": "October 27–29, 1864", "image": "river", "stop": 8,
   "text": ["For several days the Union garrison holds the town. Fog covers the ground on one of those mornings. You hear that Black soldiers of the 14th United States Colored Troops have driven back Confederate guns. You do not put words in their mouths.", "Hood's army is short of food and shoes. Gunboats are on the river."],
   "fact": "The Encyclopedia of Alabama says Brigadier General Robert S. Granger held Decatur with about 3,000 men against Hood's army of about 23,000. The 14th United States Colored Troops, led by Colonel Thomas J. Morgan, drove back Confederate artillerymen and disabled two guns. Two U.S. Navy gunboats arrived. Confederate casualties were 450; U.S. losses were 155.",
   "sources": ["eoa-battle"],
   "prompt": "On October 29 the Confederate army begins to leave. What do you do?",
   "choices": [{"label": "Watch the army move west, away from this crossing", "next": "e_west"},
               {"label": "Walk back through town and count the buildings still standing", "next": "e_stand"}]},
 },
 "endings": {
  "e_west": {"title": "Ending: The Crossing Fails", "image": "river",
   "text": ["Hood's army leaves Decatur and moves west. The river here stays in Union hands. You are a fictional witness. The four days were real."],
   "history": ["The Encyclopedia of Alabama says Hood withdrew on October 29, 1864, and crossed the Tennessee River farther west at Tuscumbia, where Muscle Shoals kept federal gunboats farther off. The delay at Decatur contributed to his failure to retake Nashville. The American Battlefield Trust says the Decatur battlefield has lost its integrity: the ground is now the city."],
   "sources": ["eoa-battle", "abt-al"]},
  "e_stand": {"title": "Ending: What the Sources Say Survived", "image": "bank",
   "text": ["You walk the streets. Most of the town has been torn down for Union barracks and forts. A few buildings remain. The sources do not agree on the count, so you keep both numbers."],
   "history": ["The Encyclopedia of Alabama's Decatur article says all but three buildings were dismantled by federal forces. The same encyclopedia's Old State Bank article says the bank was one of only three buildings that survived. The city's Old Decatur tour says only four buildings were left standing. The National Register nomination for the Rhea-McEntire House says it was one of three. The game does not pick a single count."],
   "sources": ["eoa-decatur", "eoa-bank", "old-decatur", "nr-rhea"]},
 },
}

DEPOT = {1: "s1", 2: "s2b", 3: "s_house", 4: "s2a", 8: "s3"}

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
        "You have followed the Decatur tour, from the river landing and the houses that survived the war to Bank Street, the depot, the courthouse, Albany, Point Mallard, and the wildlife refuge.",
        "Tess Mabry and Cal Reed were fictional. The river, the bank, the battle of October 1864, the 1933 retrials, and the people named in the sources were real.",
    ],
    "cta": {"label": "Plan a visit: Decatur historic walking tours", "url": "https://www.decatur-al.gov/explore/things_to_do/museums_and_tours/historic_district_tours.php"},
}

story["route"] = tour_route()
for r in story["route"]:
    photo = PHOTOS.get(r["stop"])
    if photo:
        photo = dict(photo)
        photo["src"] = f"images/{r['stop']}.jpg"
        r["photo"] = photo

os.makedirs("stories", exist_ok=True)
with open("stories/decatur.json", "w") as f:
    json.dump(story, f, indent=1, ensure_ascii=False)
    f.write("\n")
print("wrote stories/decatur.json", "stops", len(story["route"]), "scenes", len(story["scenes"]))
