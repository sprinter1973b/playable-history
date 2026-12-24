# Decatur, Alabama walking and driving tour.
# Blurbs use only facts from the cited sources. Quiz: (question, [options], answer index).
# sources listed here must exist in build_story.SRC.
# GPS is WGS84. maps is "lat,lon" so Google Maps opens the pin, not a guessed address.

T = [
(1, "Rhodes Ferry Park", "100 Market Street NE · 34.613673, -86.979701",
 "The National Park Service lists this park at 100 Market Street NE as a historic site on the Trail of Tears National Historic Trail. The city of Decatur's Old Decatur tour says the settlement was first called Rhodes Ferry Landing, after Dr. Henry W. Rhodes, who operated the ferry across the Tennessee River, and that the city was renamed Decatur in 1821 for Commodore Stephen Decatur and incorporated in 1826. The Encyclopedia of Alabama dates the name to June 16, 1820, and the incorporation to 1826. The Park Service writes that 2,300 Cherokee passed through Decatur in 1837 and 1838, arriving on steamboats and flatboats, then boarding train cars for Tuscumbia Landing, the only railway used in Indian removal. The park page, updated May 12, 2026, says the site is currently closed. Check with the city before you go.",
 ["How many Cherokee does the National Park Service say passed through Decatur in 1837 and 1838?",
  ["About 2,300", "About 200", "None; the railroad was not used"], 0],
 ["nps-rhodes", "old-decatur", "eoa-decatur", "nps-tcd"]),

(2, "Rhea-Burleson-McEntire House", "120 Sycamore Street · 34.617220, -86.984720",
 "The National Register nomination describes a two-story brick house facing Sycamore Street, about a hundred yards south of the Tennessee River, with a mid-19th-century cast-iron fence. It was built for merchant John S. Rhea. During the Civil War it was known as the Burleson house and served more than once as a command post for Federal and Confederate forces that occupied Decatur between 1862 and 1865. The nomination says legends that Sherman, Grant, or Albert Sidney Johnston stayed here cannot be substantiated. It calls the house one of three buildings that survived the Civil War destruction of Decatur. The Historic American Buildings Survey dates initial construction to 1832; the National Register lists 1836. The house is private. Please view it from the street.",
 ["What does the National Register nomination say this house was used for during the Civil War?",
  ["A command post for occupying forces", "The county courthouse", "A railroad depot"], 0],
 ["nr-rhea", "habs-rhea"]),

(3, "Dancy-Polk House", "901 Railroad Street NW · 34.614765, -86.985125",
 "The National Register nomination lists this house at 901 Railroad Street NW, built in 1829 for Colonel Francis Dancy, and calls it the oldest remaining structure in Decatur and one of two early homes to survive the Civil War. The city tour says it was later the Polk Hotel, a stop for railroad travelers, and that Union forces used the site as headquarters. The house is private. The city tour says it can be seen from the west end of the Old State Bank parking lot, and from a pedestrian bridge over the railroad tracks.",
 ["In what year was the Dancy-Polk House built?",
  ["1829", "1864", "1905"], 0],
 ["nr-dancy", "old-decatur"]),

(4, "Old State Bank", "925 Bank Street NE · 34.614314, -86.983646",
 "The National Register listing and the city tour place the Old State Bank at 925 Bank Street NE. The Encyclopedia of Alabama gives 952 Bank Street NE. The branch of the Bank of the State of Alabama opened here on July 29, 1833. The Encyclopedia of Alabama says the building is believed to be the oldest surviving bank building in Alabama, with five stone columns, and that most of the construction was done by enslaved workers from the plantation of James Fennell. It served as a Union field hospital, storehouse, and headquarters. The encyclopedia says it was one of only three buildings that survived the war; the city tour says four. It was listed on the National Register in 1972 and opened as a museum in 1984. The city says the museum is closed for structural renovations, with no completion date announced.",
 ["When did the Decatur branch of the state bank open?",
  ["July 29, 1833", "October 26, 1864", "March 27, 1933"], 0],
 ["eoa-bank", "old-decatur", "nr-bank", "city-bank"]),

(5, "Historic Bank Street", "Bank Street NE · 34.613313, -86.984424",
 "The city of Decatur's Old Decatur tour describes Historic Bank Street as mostly late-19th and early-20th-century buildings, rebuilt after fires that destroyed earlier downtown buildings. The tour asks visitors to notice remnants of bricks and rails down the center of the street, where trolleys once connected the downtowns of Old Decatur and Albany. Buildings on this street are privately owned unless a sign says otherwise.",
 ["What does the city tour say once ran down the center of Bank Street?",
  ["Trolleys connecting Old Decatur and Albany", "A canal from the Tennessee River", "The Tuscumbia railroad's only track"], 0],
 ["old-decatur"]),

(6, "Carnegie Visual Arts Center", "207 Church Street NE · 34.611649, -86.982049",
 "The Encyclopedia of Alabama says the Carnegie Library of Decatur opened in 1904, cost $8,500, and served as the city's public library until 1973. It was later a children's library and then a youth center for First Baptist Church. After renovation, the Carnegie Visual Arts Center opened on April 11, 2003, in the Bank Street-Old Decatur Historic District. The city tour says the center is open to the public at no charge. Hours change; check before you visit.",
 ["What was this building before it became an arts center?",
  ["Decatur's Carnegie library", "The Old State Bank", "The Princess Theatre"], 0],
 ["eoa-carnegie", "old-decatur"]),

(7, "Decatur Union Depot", "701 Railroad Street NW · 34.613307, -86.986495",
 "The Encyclopedia of Alabama says the Southern Railway built this depot in 1905, most likely designed or overseen by Frank Pierce Milburn, and that it was called Union Depot because both the Southern Railway and the Louisville & Nashville used it. Passenger service lasted until 1979, when Amtrak ended the Floridian. The building was listed on the National Register in 1980, renovated, and dedicated as a museum on March 26, 2016. The city tour notes that Decatur's railroad history reaches back to the 1830s and the Tuscumbia, Courtland and Decatur Railroad. The encyclopedia lists the museum at 701 Railroad Street NW, with free admission.",
 ["Why was the 1905 depot called a union depot?",
  ["Two railroads used it", "It was built by the Union army", "It joined Decatur and Albany in 1927"], 0],
 ["eoa-depot", "old-decatur", "nr-depot"]),

(8, "Battle of Decatur riverfront", "Tennessee River railroad crossing · 34.619312, -86.979282",
 "The Encyclopedia of Alabama dates the Battle of Decatur to October 26–29, 1864. Confederate general John Bell Hood tried to cross the Tennessee River here during the Franklin-Nashville Campaign. Brigadier General Robert S. Granger held the town with about 3,000 men against Hood's army, which the encyclopedia puts at 23,000. The 14th United States Colored Troops, led by Colonel Thomas J. Morgan, drove back Confederate artillerymen and disabled two guns. Two U.S. Navy gunboats arrived. Hood withdrew on October 29 and crossed farther west at Tuscumbia. The encyclopedia gives Confederate casualties as 450 and U.S. losses as 155, and says the delay contributed to Hood's failure to retake Nashville. The American Battlefield Trust classifies the Decatur battlefield as having lost its integrity: the fighting ground is now city streets. This pin is the river crossing, not a surviving fort.",
 ["What did Hood's army fail to do at Decatur in October 1864?",
  ["Cross the Tennessee River", "Burn the Old State Bank", "Capture Nashville that same week"], 0],
 ["eoa-battle", "abt-tour", "abt-al"]),

(9, "Morgan County Courthouse", "302 Lee Street NE · 34.606842, -86.985705",
 "The present courthouse at 302 Lee Street NE was built in 1975–1976. The city's Designing Decatur booklet says the previous courthouse, built in 1928, was demolished in 1976, and that the Scottsboro Boys retrial was held in that earlier building. The Famous Trials chronology says Haywood Patterson's second trial began in Decatur on March 27, 1933, before Judge James Horton, after the U.S. Supreme Court in Powell v. Alabama ordered new trials. A jury convicted Patterson on April 9, 1933. On June 22, 1933, Horton set the conviction aside and granted a new trial. Later trials were held under Judge William Callahan. In 1935 the Supreme Court overturned convictions because African Americans had been excluded from the juries. The first trials, in 1931, were in Scottsboro, not Decatur. The county said the courthouse would close for renovations starting February 16, 2026.",
 ["Where were the 1933 Scottsboro Boys retrials held?",
  ["In the Morgan County courthouse that stood here before 1976", "In the Old State Bank", "In Scottsboro only"], 0],
 ["designing", "sb-chron", "courthouse-close", "alacourt"]),

(10, "Delano Park", "825 Gordon Drive SE · 34.598133, -86.977204",
 "The city's Albany tour says the Decatur Land Improvement and Furnace Company hired landscape architect Nathan Franklin Barrett to plan New Decatur, and that this park was created in 1887 as the center of that plan. Stone structures from the 1930s were designed by Carolyn Cortner Smith, described as Alabama's first woman architect. The park was later named for Franklin Delano Roosevelt. The tour says the garden was rebuilt in the early 2000s. New Decatur was renamed Albany in 1916. The Encyclopedia of Alabama says the legislature merged Albany and Decatur in 1927.",
 ["What town was this park planned for in 1887?",
  ["New Decatur, later called Albany", "Somerville", "Tuscumbia"], 0],
 ["albany", "eoa-decatur"]),

(11, "Second Avenue, Albany", "Second Avenue NE · 34.604608, -86.984658",
 "The Albany tour says New Decatur's main commercial street was 2nd Avenue, and that Decatur and Albany were separate towns, divided by Lee Street, until the legislature merged them in 1927. The united city then had a population of between 7,000 and 8,000. The tour says Second Avenue remains a retail street of shops and restaurants, and that many original buildings housed hotels and stores with living quarters above. The Encyclopedia of Alabama says New Decatur was promoted from 1886 by the Decatur Land, Improvement, and Furnace Company, and that residents voted in September 1916 to change the name to Albany.",
 ["When did the Alabama legislature merge Albany and Decatur?",
  ["1927", "1864", "1970"], 0],
 ["albany", "eoa-decatur"]),

(12, "Princess Theatre", "112 Second Avenue NE · 34.604608, -86.984658",
 "The Princess Theatre's own site gives the address as 112 Second Avenue NE. The city of Decatur says the building was built in 1887 as a horse stable for the Casa Grande Hotel and became a theatre in 1919. The city's Albany tour says it opened as a silent-film and vaudeville house, received an Art Deco look in a 1941 facelift, and has a marquee with more than 3,000 feet of neon tubing. The city bought the closed movie house in 1978. After renovation it reopened in 1983 as a performing-arts center. The Encyclopedia of Alabama also dates the theatre conversion to 1919.",
 ["What was the Princess Theatre building before it became a theatre?",
  ["A livery stable for the Casa Grande Hotel", "The county courthouse", "A Carnegie library"], 0],
 ["princess", "city-princess", "albany", "eoa-decatur"]),

(13, "Point Mallard Park", "Point Mallard Drive SE · 34.592532, -86.955305",
 "The Encyclopedia of Alabama calls Point Mallard one of Alabama's largest recreational facilities and says the park includes the J. Gilmer Blackburn Aquatic Center. Designing Decatur says former mayor J. Gilmer Blackburn wanted a wave pool after seeing wave-making pools in Germany, that the Point Mallard Authority formed in 1967, and that the wave pool opened in August 1970, a year after the first U.S. wave pool opened in Tempe, Arizona. The Decatur Daily says the water park opened to the public on August 8, 1970, on land the Tennessee Valley Authority had held. The park hosts the Alabama Jubilee Hot Air Balloon Classic. This stop is a drive from downtown.",
 ["When did the Point Mallard water park open?",
  ["August 1970", "July 1938", "October 1864"], 0],
 ["eoa-decatur", "designing", "daily-mallard", "parks-mallard"]),

(14, "Wheeler National Wildlife Refuge", "3121 Visitor Center Road · 34.548000, -86.950500",
 "The U.S. Fish and Wildlife Service says President Franklin D. Roosevelt established Wheeler National Wildlife Refuge on July 7, 1938, as a refuge and breeding ground for migratory birds. It was the first refuge placed on a hydroelectric reservoir. The refuge covers about 35,000 acres and supports more than 295 bird species, including sandhill cranes and a small number of whooping cranes. The visitor center is at 3121 Visitor Center Road, Decatur. A Fish and Wildlife Service winter birding guide gives the visitor-center coordinates as 34.5480, -86.9505. Hours change with the season. This stop is a drive from downtown.",
 ["When was Wheeler National Wildlife Refuge established?",
  ["July 7, 1938", "August 8, 1970", "July 29, 1833"], 0],
 ["fws-about", "fws-refuge", "fws-birds", "eo-7926"]),
]

def route():
    out = []
    for n, name, addr, blurb, q, sources in T:
        latlon = addr.split("·")[-1].strip()
        out.append({
            "stop": n, "name": name, "address": addr, "maps": latlon.replace(" ", ""),
            "blurb": blurb, "sources": sources,
            "quiz": {"q": q[0], "options": q[1], "answer": q[2]},
            "photo": None,
        })
    return out
