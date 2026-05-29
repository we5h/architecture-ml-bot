"""Создаёт 32 исходных документа по вселенной Star Wars в source_raw/."""
import os

os.makedirs("source_raw", exist_ok=True)

docs = {
"luke_skywalker": """# Luke Skywalker

Luke Skywalker is a farm boy from the desert planet Tatooine who becomes one of the
greatest Jedi in the galaxy. He is the son of Anakin Skywalker and the twin brother
of Leia Organa. Luke is trained in the ways of The Force first by Obi-Wan Kenobi and
later by the Jedi master Yoda on the swamp planet Dagobah.

Luke pilots an X-wing fighter for the Rebel Alliance and destroys the Death Star by
using The Force to guide his shot. He wields a blue lightsaber that once belonged to
his father. Over time Luke confronts Darth Vader and learns that Vader is his father.
Luke refuses to join the dark side and helps redeem his father, contributing to the
fall of the Galactic Empire.""",

"darth_vader": """# Darth Vader

Darth Vader is a Sith Lord and the primary enforcer of the Galactic Empire. He was
once the Jedi knight Anakin Skywalker before turning to the dark side of The Force
under the influence of Emperor Palpatine. After a duel on the volcanic planet
Mustafar, Anakin was gravely wounded and rebuilt as a cyborg encased in black armor.

Darth Vader wields a red lightsaber and commands the Imperial fleet from a Star
Destroyer. He is feared across the galaxy for his ruthless use of The Force,
including the ability to choke enemies from a distance. Vader is the father of Luke
Skywalker and Leia Organa. In his final act he turns against Emperor Palpatine to
save his son.""",

"leia_organa": """# Leia Organa

Leia Organa is a princess of the planet Alderaan and a leader of the Rebel Alliance.
She is the daughter of Anakin Skywalker and the twin sister of Luke Skywalker, though
she was raised separately. Leia is strong-willed, diplomatic, and a skilled
strategist in the fight against the Galactic Empire.

Leia is captured aboard the Death Star but is rescued by Luke Skywalker, Han Solo,
and Chewbacca. She later commands rebel forces and is sensitive to The Force,
although she does not train as a Jedi in her early years. Leia plays a central role
in coordinating the Rebel Alliance against the Empire.""",

"han_solo": """# Han Solo

Han Solo is a smuggler and captain of the Millennium Falcon, the fastest ship in the
galaxy. Initially motivated by money, he joins the Rebel Alliance after helping Luke
Skywalker and Obi-Wan Kenobi reach the planet Alderaan. His co-pilot is the Wookiee
Chewbacca, his loyal companion.

Han Solo carries a blaster and is known for his quick wit and improvisation. He owes
a debt to the Hutt crime lord Jabba. Han is eventually frozen in carbonite by Darth
Vader on Cloud City and later rescued by his friends. He becomes a respected general
in the Rebel Alliance.""",

"obiwan_kenobi": """# Obi-Wan Kenobi

Obi-Wan Kenobi is a wise Jedi master who trains both Anakin Skywalker and later Luke
Skywalker. As a Padawan he studied under Qui-Gon Jinn. Obi-Wan is a master of
lightsaber combat and a strong user of The Force on the side of the light.

After Anakin turns to the dark side and becomes Darth Vader, Obi-Wan goes into hiding
on the desert planet Tatooine, watching over young Luke. He gives Luke his first
lightsaber and begins his Jedi training before sacrificing himself in a duel against
Vader aboard the Death Star.""",

"yoda": """# Yoda

Yoda is one of the oldest and most powerful Jedi masters in the galaxy, serving on the
Jedi Council for centuries. Despite his small size, he is a formidable warrior and an
unmatched teacher of The Force. He speaks in a distinctive reversed manner.

After the rise of the Galactic Empire, Yoda goes into exile on the swamp planet
Dagobah. There he trains Luke Skywalker in the ways of the Jedi, teaching him to feel
The Force and resist the temptations of the dark side. Yoda emphasizes patience,
discipline, and inner peace.""",

"palpatine": """# Emperor Palpatine

Emperor Palpatine, also known as Darth Sidious, is the Sith Lord who orchestrates the
fall of the Galactic Republic and establishes the Galactic Empire. He manipulates
political conflicts and the Trade Federation to gain emergency powers, eventually
declaring himself Emperor.

Palpatine seduces Anakin Skywalker to the dark side, transforming him into Darth
Vader. As a master of the dark side of The Force, Palpatine can unleash devastating
force lightning. He rules the Empire from the capital planet Coruscant until he is
betrayed by Darth Vader and destroyed aboard the second Death Star.""",

"chewbacca": """# Chewbacca

Chewbacca is a Wookiee warrior from the forest planet Kashyyyk and the loyal co-pilot
of Han Solo aboard the Millennium Falcon. Wookiees are tall, strong, and covered in
fur, known for their loyalty and fierce strength in battle.

Chewbacca fights alongside the Rebel Alliance against the Galactic Empire. He is
skilled with a bowcaster weapon and capable of repairing the Millennium Falcon's
hyperdrive. His friendship with Han Solo is one of the strongest bonds in the galaxy,
and he is a trusted member of the rebel crew.""",

"tatooine": """# Tatooine

Tatooine is a harsh desert planet orbiting twin suns on the Outer Rim of the galaxy.
It is the homeworld of Luke Skywalker and the place where Anakin Skywalker spent his
childhood. The planet is covered in sand dunes and populated by moisture farmers,
smugglers, and criminals.

Tatooine is controlled in part by the Hutt crime lord Jabba, who runs his operations
from a desert palace. The scavenger Jawa species roams the deserts collecting droids
and scrap. Despite its remoteness, Tatooine plays a key role in the story of the
Jedi and the Rebel Alliance.""",

"coruscant": """# Coruscant

Coruscant is a city-planet at the center of the galaxy, entirely covered by a single
sprawling metropolis. It serves as the capital of both the Galactic Republic and
later the Galactic Empire. The towers of Coruscant rise high above the surface, and
its skies are filled with constant traffic.

The Jedi Order maintains its grand temple on Coruscant, where the Jedi Council
governs the order. The Imperial Senate also meets here. Coruscant is the political
heart of the galaxy and the seat of power for Emperor Palpatine.""",

"naboo": """# Naboo

Naboo is a lush green planet known for its rolling hills, lakes, and elegant
architecture. It is the homeworld of Padme Amidala and Emperor Palpatine. The planet
is home to two societies: the human Naboo who live in cities, and the underwater
Gungan civilization.

Naboo becomes a flashpoint when the Trade Federation blockades and invades it,
triggering events that lead to the rise of Palpatine. The Jedi Qui-Gon Jinn and
Obi-Wan Kenobi defend Naboo and there discover young Anakin Skywalker.""",

"hoth": """# Hoth

Hoth is a remote ice planet in the Outer Rim, covered entirely in snow and glaciers.
Its surface is freezing and inhospitable, home to dangerous creatures such as the
wampa. The Rebel Alliance establishes a hidden base called Echo Base on Hoth.

The Galactic Empire discovers the rebel presence and launches a massive assault using
walkers. The Battle of Hoth forces the Rebel Alliance to evacuate. Luke Skywalker
fights here before traveling to Dagobah to train with Yoda.""",

"dagobah": """# Dagobah

Dagobah is a remote swamp planet shrouded in mist and dense vegetation. It is strong
in The Force and serves as the hiding place of Jedi master Yoda after the fall of the
Galactic Republic. The planet teems with strange creatures and is difficult to
navigate.

Luke Skywalker travels to Dagobah to be trained by Yoda in the ways of the Jedi.
There he learns to sense and channel The Force. A cave on Dagobah is strong with the
dark side, and Luke faces a vision of Darth Vader within it as a test.""",

"death_star": """# Death Star

The Death Star is a moon-sized space station and superweapon built by the Galactic
Empire. It is capable of destroying an entire planet with a single blast from its
superlaser. The Empire uses it to spread fear across the galaxy and to crush the
Rebel Alliance.

The first Death Star destroys the planet Alderaan before being destroyed by Luke
Skywalker, who fires a precise shot guided by The Force into a small thermal exhaust
port. A second, larger Death Star is later built but is also destroyed by the Rebel
Alliance near the forest moon of Endor.""",

"lightsaber": """# Lightsaber

A lightsaber is the iconic weapon of the Jedi and the Sith. It consists of a hilt
that projects a blade of pure plasma energy, powered by a kyber crystal. Lightsabers
can cut through almost any material and deflect blaster bolts.

Jedi typically wield blue or green lightsabers, reflecting their connection to the
light side of The Force, while Sith such as Darth Vader use red blades. Mastery of
the lightsaber requires deep training and a strong connection to The Force. Luke
Skywalker inherits his father's blue lightsaber from Obi-Wan Kenobi.""",

"the_force": """# The Force

The Force is an energy field that binds the galaxy together and flows through all
living things. Those sensitive to The Force can learn to sense events, move objects,
and influence minds. The Force has two aspects: the light side, embraced by the Jedi,
and the dark side, used by the Sith.

The Jedi train to use The Force for knowledge and defense, never for aggression.
The Sith, including Darth Vader and Emperor Palpatine, draw power from the dark side
through anger and fear. Balance in The Force is a central theme of the galaxy's
history.""",

"millennium_falcon": """# Millennium Falcon

The Millennium Falcon is a modified light freighter and one of the fastest ships in
the galaxy. It is captained by the smuggler Han Solo, with the Wookiee Chewbacca as
co-pilot. Though it looks worn and battered, the Falcon hides powerful engines and a
fast hyperdrive.

The Millennium Falcon plays a crucial role in the Rebel Alliance's victories. It
helps destroy both the first and second Death Star. The ship is famous for completing
the Kessel Run in record time and for repeatedly escaping the Galactic Empire.""",

"jedi": """# Jedi

The Jedi are an ancient order of peacekeepers who use the light side of The Force to
protect the galaxy. They value wisdom, discipline, and compassion. Jedi train from
childhood, beginning as a Padawan under the guidance of a Jedi master.

The Jedi Order is governed by the Jedi Council and based in a temple on Coruscant.
Jedi wield lightsabers and act as guardians of the Galactic Republic. After Order 66,
the Galactic Empire nearly wipes out the Jedi, leaving only a few survivors such as
Yoda and Obi-Wan Kenobi.""",

"sith": """# Sith

The Sith are wielders of the dark side of The Force and the ancient enemies of the
Jedi. They draw their power from emotions such as anger, fear, and hatred. The Sith
follow the Rule of Two: there are always a master and an apprentice.

Notable Sith include Emperor Palpatine, also known as Darth Sidious, and his
apprentice Darth Vader. The Sith seek to dominate the galaxy and destroy the Jedi
Order. Their lightsabers are traditionally red. The conflict between the Sith and the
Jedi shapes the fate of the galaxy.""",

"galactic_empire": """# Galactic Empire

The Galactic Empire is the authoritarian regime established by Emperor Palpatine after
the fall of the Galactic Republic. It rules through fear, backed by a massive military
of stormtroopers, Star Destroyers, and superweapons like the Death Star.

The Empire is opposed by the Rebel Alliance, which fights to restore freedom to the
galaxy. Darth Vader serves as the Empire's chief enforcer. The Empire controls the
galaxy from Coruscant until its defeat at the Battle of Endor, where the second Death
Star is destroyed and Emperor Palpatine is killed.""",

"rebel_alliance": """# Rebel Alliance

The Rebel Alliance is a coalition of freedom fighters opposing the tyranny of the
Galactic Empire. Led by figures such as Leia Organa, the Alliance unites planets,
soldiers, and pilots who refuse to submit to Imperial rule.

The Rebel Alliance fights key battles including the destruction of the first Death
Star and the Battle of Hoth. Pilots fly X-wing fighters against Imperial TIE
fighters. The Alliance ultimately triumphs at the Battle of Endor, destroying the
second Death Star and breaking the power of the Galactic Empire.""",

"stormtrooper": """# Stormtrooper

Stormtroopers are the iconic soldiers of the Galactic Empire, clad in white armor and
armed with blasters. They serve as the Empire's main ground force, enforcing Imperial
rule across the galaxy and hunting down members of the Rebel Alliance.

Stormtroopers are deployed from Star Destroyers and operate under the command of
Imperial officers and Darth Vader. Although numerous and disciplined, they are often
portrayed as poor marksmen. They participate in major engagements including the
assault on Hoth.""",

"anakin_skywalker": """# Anakin Skywalker

Anakin Skywalker is a gifted Jedi knight who later falls to the dark side and becomes
Darth Vader. Born on the desert planet Tatooine, he is discovered as a young slave by
Qui-Gon Jinn and trained by Obi-Wan Kenobi. Anakin is considered the Chosen One,
prophesied to bring balance to The Force.

Anakin marries Padme Amidala in secret. His fear of losing her makes him vulnerable
to manipulation by Emperor Palpatine, who turns him to the dark side. After a duel
with Obi-Wan on Mustafar, Anakin is rebuilt as Darth Vader. He is the father of Luke
Skywalker and Leia Organa.""",

"padme_amidala": """# Padme Amidala

Padme Amidala is the queen and later senator of the planet Naboo. She is a skilled
diplomat and a courageous leader who opposes corruption in the Galactic Senate. She
secretly marries Anakin Skywalker, against the rules of the Jedi Order.

Padme works to preserve democracy as the Galactic Republic slides toward becoming the
Galactic Empire under Palpatine. She is the mother of Luke Skywalker and Leia Organa.
Her relationship with Anakin and her ideals play an important role in the fate of the
galaxy.""",

"boba_fett": """# Boba Fett

Boba Fett is one of the most feared bounty hunters in the galaxy. He wears
Mandalorian armor equipped with weapons, a jetpack, and tracking gear. He is hired by
Darth Vader to track the Millennium Falcon and capture Han Solo.

Boba Fett delivers the carbonite-frozen Han Solo to the Hutt crime lord Jabba on
Tatooine. A man of few words, Boba Fett is known for his efficiency and ruthlessness.
He operates outside the conflict between the Galactic Empire and the Rebel Alliance,
working for whoever pays.""",

"jabba": """# Jabba the Hutt

Jabba is a powerful Hutt crime lord who controls criminal operations on the desert
planet Tatooine. The Hutt species are large, slug-like beings known for their greed
and influence over smuggling, gambling, and bounty hunting throughout the Outer Rim.

Jabba places a bounty on Han Solo, who owes him a debt. He keeps the carbonite-frozen
Han Solo as a trophy in his palace. Luke Skywalker, Leia Organa, and their allies
infiltrate Jabba's palace to rescue Han, ultimately defeating the crime lord.""",

"x_wing": """# X-wing

The X-wing is a versatile starfighter used by the Rebel Alliance. Named for its
distinctive wings that split into an X shape during combat, it is fast, maneuverable,
and equipped with laser cannons and proton torpedoes. It carries an astromech droid
for navigation and repairs.

Luke Skywalker pilots an X-wing in the assault on the first Death Star, firing the
shot that destroys the station. X-wings form the backbone of the Rebel Alliance's
starfighter forces in their battles against the Galactic Empire's TIE fighters.""",

"hyperdrive": """# Hyperdrive

A hyperdrive is the propulsion system that allows starships to travel faster than
light by entering hyperspace. It enables ships to cross vast distances between star
systems in a short time, making galactic travel and warfare possible.

The Millennium Falcon is famous for its fast modified hyperdrive, which allows it to
outrun the Galactic Empire. A malfunctioning hyperdrive once forced Han Solo to
evade Imperial Star Destroyers manually near the planet Hoth. Hyperdrive technology
is essential to the conflicts that span the galaxy.""",

"mustafar": """# Mustafar

Mustafar is a volcanic planet covered in rivers of molten lava and blackened rock. It
is a hot, hostile world used by the Galactic Empire and the Sith. The planet is
infamous as the site of the duel between Obi-Wan Kenobi and Anakin Skywalker.

On Mustafar, Anakin Skywalker is gravely wounded and burned, leading to his
transformation into the armored Darth Vader. The planet later becomes a stronghold
associated with Darth Vader. Its fiery landscape symbolizes Anakin's fall to the dark
side of The Force.""",

"endor": """# Endor

Endor is a forest moon covered in dense woodland and inhabited by the Ewok species,
small furry creatures who live in tree villages. The moon orbits a gas giant and is
chosen by the Galactic Empire as the site for the shield generator protecting the
second Death Star.

The Battle of Endor takes place here, where the Rebel Alliance, aided by the Ewoks,
destroys the shield generator. This allows rebel ships to destroy the second Death
Star. The battle marks the decisive defeat of the Galactic Empire.""",

"kamino": """# Kamino

Kamino is an ocean planet covered entirely by water, with cities built on stilts
above the waves. It is famous for its advanced cloning technology. The Kaminoans are
tall, elegant beings who are masters of genetic engineering.

On Kamino, a secret clone army is created, ostensibly for the Galactic Republic. These
clone troopers later become the soldiers who serve the Republic and then the Galactic
Empire. The discovery of the cloning operation on Kamino is a turning point in the
events leading to galactic war.""",

"darth_maul": """# Darth Maul

Darth Maul is a Sith Lord and apprentice to Darth Sidious, also known as Palpatine.
He is recognizable by his red and black tattooed face and horns. Maul is a deadly
warrior who wields a double-bladed lightsaber, making him a formidable opponent.

Darth Maul is sent to hunt down Qui-Gon Jinn and Obi-Wan Kenobi. He duels them on the
planet Naboo, killing Qui-Gon before being defeated by Obi-Wan. Driven by the dark
side of The Force, Maul represents the return of the Sith threat to the Jedi Order.""",
}

for name, content in docs.items():
    with open(f"source_raw/{name}.md", "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

print(f"Создано исходных документов: {len(docs)}")
