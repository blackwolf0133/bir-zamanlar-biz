"""İlk anıları episodes/ klasörüne yazar (bir kez çalıştırılır). Sonrakileri senarist görevi elle ekler."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADAM = "a tired man in his mid thirties with short messy dark brown hair, light stubble and a dark green hoodie"
KADIN = "a woman in her early thirties with long wavy dark brown hair, a mustard yellow knitted sweater and jeans"
BABA = "a kind father in his late thirties with a thick black mustache and short black hair"
ANNE = "a warm smiling mother in her thirties with dark hair in a loose bun"
NINE = "a sweet chubby grandmother in her seventies with a white headscarf tied under the chin, a long floral skirt and a knitted vest"
DEDE = "a cheerful thin grandfather in his seventies with a white mustache, a flat cap and a grey wool vest"
ETIKET = "#birzamanlarbiz"
CAGRI = "Seninle birlikte özleyecek arkadaşına gönder 🤍"


def cocuk(kiyafet):
    return f"a cheerful six-year-old boy with short black hair wearing {kiyafet}"


def kiz(kiyafet):
    return f"a cheerful six-year-old girl with two black braided pigtails wearing {kiyafet}"


ANILAR = [
    dict(id="001", slug="soba_kestane", title="Sobanın başında kestane", mevsim="kis", seed=4242,
         baslik=["Bazı kışlar", "sobanın başında kaldı..."],
         caption="Sobanın üstünde kestane pişerken evin kokusunu hatırlıyor musun? 🌰\n\n" + CAGRI,
         hashtags=["#nostalji", "#çocukluk", "#soba", "#90lar", ETIKET], scenes=None),  # çizimleri hazır
    dict(id="002", slug="eve_gel", title="Annem pencereden seslenirdi", mevsim="yaz", seed=5102,
         baslik=["Annem pencereden", "\"Eve gel!\" diye seslenirdi..."],
         caption="Akşam ezanı okununca oyun biterdi. Senin annen de pencereden seslenir miydi? 🏠\n\n" + CAGRI,
         hashtags=["#nostalji", "#mahalle", "#çocukluk", "#90lar", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a faded yellow t-shirt, blue shorts and scuffed sneakers"),
                     "ANNE": ANNE + ", wearing a floral house dress and an apron", "BABA": BABA + ", wearing a light short-sleeved shirt"},
         scenes=[
             ("s", "Dusk in a modern city street, {ADAM} walks home alone carrying a laptop bag, he stops and looks at an empty quiet side street with parked cars, orange street lamps, nostalgic sad look."),
             ("s", "Close-up of {ADAM} looking up at the lit window of an old apartment building at dusk, soft orange light, thoughtful eyes."),
             ("g", "A 1990s Turkish neighborhood street at golden sunset, low old apartment buildings with balconies and laundry lines, {COCUK} and three other kids play football on the street, two stones as goal posts, joyful running, warm orange sky."),
             ("g", "{COCUK} kicks a worn leather football with a big happy laugh, dust flying, golden sunset light, old neighborhood street with a small grocery shop in the background."),
             ("g", "{ANNE} leans out of the open window of a second floor apartment with flower pots, waving her hand and calling, golden evening light, laundry line beside the window."),
             ("g", "{COCUK} runs happily up the old staircase of a 1990s apartment building, sweaty hair, holding the worn football under his arm, warm light from the landing window."),
             ("g", "A 1990s Turkish family dinner on a round low table in a cozy living room, {BABA}, {ANNE} and {COCUK} eating together, bowls of lentil soup, bread, a salad plate, warm lamp light, the old bulky tube television in the corner."),
             ("s", "Night, {ADAM} sits alone at a small modern kitchen table eating instant noodles from a cup, his phone face down, a quiet small smile, city lights outside the window."),
         ]),
    dict(id="003", slug="bayram_sabahi", title="Bayram sabahı", mevsim="kis", seed=6203,
         baslik=["Yeni ayakkabılarla uyurduk,", "bayram sabahı gelsin diye..."],
         caption="Bayram sabahının o heyecanı... Sen de yeni ayakkabılarınla mı uyurdun? 👟\n\n" + CAGRI,
         hashtags=["#nostalji", "#bayram", "#çocukluk", "#harçlık", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a little white shirt with a small clip-on bow tie and grey trousers"),
                     "DEDE": DEDE, "NINE": NINE},
         scenes=[
             ("s", "{ADAM} stands in a modern shoe store at night holding a new pair of shiny black shoes in his hands, looking at them with a nostalgic half smile, bright shelves of shoes around."),
             ("s", "Close-up of a new shoe box with tissue paper and a pair of small shiny black children's shoes inside, soft light."),
             ("g", "Night in a 1990s child's bedroom, {COCUK} sleeps in a small bed happily hugging a shoe box with new shiny black shoes, his new holiday clothes neatly laid on a chair, moonlight through lace curtains."),
             ("g", "Morning holiday visit in a 1990s Turkish living room, {COCUK} kisses the hand of {DEDE} and touches it to his forehead, {DEDE} smiles warmly, sunlight through lace curtains, a crystal candy bowl on the coffee table."),
             ("g", "{DEDE} puts a shiny coin and a folded banknote into the small hand of {COCUK}, the boy's eyes are wide with joy, warm morning light."),
             ("g", "{NINE} holds out a crystal bowl full of colorful wrapped candies and Turkish delight to {COCUK}, the boy picks a candy with a big grin, cozy living room with a patterned carpet."),
             ("g", "{COCUK} runs happily down a sunny 1990s neighborhood street in his new shiny black shoes and white shirt, holding his coins, other buildings decorated, bright morning."),
             ("s", "{ADAM} sits on a bench in a modern city at night, wearing new shiny black shoes, looking at a single wrapped candy in his palm, gentle smile, quiet street lights."),
         ]),
    dict(id="004", slug="koyde_yaz", title="Ninemin köyünde yaz", mevsim="yaz", seed=7304,
         baslik=["Yaz tatili demek", "ninemin köyü demekti..."],
         caption="Çeşmede serinleyen karpuz, damda yıldızlar... Senin de bir köyün var mıydı? 🍉\n\n" + CAGRI,
         hashtags=["#nostalji", "#köy", "#yaztatili", "#nine", ETIKET],
         characters={"KADIN": KADIN, "KIZ": kiz("a light blue summer dress with small white flowers and sandals"), "NINE": NINE},
         scenes=[
             ("s", "{KADIN} stands at a busy modern supermarket fruit stand at night holding a whole watermelon, looking at it with a nostalgic soft smile, bright fluorescent lights."),
             ("s", "Close-up of {KADIN} gently knocking on the watermelon with her knuckles to listen, eyes closed, a small smile."),
             ("g", "A sunny Anatolian village in summer, a stone house with a wooden balcony and a vine canopy, a stone water fountain in the garden, a big watermelon cooling in the fountain water, {KIZ} splashes water and laughs, bright blue sky."),
             ("g", "{NINE} cuts a big red watermelon on a low wooden table under a grape vine canopy, {KIZ} waits with big happy eyes, dappled sunlight, chickens in the garden."),
             ("g", "{KIZ} eats a big slice of watermelon, juice on her chin, sitting next to {NINE} on a wooden bench in a sunny village garden, laughing together."),
             ("g", "Summer night on a flat village rooftop, {KIZ} lies on a mattress under a mosquito net next to {NINE}, both looking up at a sky full of stars and the milky way, warm peaceful."),
             ("g", "{NINE} tells a story to {KIZ} on the rooftop at night, pointing up at the stars, a small oil lamp beside them, crickets, deep blue starry sky."),
             ("s", "Night, {KADIN} sits alone on a small modern apartment balcony eating a slice of watermelon, looking up at a city sky with only a few stars, gentle wistful smile."),
         ]),
    dict(id="005", slug="salcali_ekmek", title="Salçalı ekmek ve çizgi film", mevsim="kis", seed=8405,
         baslik=["Okuldan gelince", "salçalı ekmek ve çizgi film..."],
         caption="Annenin sürdüğü salçalı ekmeğin tadı hiçbir yerde yok. Sen hangisini severdin? 🍞\n\n" + CAGRI,
         hashtags=["#nostalji", "#salçalıekmek", "#çizgifilm", "#90lar", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a navy blue school uniform jacket with a white collar and a red school backpack"),
                     "ANNE": ANNE + ", wearing a beige knitted cardigan and a floral apron"},
         scenes=[
             ("s", "{ADAM} sits in a busy modern office at a desk eating a plastic-wrapped sandwich in front of a computer, gray light, tired nostalgic face."),
             ("s", "Close-up of {ADAM} looking at the dry sandwich in his hand with a sigh, office background blurred."),
             ("g", "Afternoon, {COCUK} opens the door of a cozy 1990s apartment, coming home from school with his red backpack, happy and hungry, warm hallway light."),
             ("g", "A cozy 1990s Turkish kitchen, {ANNE} spreads red tomato paste and butter on a thick slice of fresh bread with a knife, {COCUK} waits next to the counter on tiptoes, warm afternoon light, a tea kettle on the stove."),
             ("g", "{COCUK} takes a big bite of a slice of bread with red tomato paste, very happy, sitting on a floral sofa in a 1990s living room."),
             ("g", "{COCUK} sits on the carpet very close to an old bulky tube television, eating his bread and watching with wide excited eyes, the colorful glow of the screen on his face, lace-covered TV stand."),
             ("g", "{ANNE} sits on the sofa folding laundry and smiling at {COCUK} who is laughing at the television, warm cozy afternoon in a 1990s living room."),
             ("s", "Evening, {ADAM} at a modern kitchen counter spreads red tomato paste on a slice of bread with a knife, a gentle smile, soft warm light."),
         ]),
    dict(id="006", slug="kar_tatili", title="Kar tatili", mevsim="kis", seed=9506,
         baslik=["Radyoda", "\"Okullar tatil\" dediklerinde..."],
         caption="Kar tatili haberini duyduğun o sabahı hatırlıyor musun? ☃️\n\n" + CAGRI,
         hashtags=["#nostalji", "#kartatili", "#kardanadam", "#çocukluk", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a red knitted wool hat, a thick blue winter coat, a striped scarf and red mittens"),
                     "ANNE": ANNE + ", wearing a beige knitted cardigan", "BABA": BABA + ", wearing a brown sweater vest over a checked shirt"},
         scenes=[
             ("s", "Early morning, {ADAM} scrapes snow off the windshield of his car in a modern parking lot, cold blue light, falling snow, he pauses and looks at children's footprints in the snow."),
             ("s", "Close-up of {ADAM} breathing out a cloud of steam in the cold, looking toward the sound of children, nostalgic half smile."),
             ("g", "Early morning in a 1990s Turkish kitchen, {BABA} and {COCUK} in pajamas listen to an old radio on the table, the boy jumps with joy, {ANNE} laughs, snow falling heavily outside the window, warm light."),
             ("g", "{COCUK} builds a big snowman in a snowy 1990s apartment courtyard, a carrot nose, coal eyes, an old scarf, snowflakes falling, other low apartment buildings around."),
             ("g", "{COCUK} lies on his back in the deep snow making a snow angel, laughing, rosy cheeks, snowflakes falling."),
             ("g", "Wet red mittens and socks drying on top of a black cast-iron wood stove in a 1990s living room, {COCUK} with red cheeks sits next to the stove wrapped in a blanket holding a glass of hot tea, warm orange glow."),
             ("g", "{ANNE} gives {COCUK} a plate of hot fried dough balls with powdered sugar next to the warm stove, snow outside the window, cozy."),
             ("s", "{ADAM} stands in the snowy city park in the morning, a small snowman someone made is next to him, he gently fixes its carrot nose with a small smile."),
         ]),
    dict(id="007", slug="bakkal_ustu", title="Bakkala gönderilmek", mevsim="yaz", seed=1607,
         baslik=["\"Üstü senin\" dediğinde", "dünyalar bizim olurdu..."],
         caption="Bakkaldan para üstüyle ne alırdın? Sakız mı, gazoz mu? 🍬\n\n" + CAGRI,
         hashtags=["#nostalji", "#bakkal", "#çocukluk", "#mahalle", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a green t-shirt with a small rocket print, brown shorts and sandals"),
                     "ANNE": ANNE + ", wearing a floral house dress",
                     "BAKKAL": "a friendly bald grocer in his fifties with a gray mustache and a gray shop coat"},
         scenes=[
             ("s", "{ADAM} stands at a self-checkout machine in a big modern supermarket, bright cold lights, he looks at a bubble gum pack in his hand with a nostalgic smile."),
             ("s", "Close-up of a small pack of colorful bubble gum and a few coins in the palm of {ADAM}."),
             ("g", "In a 1990s Turkish apartment doorway, {ANNE} hands a folded banknote and a small paper list to {COCUK} and says something with a smile, sunny afternoon."),
             ("g", "{COCUK} walks proudly down a sunny 1990s neighborhood street toward a small corner grocery shop with crates of fruit outside, holding the money tightly."),
             ("g", "Inside a small 1990s neighborhood grocery store full of shelves, jars of candy and bread loaves, {BAKKAL} hands bread and a bottle of milk over the wooden counter to {COCUK}, smiling and winking."),
             ("g", "Close-up of {COCUK} looking at a glass jar full of colorful candies and bubble gums on the counter, holding a few coins, big excited eyes."),
             ("g", "{COCUK} walks home happily on the sunny street, chewing bubble gum and blowing a big pink bubble, carrying a bag with bread and milk."),
             ("s", "{ADAM} walks out of the modern supermarket at night, blowing a small pink bubble gum bubble, smiling to himself."),
         ]),
    dict(id="008", slug="babanin_donusu", title="Babamın eve dönüşü", mevsim="kis", seed=2708,
         baslik=["Kapıda babamın anahtar sesi", "en güzel sesti..."],
         caption="Baban eve gelince kapıya koşar mıydın? Elinde ne getirirdi? 🚪\n\n" + CAGRI,
         hashtags=["#nostalji", "#baba", "#çocukluk", "#aile", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a red and navy striped wool sweater"),
                     "BABA": BABA + ", wearing a dark winter coat and a checked scarf",
                     "ANNE": ANNE + ", wearing a beige knitted cardigan"},
         scenes=[
             ("s", "Night, {ADAM} opens the door of his quiet dark modern apartment with a key, holding a small grocery bag, nobody waiting, a lonely nostalgic look."),
             ("s", "Close-up of a key turning in a door lock, soft hallway light."),
             ("g", "Evening in a 1990s Turkish apartment, {COCUK} hears the door and jumps up from the carpet where he was drawing with crayons, very excited, warm lamp light."),
             ("g", "{BABA} comes in through the front door with snow on his shoulders, holding a paper bag of warm simit and a bag of tangerines, {COCUK} runs to hug his legs, warm hallway light."),
             ("g", "{BABA} lifts {COCUK} high into the air laughing in a cozy 1990s hallway, coats on a wooden hanger, warm light."),
             ("g", "{BABA}, {ANNE} and {COCUK} sit together on a floral sofa peeling tangerines, tangerine peels on a plate, a glass of tea on the coffee table, warm cozy evening, snow outside the window."),
             ("g", "{COCUK} falls asleep on the lap of {BABA} on the sofa, {BABA} gently strokes his hair, dim warm lamp light."),
             ("s", "{ADAM} sits alone in his modern living room peeling a tangerine, the phone on the table showing a call screen, he smiles gently as if about to call his father, warm lamp light."),
         ]),
    dict(id="009", slug="dedeyle_balik", title="Dedemle balık tutmak", mevsim="yaz", seed=3809,
         baslik=["Dedemle tuttuğumuz balıklar", "hep küçüktü, anılar büyük..."],
         caption="Deden sana hangi işi öğretti? Bizimki sabırla balık beklemekti 🎣\n\n" + CAGRI,
         hashtags=["#nostalji", "#dede", "#balıktutmak", "#çocukluk", ETIKET],
         characters={"ADAM": ADAM, "COCUK": cocuk("a white t-shirt, a little straw hat and blue shorts"), "DEDE": DEDE},
         scenes=[
             ("s", "{ADAM} walks along a modern city seaside promenade at sunset, he stops and watches an old man fishing at the railing, nostalgic soft look."),
             ("s", "Close-up of an old wooden fishing rod leaning on a railing with the sea and sunset behind it."),
             ("g", "Early morning on a small wooden pier at a calm lake in 1990s, {DEDE} and {COCUK} sit side by side holding simple fishing rods, misty water, soft golden sunrise."),
             ("g", "{DEDE} teaches {COCUK} how to put bait on a hook, the boy watches with great attention, a tin bait box between them on the pier, warm morning light."),
             ("g", "{COCUK} pulls up a tiny silver fish on his line, shouting with joy, {DEDE} laughs and claps, splashes of water, bright morning."),
             ("g", "{DEDE} and {COCUK} share simit and cheese from a cloth bundle and drink tea from a thermos cap on the pier, a small bucket with one tiny fish beside them, peaceful lake."),
             ("g", "{DEDE} and {COCUK} walk home along a dirt path by the lake, holding hands, fishing rods on their shoulders, golden afternoon light."),
             ("s", "{ADAM} sits on the seaside promenade next to the old fisherman, both holding fishing rods, sunset, calm sea, gentle smiles."),
         ]),
    dict(id="010", slug="pazar_kahvalti", title="Pazar sabahı kahvaltısı", mevsim="kis", seed=4910,
         baslik=["Pazar sabahları", "evimiz taze ekmek kokardı..."],
         caption="Pazar kahvaltısında herkes sofrada olurdu. Sizin sofranın vazgeçilmezi neydi? 🍳\n\n" + CAGRI,
         hashtags=["#nostalji", "#pazarkahvaltısı", "#aile", "#90lar", ETIKET],
         characters={"KADIN": KADIN, "KIZ": kiz("pink pajamas with small white stars"),
                     "BABA": BABA + ", wearing a white undershirt and pajama trousers",
                     "ANNE": ANNE + ", wearing a floral house robe"},
         scenes=[
             ("s", "Sunday morning, {KADIN} sits alone at a small modern table with a coffee cup and her phone, a single toast on a plate, gray light, nostalgic expression."),
             ("s", "Close-up of {KADIN} looking at an old family photo on her phone screen, soft smile."),
             ("g", "Sunday morning in a 1990s Turkish apartment, {BABA} comes in with a paper bag of warm fresh bread, steam rising, {KIZ} runs to him in her pajamas, sunny hallway."),
             ("g", "A big Turkish breakfast table in a sunny 1990s kitchen: white cheese, olives, tomatoes, cucumbers, honey, jam, eggs in a pan, a double teapot on the stove, {ANNE} pours tea into tulip-shaped glasses."),
             ("g", "{KIZ} dips bread into sizzling eggs with sucuk in a small copper pan on the table, happy, {BABA} laughs beside her, sunlight."),
             ("g", "{BABA}, {ANNE} and {KIZ} laugh together around the breakfast table, an old radio on the shelf, lace curtains glowing in the morning sun."),
             ("g", "{KIZ} helps {ANNE} carry the tea glasses on a small tray, careful and proud, sunny 1990s kitchen."),
             ("s", "{KADIN} sets a full Turkish breakfast table for one in her modern apartment, with eggs in a copper pan and tea in a tulip-shaped glass, sunshine, a warm small smile."),
         ]),
]


for a in ANILAR:
    ep = {k: a[k] for k in ("id", "title", "mevsim", "seed", "baslik", "caption", "hashtags")}
    if a["scenes"] is None:
        src = json.load(open("/home/claude/bh/nostalji/sahneler.json"))
        ep["characters"] = src["characters"]
        ep["scenes"] = [{"donem": d, "prompt": s["prompt"]} for d, s in zip("ssggggss", src["scenes"])]
    else:
        ep["characters"] = a["characters"]
        ep["scenes"] = [{"donem": d, "prompt": p} for d, p in a["scenes"]]
    json.dump(ep, open(os.path.join(ROOT, "episodes", f"{a['id']}_{a['slug']}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
print(len(ANILAR), "anı yazıldı")
