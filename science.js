// TOOT LAB — foods, digestion stops and the simplified gas model.
// Numbers are illustrative: they rank foods against each other, they do not measure a real person.
// ferment: ml of gas made by colon bacteria · air: ml swallowed · fizz: CO2 bubbles · sulfur 0–10 · water: how much water is pulled in, 0–1 · urge: how hard it hurries things, 0–1
const FOODS = {
  beans:    { name: 'Beans', ferment: 210, air: 8, sulfur: 2, water: .15, fuel: 'raffinose', why: 'Beans are the richest source of raffinose, a sugar humans have no enzyme for. It reaches the large intestine whole, and bacteria feast on it.' },
  broccoli: { name: 'Broccoli', ferment: 105, air: 6, sulfur: 6, water: .1, fuel: 'raffinose and fibre', why: 'Broccoli brings raffinose and fibre for volume, plus sulphur compounds that bacteria can turn into smelly gases.' },
  cabbage:  { name: 'Cabbage', ferment: 125, air: 6, sulfur: 6.5, water: .12, fuel: 'raffinose and fibre', why: 'Cabbage is broccoli’s cousin: raffinose for gas, sulphur compounds for scent.' },
  onion:    { name: 'Onion', ferment: 110, air: 4, sulfur: 5, water: .15, fuel: 'fructans and fructose', why: 'Onions hold fructans, chains of fructose that we cannot cut. Bacteria can, and they make gas doing it.' },
  garlic:   { name: 'Garlic', ferment: 60, air: 2, sulfur: 7, water: .05, fuel: 'fructans', why: 'A little garlic carries a lot of fructans and sulphur compounds: modest volume, bold perfume.' },
  egg:      { name: 'Egg', ferment: 6, air: 4, sulfur: 8, water: 0, fuel: '', why: 'Eggs make very little gas. But their protein is rich in sulphur, so what does come out can be strong.' },
  steak:    { name: 'Steak', ferment: 10, air: 6, sulfur: 7.5, water: 0, fuel: '', why: 'Protein makes little gas. In a small study, eating more meat led to more sulphide in the large intestine: less wind, more whiff.' },
  milk:     { name: 'Milk', ferment: 14, air: 6, sulfur: 1.5, water: .05, lactose: 1, fuel: 'lactose', why: 'Milk sugar, lactose, needs an enzyme called lactase. With plenty of it, milk is quiet. With little, lactose reaches the bacteria.' },
  icecream: { name: 'Ice cream', ferment: 20, air: 14, sulfur: 1, water: .08, lactose: .7, fuel: 'lactose', why: 'Lactose again, whipped up with sugar and air. Quiet or rowdy depending on your lactase.' },
  cheese:   { name: 'Aged cheese', ferment: 5, air: 4, sulfur: 5.5, water: 0, lactose: .04, fuel: '', why: 'Ageing uses up nearly all the lactose, so even people low on lactase often manage it. The protein still brings sulphur.' },
  soda:     { name: 'Soda', ferment: 45, air: 22, fizz: 1, sulfur: 0, water: .12, fuel: 'fructose', why: 'Most of the fizz comes back up as a burp. If it is sweetened with fructose, some of that sugar can travel on to the bacteria.' },
  gum:      { name: 'Sugar-free gum', ferment: 60, air: 95, sulfur: 0, water: .4, fuel: 'sorbitol', why: 'Chewing makes you swallow air, and the sweetener sorbitol is only partly absorbed. It also draws water into the gut.' },
  apple:    { name: 'Apple', ferment: 80, air: 8, sulfur: .5, water: .2, fuel: 'fructose, sorbitol and fibre', why: 'Apples combine fructose, sorbitol and fibre. A healthy snack, and a musical one.' },
  prunes:   { name: 'Prunes', ferment: 105, air: 3, sulfur: .5, water: .85, urge: .25, fuel: 'sorbitol and fibre', why: 'Prunes are loaded with sorbitol. It pulls water into the gut, which softens everything and makes gas bubble through liquid.' },
  bread:    { name: 'Bread', ferment: 65, air: 12, sulfur: 1.5, water: .02, fuel: 'fructans', why: 'Wheat contains fructans. A slice is mild, a whole sandwich adds up.' },
  rice:     { name: 'White rice', ferment: 6, air: 4, sulfur: .5, water: 0, fuel: '', why: 'Fresh white rice is absorbed almost completely in the small intestine, so very little is left for bacteria.' },
  potato:   { name: 'Potato', ferment: 45, air: 5, sulfur: .8, water: .02, fuel: 'resistant starch', why: 'Some potato starch resists digestion, more so when it has been cooked and then cooled. That part gets fermented.' },
  cauliflower: { name: 'Cauliflower', ferment: 115, air: 5, sulfur: 6, water: .15, fuel: 'raffinose and fibre', why: 'White cousin of broccoli and cabbage: sugars we cannot digest for volume, sulphur compounds for smell.' },
  asparagus: { name: 'Asparagus', ferment: 70, air: 4, sulfur: 5.5, water: .1, fuel: 'raffinose and fructans', why: 'Asparagus feeds the bacteria with raffinose and fructans, and brings its own unusual sulphur compounds.' },
  mushrooms: { name: 'Mushrooms', ferment: 75, air: 3, sulfur: 2.5, water: .38, fuel: 'mannitol', why: 'Mushrooms are rich in mannitol, a sugar alcohol we absorb poorly. It draws in water and then gets fermented.' },
  corn:     { name: 'Corn', ferment: 60, air: 6, sulfur: 1, water: .05, fuel: 'fibre', why: 'The skin of each kernel is cellulose, which we cannot digest. That is why corn can come out looking familiar.' },
  lentils:  { name: 'Lentils', ferment: 170, air: 5, sulfur: 2, water: .15, fuel: 'raffinose', why: 'Lentils belong to the bean family and share its famous sugars. Soaking and rinsing washes some of them away.' },
  sprouts:  { name: 'Brussels sprouts', ferment: 120, air: 5, sulfur: 7, water: .12, fuel: 'raffinose and fibre', why: 'Tiny cabbages with a full-size reputation: raffinose for gas and a strong dose of sulphur compounds for smell.' },
  peas:     { name: 'Peas', ferment: 95, air: 4, sulfur: 1.5, water: .1, fuel: 'raffinose', why: 'Peas belong to the bean family, with a gentler amount of the same sugars. The skins add fibre.' },
  sweetpotato: { name: 'Sweet potato', ferment: 50, air: 4, sulfur: .5, water: .18, fuel: 'mannitol and fibre', why: 'A little mannitol and some fibre. A small piece passes quietly, a big one gives the bacteria something to do.' },
  artichoke: { name: 'Artichoke', ferment: 155, air: 4, sulfur: 2.5, water: .15, fuel: 'fructans', why: 'Artichokes store their energy as inulin, a long fructan we cannot cut. Bacteria treat it as a banquet.' },
  carrot:   { name: 'Carrot', ferment: 18, air: 9, sulfur: .4, water: .03, fuel: 'fibre', why: 'One of the quietest vegetables. It has a little fibre and hardly any of the sugars that gut bacteria fight over.' },
  beetroot: { name: 'Beetroot', ferment: 85, air: 4, sulfur: .8, water: .12, fuel: 'fructans', why: 'Beetroot brings fructans for the bacteria. Its red pigment can also colour what comes out later, which is harmless.' },
  tofu:     { name: 'Tofu', ferment: 22, air: 3, sulfur: 2.5, water: .03, fuel: '', why: 'Made from soybeans, yet surprisingly calm. When firm tofu is pressed, most of the gas-making sugars leave with the water.' },
  cucumber: { name: 'Cucumber', ferment: 14, air: 7, sulfur: .3, water: .12, fuel: 'fibre', why: 'About 95 percent water, held in crunchy cell walls. There is so little left to ferment that the bacteria barely notice.' },
  tomato:   { name: 'Tomato', ferment: 26, air: 4, sulfur: .4, water: .12, fuel: 'fructose', why: 'A little fructose and some skin. The skin is mostly cellulose, so scraps of it can travel the whole way unchanged.' },
  bellpepper: { name: 'Bell pepper', ferment: 34, air: 8, sulfur: .5, water: .1, fuel: 'fructose and fibre', why: 'Crunchy, juicy and fairly quiet. A ripe pepper holds some extra fructose, and its tough skin passes through nearly whole.' },
  pumpkin:  { name: 'Pumpkin', ferment: 48, air: 4, sulfur: .5, water: .1, fuel: 'fibre', why: 'Soft fibre that holds water like a sponge. Bacteria ferment it slowly, so the gas tends to come in gentle waves.' },
  eggplant: { name: 'Eggplant', ferment: 28, air: 4, sulfur: .4, water: .06, fuel: 'fibre', why: 'A mild vegetable for the gut. Its spongy flesh soaks up cooking oil, though, and oil makes the stomach empty more slowly.' },
  radish:   { name: 'Radish', ferment: 20, air: 8, sulfur: 3.5, water: .06, fuel: 'fibre', why: 'A small cousin of cabbage. The peppery bite comes from sulphur compounds, but there is little sugar for bacteria to work on.' },
  leek:     { name: 'Leek', ferment: 98, air: 4, sulfur: 4.5, water: .12, fuel: 'fructans', why: 'Onion’s tall relative. The white part is where most of the fructans are, so the white part makes most of the music.' },
  kimchi:   { name: 'Kimchi', ferment: 65, air: 3, sulfur: 7, water: .2, urge: .3, fuel: 'fructans', why: 'Cabbage, garlic and chilli in one jar. Fermenting it uses up part of the sugar beforehand, but the sulphur stays.' },
  banana:   { name: 'Green banana', ferment: 60, air: 4, sulfur: .3, water: .02, fuel: 'resistant starch', why: 'A greenish banana holds a lot of resistant starch. As it ripens, that starch turns into sugar you absorb yourself.' },
  watermelon: { name: 'Watermelon', ferment: 85, air: 10, sulfur: .2, water: .5, fuel: 'fructose', why: 'Watermelon has more fructose than glucose, and fructose on its own is absorbed slowly. The surplus travels on.' },
  mango:    { name: 'Mango', ferment: 75, air: 4, sulfur: .3, water: .3, fuel: 'fructose', why: 'Another fruit with extra fructose. A few cubes pass quietly, a whole mango may sing.' },
  avocado:  { name: 'Avocado', ferment: 55, air: 2, sulfur: .5, water: .25, fuel: 'fibre and perseitol', why: 'Avocado has plenty of fibre and an unusual sugar alcohol called perseitol. Laboratories used to mistake it for sorbitol.' },
  durian:   { name: 'Durian', ferment: 45, air: 4, sulfur: 9, water: .1, fuel: 'fibre', why: 'Durian’s famous smell comes from sulphur compounds in the fruit itself. It smells like that before anyone eats it.' },
  pear:     { name: 'Pear', ferment: 100, air: 6, sulfur: .4, water: .45, fuel: 'fructose, sorbitol and fibre', why: 'Pears hold even more sorbitol than apples, plus extra fructose. Both pull in water and feed the bacteria.' },
  cherries: { name: 'Cherries', ferment: 80, air: 5, sulfur: .4, water: .42, fuel: 'fructose and sorbitol', why: 'Sweet cherries combine sorbitol and extra fructose. It is easy to eat a big bowl, and that is where the music starts.' },
  pineapple: { name: 'Pineapple', ferment: 40, air: 5, sulfur: .4, water: .15, fuel: 'fructans', why: 'Fairly quiet, with some fructans once it is very ripe. Its enzyme bromelain cuts up protein, which is why it can make your tongue tingle.' },
  strawberries: { name: 'Strawberries', ferment: 28, air: 4, sulfur: .3, water: .12, fuel: 'fructose and fibre', why: 'One of the lighter fruits. A handful brings a little fructose and fibre, and usually no announcement.' },
  grapes:   { name: 'Grapes', ferment: 60, air: 5, sulfur: .2, water: .22, fuel: 'fructose', why: 'Grapes are full of fructose. The glucose beside it helps you absorb most of it, but a whole bunch can leave some over.' },
  kiwi:     { name: 'Kiwi', ferment: 38, air: 4, sulfur: .3, water: .35, urge: .3, fuel: 'fibre', why: 'Kiwi fibre holds a lot of water, which softens things and helps them move along. Gentle on gas, good for regularity.' },
  orange:   { name: 'Orange', ferment: 30, air: 4, sulfur: .2, water: .1, fuel: 'fibre', why: 'A calm fruit. Its sugars are mostly absorbed early, and the white part brings fibre called pectin that bacteria enjoy.' },
  peach:    { name: 'Peach', ferment: 88, air: 5, sulfur: .2, water: .4, fuel: 'sorbitol and mannitol', why: 'Peaches hold sorbitol and mannitol, two sugar alcohols we absorb slowly. They pull in water, then feed the bacteria.' },
  blueberries: { name: 'Blueberries', ferment: 32, air: 5, sulfur: .2, water: .1, fuel: 'fibre', why: 'Small, polite berries. Their blue pigments mostly reach the large intestine, where bacteria take them apart.' },
  papaya:   { name: 'Papaya', ferment: 24, air: 3, sulfur: .3, water: .2, fuel: 'fibre', why: 'Papaya carries papain, an enzyme that cuts protein and is used to tenderise meat. The fruit itself makes little gas.' },
  coconut:  { name: 'Coconut', ferment: 58, air: 5, sulfur: .6, water: .15, fuel: 'fibre and sorbitol', why: 'Lots of fibre and a little sorbitol, wrapped in fat. The fat makes the stomach empty slowly, so the gas arrives late.' },
  dragonfruit: { name: 'Dragon fruit', ferment: 46, air: 4, sulfur: .2, water: .3, fuel: 'fibre', why: 'Hundreds of tiny seeds pass through mostly untouched. The pink-fleshed kind can also tint what comes out, which is harmless.' },
  lychee:   { name: 'Lychee', ferment: 62, air: 4, sulfur: .3, water: .25, fuel: 'sorbitol', why: 'Sweet, juicy, and easy to eat by the dozen. A few are quiet, but a big bowl brings enough sorbitol to be heard.' },
  lemon:    { name: 'Lemon', ferment: 9, air: 3, sulfur: .1, water: .05, fuel: 'fibre', why: 'Very sour, very little sugar. Its acid sounds dramatic, but the stomach makes acid that is stronger still.' },
  yogurt:   { name: 'Yogurt', ferment: 12, air: 3, sulfur: 1.5, water: .03, lactose: .4, fuel: 'lactose', why: 'The bacteria in yogurt have already eaten part of the lactose, so it is often easier to handle than milk.' },
  oatmeal:  { name: 'Oatmeal', ferment: 70, air: 5, sulfur: .8, water: .05, fuel: 'soluble fibre', why: 'Oats are full of a soluble fibre called beta-glucan. Gut bacteria love it, and your heart does too.' },
  popcorn:  { name: 'Popcorn', ferment: 40, air: 45, sulfur: .5, water: 0, fuel: 'fibre', why: 'A whole grain with lots of fibre, usually eaten by the fistful. Fast munching means swallowed air.' },
  pizza:    { name: 'Pizza', ferment: 95, air: 14, sulfur: 4.5, water: .05, lactose: .15, fuel: 'fructans', why: 'Fructans from the wheat, often more from onion and garlic in the sauce, and sulphur-bearing protein in the cheese.' },
  burger:   { name: 'Burger', ferment: 60, air: 18, sulfur: 6.5, water: .03, fuel: 'fructans', why: 'The bun brings fructans, the beef brings sulphur, and big bites bring air.' },
  pho:      { name: 'Phở', ferment: 40, air: 55, sulfur: 5, water: .1, fuel: 'fructans', why: 'Rice noodles are gentle. The onion and beef are less so, and slurping sends a lot of air down.' },
  ramen:    { name: 'Ramen', ferment: 80, air: 60, sulfur: 6, water: .15, fuel: 'fructans', why: 'Wheat noodles, garlic and onion bring fructans, the egg and pork bring sulphur, and slurping sends down plenty of air.' },
  hummus:   { name: 'Hummus', ferment: 145, air: 6, sulfur: 3.5, water: .1, fuel: 'raffinose and fructans', why: 'Mashed chickpeas and garlic. Blending makes it smooth on the plate, but the stubborn sugars go through the blender unharmed.' },
  dumplings: { name: 'Dumplings', ferment: 80, air: 9, sulfur: 5.5, water: .06, fuel: 'fructans', why: 'A wheat wrapper with cabbage, garlic and pork inside. Fructans for volume, sulphur for character.' },
  croissant: { name: 'Croissant', ferment: 55, air: 14, sulfur: 1.2, water: .02, lactose: .03, fuel: 'fructans', why: 'Wheat again, folded with a lot of butter. Fat makes no gas, but it slows the stomach, so everything arrives later.' },
  almonds:  { name: 'Almonds', ferment: 82, air: 8, sulfur: 1, water: .03, fuel: 'raffinose and fibre', why: 'If you chew badly, some of the fat stays locked inside the cell walls and leaves with them. The fibre goes to the bacteria.' },
  salmon:   { name: 'Salmon', ferment: 7, air: 4, sulfur: 6, water: 0, fuel: '', why: 'Protein and fat, almost no sugar or fibre. Very little gas, but the protein brings sulphur, so it may be noticed.' },
  fries:    { name: 'French fries', ferment: 52, air: 7, sulfur: .8, water: .02, fuel: 'resistant starch', why: 'Potato starch with a coat of oil. The fat slows the stomach down, and starch that has cooled a little resists digestion.' },
  springrolls: { name: 'Spring rolls', ferment: 84, air: 12, sulfur: 4.5, water: .06, fuel: 'fructans', why: 'A fried wheat wrapper around cabbage and garlic. The crunch adds air, the filling adds fructans and a hint of sulphur.' },
  friedchicken: { name: 'Fried chicken', ferment: 24, air: 8, sulfur: 6, water: .02, fuel: 'fructans', why: 'Protein with sulphur inside, a wheat crust and plenty of oil outside. Not much gas, but it stays in the stomach for a while.' },
  shrimp:   { name: 'Shrimp', ferment: 5, air: 4, sulfur: 6.5, water: 0, fuel: '', why: 'Nearly pure protein, so hardly any gas. The sulphur in that protein can still make a small one memorable.' },
  lasagna:  { name: 'Lasagna', ferment: 98, air: 10, sulfur: 5.5, water: .06, lactose: .25, fuel: 'fructans', why: 'Layers of wheat, onion, garlic, milk sauce and cheese. Fructans, some lactose and sulphur, all in one square.' },
  waffle:   { name: 'Waffle', ferment: 60, air: 12, sulfur: 1.2, water: .04, lactose: .15, fuel: 'fructans', why: 'Wheat and a little milk, puffed up by bubbles in the batter. Butter on top slows the stomach down.' },
  spaghetti: { name: 'Spaghetti', ferment: 85, air: 24, sulfur: 3, water: .03, fuel: 'fructans', why: 'Wheat pasta brings fructans, and garlic and onion in the sauce bring more. Sucking up the strands adds some air.' },
  sushi:    { name: 'Sushi', ferment: 16, air: 5, sulfur: 3, water: 0, fuel: 'resistant starch', why: 'One of the quiet ones. Rice is easy to absorb, though cooling it turns a little of its starch into the kind bacteria get to eat.' },
  tacos:    { name: 'Tacos', ferment: 75, air: 14, sulfur: 6, water: .1, urge: .15, fuel: 'fibre and fructans', why: 'Corn tortillas hold far fewer fructans than wheat ones. The onion makes up for it, and the beef brings the sulphur.' },
  curry:    { name: 'Chickpea curry', ferment: 165, air: 6, sulfur: 5, water: .25, urge: .35, fuel: 'raffinose and fructans', why: 'Chickpeas are cousins of beans, and the sauce starts with onion and garlic. Plenty of gas, with a little spice behind it.' },
  concarne: { name: 'Chili con carne', ferment: 200, air: 8, sulfur: 8, water: .25, urge: .5, fuel: 'raffinose and fructans', why: 'The full orchestra: beans for volume, beef and onion for smell, hot pepper for urgency.' },
  falafel:  { name: 'Falafel', ferment: 150, air: 7, sulfur: 4, water: .08, fuel: 'raffinose and fructans', why: 'Ground chickpeas with onion and garlic. Frying makes them crunchy, but leaves plenty of those stubborn sugars inside.' },
  hotdog:   { name: 'Hot dog', ferment: 50, air: 22, sulfur: 6, water: .02, fuel: 'fructans', why: 'Wheat in the bun, sulphur-bearing protein in the sausage, often garlic in the seasoning. Eaten in four bites, it comes with air.' },
  poutine:  { name: 'Poutine', ferment: 65, air: 10, sulfur: 4.5, water: .05, lactose: .12, fuel: 'resistant starch', why: 'Fries bring some resistant starch. The squeaky curds are fresh, so they keep a little more lactose than an aged cheese.' },
  banhmi:   { name: 'Bánh mì', ferment: 75, air: 26, sulfur: 4.5, water: .06, urge: .2, fuel: 'fructans', why: 'A wheat baguette for fructans, pork for sulphur, chilli for speed. All that crusty chewing sends air down too.' },
  couscous: { name: 'Couscous', ferment: 140, air: 5, sulfur: 2.5, water: .12, fuel: 'fructans and raffinose', why: 'Couscous is wheat, so it carries fructans. The chickpeas and vegetables served on top feed the bacteria even more.' },
  salad:    { name: 'Salad', ferment: 35, air: 16, sulfur: 2, water: .08, fuel: 'fibre', why: 'Lettuce, tomato and cucumber are mostly water, so they make little gas. Raw onion rings are the loud ones in this bowl.' },
  pancakes: { name: 'Pancakes', ferment: 60, air: 8, sulfur: 1.5, water: .06, lactose: .3, fuel: 'fructans', why: 'Wheat flour brings fructans and milk brings lactose. Maple syrup is mostly sucrose, which the small intestine takes in by itself.' },
  chocolate: { name: 'Milk chocolate', ferment: 22, air: 3, sulfur: 1, water: .06, lactose: .25, fuel: 'lactose and fibre', why: 'Some lactose from the milk and some fibre from the cocoa. The fat slows the stomach down, so the show starts later.' },
  donut:    { name: 'Donut', ferment: 50, air: 8, sulfur: 1.2, water: .03, lactose: .05, fuel: 'fructans', why: 'Wheat dough again, so fructans again. The sugar on top is absorbed early and never meets the bacteria.' },
  coffee:   { name: 'Coffee', ferment: 4, air: 8, sulfur: 1, water: .1, urge: .6, fuel: '', why: 'Coffee makes almost no gas itself. But in some people it wakes the large intestine within minutes, so waiting gas gets a push.' },
  milkshake: { name: 'Milkshake', ferment: 20, air: 40, sulfur: 1.3, water: .08, lactose: .95, fuel: 'lactose', why: 'Lactose from milk and ice cream, whipped full of air, then pulled through a straw. Air for the burp, lactose for later.' },
  kombucha: { name: 'Kombucha', ferment: 15, air: 12, fizz: .75, sulfur: .3, water: .06, fuel: 'fructose', why: 'Fermented tea. Microbes made the bubbles in the bottle, and most of that carbon dioxide comes back up as a burp.' },
  honey:    { name: 'Honey', ferment: 65, air: 2, sulfur: .1, water: .3, fuel: 'fructose', why: 'Honey usually holds more fructose than glucose. That surplus is absorbed slowly, so some can reach the bacteria.' },
  bubbletea: { name: 'Bubble tea', ferment: 38, air: 48, sulfur: .8, water: .1, lactose: .6, fuel: 'lactose', why: 'A wide straw brings up pearls and a lot of air. The pearls are tapioca starch: chewy, sweet, and mostly digested.' },
  cupcake:  { name: 'Cupcake', ferment: 48, air: 10, sulfur: 1, water: .04, lactose: .1, fuel: 'fructans', why: 'Mostly sugar, fat and white flour. Nearly all of it is absorbed, which leaves only a small snack for the bacteria.' },
  sparkling: { name: 'Sparkling water', ferment: 0, air: 18, fizz: 1.2, sulfur: 0, water: .02, fuel: '', why: 'Nothing here to ferment, only carbon dioxide. Nearly all of it wants to come back up.' },
  chili:    { name: 'Chilli', ferment: 25, air: 10, sulfur: 1, water: .45, urge: .75, fuel: 'fibre', why: 'Capsaicin, the hot molecule, can speed up the gut. Things arrive in a hurry, with more push behind them.' },
};

// Rough grams in a usual portion: starch and sugar, protein, fat, fibre and sugars we cannot cut
const NUTRIENTS = {
  beans: [20, 9, 1, 9], broccoli: [4, 3, 0, 4], cabbage: [4, 1, 0, 3], onion: [6, 1, 0, 3], garlic: [2, 0, 0, 1], egg: [0, 13, 11, 0], steak: [0, 40, 18, 0], milk: [12, 8, 8, 0], icecream: [24, 4, 11, 1], cheese: [0, 10, 13, 0],
  soda: [35, 0, 0, 1], gum: [1, 0, 0, 2], apple: [18, 0, 0, 6], prunes: [16, 1, 0, 9], bread: [28, 6, 2, 4], rice: [44, 4, 0, 1], potato: [30, 4, 0, 4], cauliflower: [3, 2, 0, 4], asparagus: [2, 3, 0, 3], mushrooms: [2, 3, 0, 3],
  corn: [18, 3, 1, 4], lentils: [24, 14, 1, 10], sprouts: [5, 4, 0, 5], peas: [9, 5, 0, 6], sweetpotato: [22, 2, 0, 5], artichoke: [4, 3, 0, 9], carrot: [6, 1, 0, 3], beetroot: [8, 2, 0, 4], tofu: [2, 14, 8, 2], cucumber: [2, 1, 0, 1],
  tomato: [4, 1, 0, 2], bellpepper: [5, 1, 0, 3], pumpkin: [8, 1, 0, 3], kimchi: [2, 1, 0, 2], banana: [20, 1, 0, 9], watermelon: [20, 2, 0, 3], mango: [22, 1, 1, 4], avocado: [2, 2, 22, 10], durian: [35, 2, 8, 6], pear: [18, 1, 0, 9],
  cherries: [18, 1, 0, 5], pineapple: [18, 1, 0, 2], strawberries: [8, 1, 0, 3], grapes: [24, 1, 0, 2], kiwi: [16, 2, 1, 5], orange: [14, 1, 0, 3], peach: [11, 1, 0, 4], blueberries: [14, 1, 0, 4], papaya: [12, 1, 0, 3], coconut: [3, 2, 17, 5],
  yogurt: [8, 6, 5, 0], oatmeal: [26, 6, 3, 5], popcorn: [18, 3, 5, 4], pizza: [60, 25, 22, 6], burger: [38, 28, 26, 4], pho: [55, 28, 8, 3], ramen: [65, 24, 18, 5], hummus: [12, 6, 12, 8], dumplings: [32, 14, 10, 4], croissant: [26, 5, 13, 2],
  almonds: [3, 6, 15, 5], salmon: [0, 30, 18, 0], fries: [42, 4, 17, 5], springrolls: [28, 7, 13, 4], spaghetti: [62, 16, 12, 7], sushi: [48, 16, 5, 2], tacos: [32, 20, 18, 7], curry: [30, 11, 14, 11], concarne: [20, 24, 14, 11], falafel: [26, 11, 15, 9],
  hotdog: [24, 12, 18, 2], poutine: [60, 18, 34, 7], banhmi: [48, 20, 14, 4], couscous: [38, 9, 4, 7], salad: [5, 2, 7, 4], pancakes: [48, 9, 10, 2], chocolate: [24, 3, 13, 2], donut: [30, 4, 15, 1], coffee: [0, 0, 0, 1], milkshake: [50, 9, 12, 1],
  kombucha: [8, 0, 0, 1], honey: [15, 0, 0, 2], eggplant: [5, 1, 5, 3], radish: [2, 1, 0, 1], leek: [9, 1, 0, 4], dragonfruit: [14, 2, 1, 5], lychee: [16, 1, 0, 2], lemon: [3, 0, 0, 1], friedchicken: [10, 28, 19, 1], shrimp: [0, 22, 1, 0], lasagna: [38, 24, 20, 5], waffle: [36, 7, 13, 2], bubbletea: [55, 3, 4, 1], cupcake: [38, 3, 14, 1],
  sparkling: [0, 0, 0, 0], chili: [2, 0, 0, 1],
};
const GROUPS = ['Starch and sugar', 'Protein', 'Fat', 'Fibre and stubborn sugars'];
// how far each group has got after each stop: [cut into small pieces, taken in by the body, eaten by bacteria]. Illustrative shares.
const PROGRESS = {
  teeth: [[.05, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]], swallow: [[.12, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]], squeeze: [[.15, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]],
  acid: [[.3, 0, 0], [.15, 0, 0], [.1, 0, 0], [0, 0, 0]], gate: [[.3, 0, 0], [.2, 0, 0], [.15, 0, 0], [0, 0, 0]], bile: [[.7, .12, 0], [.7, .08, 0], [.8, .05, 0], [0, 0, 0]],
  villi: [[.02, .95, 0], [.04, .9, 0], [.03, .93, 0], [0, 0, 0]], sweep: [[0, .97, 0], [.02, .92, 0], [0, .95, 0], [0, 0, 0]], microbes: [[0, .97, .03], [0, .92, .05], [0, .95, 0], [0, 0, .45]], water: [[0, .97, .03], [0, .92, .06], [0, .95, 0], [0, 0, .6]], sensors: [[0, .97, .03], [0, .92, .06], [0, .95, 0], [0, 0, .6]],
};
// where the meal is after one stop: for each group, grams and shares of whole, cut, taken in, eaten by bacteria
function mealAt(g, id) {
  return GROUPS.map((name, i) => {
    let [cut, body, bugs] = PROGRESS[id][i];
    if (i === 0 && g.missed) { const m = Math.min(.95, g.missed * 12 / Math.max(1, g.grams[0])), late = ['microbes', 'water', 'sensors'].includes(id); body *= 1 - m; bugs = late ? 1 - body : 0; if (cut < .1) cut = 0; }
    return { name, grams: g.grams[i], cut, body, bugs, whole: Math.max(0, 1 - cut - body - bugs) };
  });
}

// What the meal does inside this body
function digest(ids, body) {
  const L = ids.map((i) => FOODS[i]), sum = (k) => L.reduce((s, f) => s + (f[k] || 0), 0), top = (k) => Math.max(0, ...L.map((f) => f[k] || 0));
  const lactose = sum('lactose'), missed = body.lactase ? 0 : lactose;
  const ferment = sum('ferment') + missed * 170;
  const swallowed = 12 + sum('air') + (body.fast ? 60 : 0);
  const water = Math.min(1, top('water') + sum('water') * .15 + missed * .55);
  const h2 = ferment * (body.methane ? .2 : .52), ch4 = body.methane ? ferment * .4 : 0, co2 = ferment * (body.methane ? .4 : .48);
  const parts = { Nitrogen: swallowed * .93 + 14, Hydrogen: h2, 'Carbon dioxide': co2 + 5, Methane: ch4, Oxygen: swallowed * .07 };
  const grams = [0, 1, 2, 3].map((i) => ids.reduce((s, k) => s + NUTRIENTS[k][i], 0)), wait = clamp(1.5 + grams[2] * .055 + (grams[1] + grams[3]) * .015, 1.5, 5);          // hours before the stomach is empty: fat is the strongest brake
  const gas = Object.values(parts).reduce((a, b) => a + b, 0), sulfur = top('sulfur') + (sum('sulfur') - top('sulfur')) * .25;
  const smell = Math.max(0, Math.min(10, sulfur * Math.pow(150 / (gas + 60), .22)));
  // gas still in the stomach: it can go back up as a burp. Mostly air, plus carbon dioxide from fizzy drinks
  const upAir = 14 + sum('air') * .8 + (body.fast ? 90 : 0), upCo2 = sum('fizz') * 190 + 4, up = upAir + upCo2;
  return { grams, wait, up, upLeft: up, upParts: { Nitrogen: upAir * .78, Oxygen: upAir * .21, 'Carbon dioxide': upCo2 }, gas, left: gas, parts, swallowed, ferment, water, smell, urge: top('urge'), fizz: top('fizz'), missed, lactose, ids: [...ids] };
}

// How the body lets it go when the sliders are on Auto
function bodyResponse(g, luck) {
  const share = Math.min(1, g.left / 420);
  return { push: clamp(.14 + share * .72 + g.urge * .4 + (luck[0] - .5) * .1, .05, 1), tight: clamp(.24 + share * .58 - g.water * .28 + g.urge * .12 + (luck[1] - .5) * .42, .03, .97) };
}
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

// How the muscle can move while the gas is leaving
const MOVES = ['steady', 'loosen', 'tighten', 'wobble', 'encore', 'crack', 'stutter', 'sputter', 'shiver'];
const autoMove = (l) => l < .4 ? 'steady' : MOVES[1 + Math.floor((l - .4) / .6 * 7.999)];
// most releases are middling, some are tiny, a few go on and on
const amount = (l) => l < .2 ? .12 + l : l > .92 ? 2.7 : .5 + l * .6;

// From gas and muscles to a sound. luck: 0 push, 1 tight, 2 amount, 3 bursts, 4 seed, 5 move, 6 how ragged, 7 surprises
function makeToot(g, set, seat, luck) {
  const { push, tight } = set, ml = Math.min(g.left, (22 + 105 * (.35 + push * .65)) * amount(luck[2]));
  const silent = push < .28 && tight < .3, flow = 25 + push * 85 * (1.15 - tight * .55);
  const pitch = 27 * Math.pow(17, tight) * (.86 + push * .28), bursts = silent ? 1 : clamp(1 + Math.round((g.swallowed - 25) / 32 + luck[3] * .9), 1, 7);
  const move = silent ? 'steady' : set.move || autoMove(luck[5]), rough = clamp(.2 + push * .35 + g.water * .3 - (tight - .4) * .3 + (luck[6] - .5) * .8, 0, 1);
  const t = { move, ml, push, tight, silent, pitch, bursts, rough, water: g.water, seat, dur: clamp(ml / flow * (silent ? 1.5 : 1), .12, 5.5), smell: g.smell, seed: Math.floor(luck[4] * 1e9) };
  t.tail = !silent && bursts < 4 && t.dur > .5 && luck[7] > .84 && (move === 'steady' || move === 'loosen'); if (t.tail) t.dur += .55;
  if (move === 'encore') t.dur = Math.max(t.dur, .35) + .45; if (move === 'stutter' || move === 'crack' || move === 'shiver') t.dur = Math.max(t.dur, .5); if (move === 'sputter') t.dur = Math.max(t.dur + .5, 1.2);
  t.morse = move === 'stutter' && luck[7] > .6; t.laser = move === 'loosen' && pitch > 170; t.leak = !silent && push < .36 && tight > .34; if (t.morse) t.dur = Math.max(t.dur, .9);
  const strong = push > .5;
  t.kind = seat === 'bath' ? (strong ? 'hottub' : 'submarine') : silent ? (t.smell >= 6 ? 'ninja' : 'drifter') : t.dur > 3.4 ? 'marathon' : t.morse ? 'morse' : move === 'stutter' ? 'woodpecker' : move === 'sputter' ? 'engine' : move === 'shiver' ? 'sheep' : move === 'crack' ? 'crack' : t.dur < .27 ? 'pop' : t.water > .5 ? (tight > .5 ? 'squelch' : 'bubbler') : move === 'encore' ? 'encore' : t.tail ? 'aftershock' : bursts >= 4 ? 'popcorn'
    : seat === 'chair' && pitch < 90 && push > .4 ? 'drum' : t.leak ? 'puncture' : t.laser ? 'laser' : move === 'tighten' && t.dur < .8 ? 'question'
    : pitch < 58 ? (strong ? 'motorboat' : 'creak') : move === 'wobble' ? (pitch > 120 ? 'siren' : 'yodel') : move === 'loosen' && strong ? 'whoopee' : move === 'tighten' && pitch > 75 ? 'zipper' : pitch > 330 ? 'kettle' : rough > .7 && strong ? 'ripper' : rough < .2 && pitch < 235 ? 'tuba'
    : t.dur < 1 && strong && pitch > 90 && pitch < 200 ? 'duck' : pitch > 200 ? 'squeaker' : pitch > 100 ? (strong ? 'trumpet' : 'kazoo') : strong ? 'thunder' : 'mumble';
  return t;
}
const KINDS = {
  drifter:  { name: 'The Silent Drifter', word: 'pfffff…' },
  ninja:    { name: 'The Smelly Ninja', word: '…' },
  mumble:   { name: 'The Mumble', word: 'brrp' },
  kazoo:    { name: 'The Kazoo', word: 'prrrt' },
  trumpet:  { name: 'The Trumpet', word: 'BRAAAAP!' },
  thunder:  { name: 'The Thunder', word: 'BRRRROOOM' },
  squeaker: { name: 'The Squeaker', word: 'fweeeeet!' },
  popcorn:  { name: 'The Popcorn', word: 'prt-prt-prt-prt!' },
  bubbler:  { name: 'The Bubbler', word: 'blub-blurrrb' },
  squelch:  { name: 'The Squelch', word: 'squeelp!' },
  motorboat: { name: 'The Motorboat', word: 'put-put-put-put' },
  siren:    { name: 'The Siren', word: 'weee-ooo-weee' },
  yodel:    { name: 'The Yodel', word: 'brrup-prrup-brrup' },
  whoopee:  { name: 'The Whoopee', word: 'PFRRRRrrrt' },
  zipper:   { name: 'The Zipper', word: 'zzzzwwwIP!' },
  duck:     { name: 'The Duck', word: 'QUACK!' },
  encore:   { name: 'The Encore', word: 'prrrrt… pip!' },
  pop:      { name: 'The Cork', word: 'POP!' },
  woodpecker: { name: 'The Woodpecker', word: 'tktktktktktk!' },
  crack:    { name: 'The Broken Voice', word: 'brr-EEEP-brr' },
  aftershock: { name: 'The Aftershock', word: 'BRAAAP… pt… pt' },
  marathon: { name: 'The Marathon', word: 'brrrrrrrrrrrrrrrt' },
  creak:    { name: 'The Creaky Door', word: 'k-k-krrr-k-k' },
  kettle:   { name: 'The Kettle', word: 'wheeeeeee!' },
  ripper:   { name: 'The Ripper', word: 'KRRRSSSHT!' },
  tuba:     { name: 'The Tuba', word: 'bwooooom' },
  hottub:   { name: 'The Hot Tub', word: 'BLUB-BLOB-BLUB' },
  submarine: { name: 'The Submarine', word: 'blp… blp… blp' },
  morse:    { name: 'The Morse Code', word: 'prrt-pt-pt-prrrt' },
  engine:   { name: 'The Old Engine', word: 'pt… pt.. pt. BRRRR' },
  sheep:    { name: 'The Sheep', word: 'bra-a-a-a-a-ap' },
  drum:     { name: 'The Drum Bench', word: 'DUB-DUB-DUB-DUB' },
  puncture: { name: 'The Slow Puncture', word: 'psssrrrrsss' },
  laser:    { name: 'The Laser', word: 'PEEEeeew!' },
  question: { name: 'The Question', word: 'prrrt?' },
};

// ---- burps: the same flutter, at the other end
const BURPS = {
  hiss:     { name: 'The Secret Hiss', word: 'hhhhh…' },
  polite:   { name: 'The Polite One', word: 'mmp' },
  chirp:    { name: 'The Chirp', word: 'hic-urp!' },
  classic:  { name: 'The Classic Urp', word: 'buuurp' },
  croak:    { name: 'The Bullfrog', word: 'crrroooak' },
  foghorn:  { name: 'The Foghorn', word: 'BUUUUURP!' },
  fizzer:   { name: 'The Fizzy Rocket', word: 'BRR-RR-RRAP!' },
  opera:    { name: 'The Opera', word: 'BUU-uu-UU-uurp' },
  double:   { name: 'The Double Decker', word: 'buurp… urp!' },
  alphabet: { name: 'The Whole Alphabet', word: 'A-B-C-D-uuuurp' },
  frogs:    { name: 'The Frog Choir', word: 'urp-urp-urp-urp' },
  voicecrack: { name: 'The Teenager', word: 'buu-EEE-urp' },
  gulp:     { name: 'The Swallowed One', word: 'buuu—gulp' },
  drain:    { name: 'The Kitchen Drain', word: 'glub-blub-urp' },
  dragon:   { name: 'The Dragon', word: 'GRRROOOAAAR' },
  coldstart: { name: 'The Cold Start', word: 'uh… uh.. uh. UUURP' },
  goat:     { name: 'The Goat', word: 'be-e-e-e-e-urp' },
  talker:   { name: 'The Talker', word: 'wah-wah-wah-urp' },
  hiccup:   { name: 'The Hiccup', word: 'HIC… buurp' },
  whale:    { name: 'The Whale', word: 'BUUUUuuuooooh' },
  geyser:   { name: 'The Geyser', word: 'BRAP-BRAP-BRAAAP!' },
};
function burpResponse(g, luck) { const s = Math.min(1, g.upLeft / 260); return { push: clamp(.2 + s * .7 + (luck[0] - .5) * .2, .05, 1), tight: clamp(.36 + s * .12 + (luck[1] - .5) * .6, .03, .97) }; }
function makeBurp(g, set, mouth, luck) {
  const { push, tight } = set, ml = Math.min(g.upLeft, (14 + 90 * (.3 + push * .7)) * amount(luck[2])), silent = push < .26 && tight < .4, move = silent ? 'steady' : set.move || autoMove(luck[5]);
  const t = { burp: true, move, mouth, ml, push, tight, silent, pitch: 30 * Math.pow(3.2, tight) * (.88 + push * .24), bursts: !silent && g.fizz && luck[3] > .45 ? 3 : 1, water: g.fizz ? .3 : .16, seat: 'standing', dur: clamp(ml / (34 + push * 60) * (silent ? 1.4 : 1), .22, 3.6), smell: Math.min(4, g.smell * .35), seed: Math.floor(luck[4] * 1e9) };
  if (move === 'encore') t.dur += .4; if (move === 'stutter' || move === 'crack' || move === 'shiver') t.dur = Math.max(t.dur, .6); if (move === 'sputter') t.dur = Math.max(t.dur + .5, 1.2);
  const plain = !silent && (move === 'steady' || move === 'loosen'); t.cut = plain && luck[7] > .85; t.gurgle = plain && luck[7] < (g.water > .3 ? .35 : .12); t.hic = plain && luck[7] >= .36 && luck[7] < .46; if (t.hic) { t.dur = Math.max(t.dur + .24, .6); t.bursts = 1; } t.talk = plain && luck[7] >= .46 && luck[7] < .58; if (t.talk) t.dur = Math.max(t.dur, .8); t.growl = plain && !t.cut && !t.gurgle && !t.hic && !t.talk && push > .5 && t.pitch < 42;
  t.kind = silent ? 'hiss' : mouth === 'closed' ? 'polite' : t.dur > 2.3 ? 'alphabet' : move === 'stutter' ? 'frogs' : move === 'sputter' ? 'coldstart' : move === 'shiver' ? 'goat' : move === 'crack' ? 'voicecrack' : move === 'encore' ? 'double' : move === 'wobble' ? 'opera' : t.cut ? 'gulp' : t.gurgle ? 'drain' : t.hic ? 'hiccup' : t.talk ? 'talker' : t.growl ? 'dragon' : t.bursts > 1 ? (push > .8 ? 'geyser' : 'fizzer') : move === 'loosen' && t.dur > .9 ? 'whale' : t.dur < .42 || t.pitch > 78 ? 'chirp' : t.push > .62 ? 'foghorn' : t.pitch < 48 ? 'croak' : 'classic';
  return t;
}
const MOVE_TEXT = {
  loosen: ['Sliding down', 'The muscle let go as the gas ran out, so the flapping slowed and the note sank.'],
  tighten: ['Sliding up', 'The muscle closed again while gas was still leaving. A shrinking gap flaps faster, so the note climbed.'],
  wobble: ['Wobbling', 'The muscle squeezed and relaxed in turn, and the note followed it up and down.'],
  sputter: ['Slow start', 'The pressure was only just enough to open the muscle. It popped a few times, like a cold engine, before the flutter caught on.'],
  shiver: ['Trembling', 'A muscle held under strain trembles, here about eight times a second. The note and the loudness shook along with it.'],
  crack: ['Voice break', 'The muscle snapped tighter for a moment. The flutter jumped to a much faster speed, then fell back, like a voice breaking.'],
  stutter: ['Rapid fire', 'The muscle shut and opened many times a second, chopping one pocket of gas into a row of tiny ones.'],
  encore: ['Two parts', 'The muscle shut before the gas was finished. A leftover pocket slipped out a moment later.'],
};
function explainBurp(t, g) {
  const fizzy = g.ids.filter((i) => FOODS[i].fizz).map((i) => FOODS[i].name.toLowerCase()).join(' and '), R = [];
  R.push(t.silent ? ['Pitch', 'None', 0, 'The gas slid past a relaxed throat too gently to make anything vibrate.'] : ['Pitch', `${Math.round(t.pitch)} Hz, ${t.pitch > 70 ? 'high for a burp' : t.pitch > 46 ? 'middle' : 'low'}`, clamp(Math.log(t.pitch / 25) / Math.log(4.5), 0, 1), t.tight > .6 ? 'The ring of muscle at the top of the food pipe was tight, so it fluttered fast.' : t.tight > .33 ? 'The ring of muscle at the top of the food pipe fluttered at a middling speed.' : 'The ring of muscle at the top of the food pipe was loose, so it fluttered slowly, with a croak.']);
  if (MOVE_TEXT[t.move]) R.push(['Tune', MOVE_TEXT[t.move][0], .6, MOVE_TEXT[t.move][1]]);
  R.push(['Loudness', t.silent ? 'Barely a breath' : t.mouth === 'closed' ? 'Muffled' : t.push > .62 ? 'Loud' : t.push > .4 ? 'Medium' : 'Soft', t.silent ? .06 : t.push * (t.mouth === 'closed' ? .4 : t.mouth === 'wide' ? 1 : .75), t.push > .62 ? `Gas was packed behind the closed muscle${fizzy ? `, thanks to the ${fizzy}` : ''}. When it broke through, everything shook.` : 'Only a little pressure had built up, so the burst was mild.']);
  R.push(['Mouth', { closed: 'Closed', open: 'Open', wide: 'Wide open' }[t.mouth], { closed: .12, open: .55, wide: 1 }[t.mouth], { closed: 'Closed lips hold the sound in the throat and nose, so only a dull hum escapes.', open: 'Throat and mouth act like the body of an instrument and give the burp its “urp”.', wide: 'A wide mouth works like the bell of a trumpet: brighter and louder.' }[t.mouth]]);
  R.push(['Length', `${t.dur.toFixed(1)} s for ${Math.round(t.ml)} ml`, clamp(t.dur / 2.4, 0, 1), t.bursts > 1 ? 'Bubbles kept leaving the drink, so the gas came up in quick waves.' : 'The more gas there is in the stomach, the longer it can last.']);
  if (t.hic) R.push(['Start', 'A hiccup', .3, 'The breathing muscle jerked and the vocal cords snapped shut. That is the “hic”. The gas followed right behind.']);
  if (t.talk) R.push(['Vowels', 'Wah-wah', .7, 'The jaw kept opening and closing. Moving the mouth moves its resonances, and that is how vowels are made.']);
  if (t.cut) R.push(['Ending', 'Swallowed', .3, 'The throat closed on it halfway. The rest of the gas went back down, to try again later.']);
  if (t.gurgle) R.push(['Texture', 'Gurgling', .8, 'A little liquid sat in the food pipe. Gas climbing through it broke into bubbles.']);
  if (t.growl) R.push(['Texture', 'Growling', .9, 'Slow, heavy flaps under strong pressure. You can almost count them, and that is what makes it sound like a roar.']);
  R.push(['Smell', t.smell > 2 ? 'A whiff of lunch' : 'Hardly any', t.smell / 10, 'This gas never met the bacteria of the large intestine, so it has none of their sulphur gases. At most it smells of the meal.']);
  return R;
}

// Why it sounded like that
function explain(t, g) {
  const foods = (k, min) => g.ids.filter((i) => (FOODS[i][k] || 0) >= min).map((i) => FOODS[i].name.toLowerCase());
  const and = (L) => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
  const smelly = foods('sulfur', 5), wet = foods('water', .35), airy = foods('air', 20);
  if (g.missed > .3) wet.push('undigested lactose');
  const R = [];
  if (t.silent) R.push(['Pitch', 'None', 0, 'The gas slipped out slowly through a relaxed opening. The skin never started to flap, and without a vibration there is no note.']);
  else R.push(['Pitch', `${Math.round(t.pitch)} Hz, ${t.pitch > 200 ? 'high' : t.pitch > 90 ? 'middle' : 'low'}`, clamp(Math.log(t.pitch / 30) / Math.log(18), 0, 1), t.tight > .62 ? 'The ring of muscle was squeezed tight. Like the stretched neck of a balloon, a tight opening flaps faster, and faster flapping means a higher note.' : t.tight > .33 ? 'The muscle was half relaxed, so the opening flapped at a middling speed.' : 'The muscle was relaxed. Loose, heavy skin flaps slowly, and slow flapping makes a low rumble.']);
  if (MOVE_TEXT[t.move]) R.push(['Tune', MOVE_TEXT[t.move][0], .6, MOVE_TEXT[t.move][1]]);
  R.push(['Loudness', t.silent ? 'Barely a hiss' : t.push > .66 ? 'Loud' : t.push > .4 ? 'Medium' : 'Soft', t.silent ? .06 : t.push, t.push > .66 ? `High pressure drove the gas out fast.${g.urge > .5 ? ' Something in this meal hurried the gut along.' : g.gas > 250 ? ' A big build-up of gas was pushing from behind.' : ''} Faster gas shakes the opening harder.` : t.push > .4 ? 'Medium pressure, medium speed, medium volume.' : 'With little pressure behind it, the gas moved gently and had no force to make noise.']);
  R.push(['Length', `${t.dur.toFixed(1)} s for ${Math.round(t.ml)} ml`, clamp(t.dur / 5, 0, 1), t.dur > 1.5 ? 'Plenty of gas, let out through a narrow gap, takes time.' : 'A small amount of gas, or a fast exit, is over quickly.']);
  if (!t.silent) R.push(['Grain', t.rough > .65 ? 'Ragged' : t.rough < .25 ? 'Clean' : 'A little rough', t.rough, t.rough > .65 ? 'The two sides of the opening flapped out of step, so no two flaps were alike. That turns a note into a tearing noise.' : t.rough < .25 ? 'Every flap took the same time as the one before. Even flapping gives a clear note, close to a wind instrument.' : 'The flaps were nearly even, with a few late ones. The ear hears a note with some gravel in it.']);
  if (t.morse) R.push(['Rhythm', 'Dots and dashes', .5, 'Short and long pockets of gas came through one after the other. No secret message, as far as we know.']);
  if (t.leak) R.push(['Leak', 'Hissing', .4, 'Some of the gas slipped through without making anything flap. You hear it as a hiss behind the note, like a tyre going flat.']);
  if (t.tail) R.push(['Ending', 'After-pops', .3, 'The muscle closed, but a few leftover bubbles were still behind it. They slipped out one at a time.']);
  R.push(['Texture', t.water > .5 ? 'Bubbly' : t.bursts > 3 ? 'Stuttering' : t.silent ? 'Smooth' : t.water > .2 ? 'A bit moist' : 'Dry', Math.max(t.water, (t.bursts - 1) / 6), t.water > .5 ? `Water was drawn into the gut by ${and(wet) || 'the meal'}. Gas pushing through liquid breaks into bubbles.` : t.bursts > 3 ? `Swallowed air ${airy.length ? `from ${and(airy)} ` : ''}travelled as separate pockets, so it left in separate bursts.` : t.silent ? 'One slow, steady stream of gas.' : 'The gas left as one pocket, so the sound held together.']);
  if (t.seat === 'bath') R.push(['Seat', 'Under water', .5, 'Water swallowed the buzz. What you hear is bubbles: each one rings like a tiny bell, and the bigger the bubble, the lower its note.']);
  else if (t.seat !== 'standing') R.push(['Seat', t.seat === 'cushion' ? 'Muffled' : 'Amplified', t.seat === 'cushion' ? .2 : .85, t.seat === 'cushion' ? 'Foam soaks up high frequencies first, so only the dull part gets through.' : 'A hard seat cannot soak up sound. The wood shakes too, like the body of a guitar.']);
  R.push(['Smell', `${t.smell.toFixed(1)} out of 10`, t.smell / 10, t.smell >= 5 ? `Bacteria turned sulphur${smelly.length ? ` from the ${and(smelly)}` : ''} into gases such as hydrogen sulphide. They are a tiny trace of the total, but your nose is very sensitive to them.` : t.smell >= 2 ? 'A little sulphur in the meal, so just a hint.' : 'Almost no sulphur here. Nitrogen, hydrogen, carbon dioxide and methane have no smell at all.']);
  return R;
}

// The trip, stop by stop
const list = (L) => L.length < 2 ? L.join('') : L.slice(0, -1).join(', ') + ' and ' + L[L.length - 1];
const named = (g, f) => list(g.ids.filter(f).map((i) => FOODS[i].name.toLowerCase())), hrs = (h) => h < 1.75 ? 'an hour and a half' : `${Math.round(h)} hours`;
const STOPS = [
  { id: 'teeth', organ: null, path: 'mouth', name: 'Mouth: chew and mix', time: 'Takes about a minute', clock: () => 'first bite', text: 'Front teeth cut, back teeth crush. The tongue mixes in saliva until the bite is a soft, slippery ball that can be swallowed safely.', team: [['Saliva', 'about a litre a day, to wet and glue the bite'], ['Amylase', 'an enzyme that starts cutting starch into sugar']],
    now: (g, b) => b.fast ? 'Pip is gulping. Big lumps go down, and extra air with them.' : g.ids.includes('gum') ? 'All that chewing keeps Pip swallowing air.' : g.grams[0] > 25 ? `There is plenty of starch and sugar here, ${g.grams[0]} g. Chew bread or rice for long enough and it starts to taste sweet.` : 'Pip chews calmly, so not much air goes down.' },
  { id: 'swallow', organ: null, path: 'oesophagus', name: 'Throat: the safe swallow', time: 'Takes about a second', clock: () => '1 minute in', text: 'Food and air share this crossroads. For a moment you stop breathing, the voice box rises, and a flap called the epiglottis folds over the windpipe. The food slides past behind it.', team: [['Epiglottis', 'the lid over the windpipe'], ['Upper sphincter', 'the ring that opens for food, and later flutters in a burp']],
    now: (g, b) => `Each swallow also carries a little air. This meal brings about ${Math.round(g.swallowed)} ml${b.fast ? ', much of it from eating too fast' : ''}.` },
  { id: 'squeeze', organ: 'oesophagus', path: 'oesophagus', name: 'Oesophagus: the squeeze', time: 'Takes about 10 seconds', clock: () => '1 minute in', text: 'Food does not just fall. Muscle tightens behind the bite and relaxes in front of it, so the bite is pushed along. This wave is called peristalsis, and it works even if you are upside down.', team: [['Peristalsis', 'the wave that moves food, and later gas'], ['Lower sphincter', 'the ring that keeps stomach acid down']],
    now: () => 'The same kind of wave runs all the way to the exit.' },
  { id: 'acid', organ: 'stomach', path: 'stomach', name: 'Stomach: the acid bath', time: 'Takes 2 to 5 hours', clock: () => 'a few minutes in', text: 'Acid unfolds proteins and kills many germs. Strong walls churn everything into a soup called chyme. A layer of mucus stops the stomach from digesting itself.', team: [['Acid', 'unfolds protein, kills germs'], ['Pepsin', 'cuts long proteins into shorter chains'], ['Mucus', 'protects the wall']],
    now: (g) => g.fizz ? 'The fizz rises to the top and escapes the short way: a burp!' : g.up > 55 ? 'Some of the swallowed air escapes as a small burp.' : g.grams[1] > 15 ? `Pepsin has work to do: ${g.grams[1]} g of protein.` : 'Not much protein in this one, so pepsin has an easy day.', burp: (g) => g.up > 55 && g.upLeft > 25 },
  { id: 'gate', organ: 'stomach', path: 'stomach', name: 'Pylorus: the picky gate', time: 'Opens a little at a time', clock: () => 'about half an hour in', text: 'The stomach’s exit is a ring that lets out small squirts of soup. Bigger lumps are mostly thrown back to be ground again. Sensors further down can slow the flow when a lot of fat arrives.', team: [['Pyloric ring', 'lets small portions through'], ['Fat sensors', 'tell the stomach to slow down']],
    now: (g) => `${g.grams[2] > 20 ? `With ${g.grams[2]} g of fat, this meal leaves slowly` : g.grams[2] > 8 ? 'With some fat in it, this meal takes its time' : 'With so little fat, this meal leaves quickly'}. Pip’s stomach needs roughly ${hrs(g.wait)} to empty.` },
  { id: 'bile', organ: 'liver', path: 'duodenum', name: 'Duodenum: the mixing room', time: 'Lasts as long as the stomach is emptying', clock: () => 'about an hour in', text: 'Three helpers send juices into the first 25 cm of the small intestine. The pancreas cancels the acid and adds enzymes. The liver makes bile, the gallbladder stores it, and bile breaks fat into tiny droplets.', team: [['Bile', 'splits fat into droplets, like dish soap'], ['Lipase', 'cuts fat'], ['Trypsin', 'cuts protein'], ['Amylase', 'finishes the starch']],
    now: (g) => g.grams[2] > 15 ? `${g.grams[2]} g of fat to deal with, so the gallbladder squeezes hard.` : g.grams[2] > 3 ? 'A modest amount of fat, so only a little bile is needed.' : 'Hardly any fat here. The gallbladder can rest.' },
  { id: 'villi', organ: 'small-intestine', path: 'small', name: 'Small intestine: the big harvest', time: 'Takes 2 to 6 hours', clock: (g) => `${Math.round(g.wait + 1)} hours in`, text: 'The wall is covered in tiny fingers called villi. Spread flat, the lining would cover about half a badminton court. Sugars and protein pieces go into the blood and on to the liver. Most fat takes the lymph vessels.', team: [['Villi', 'fingers that make the wall huge'], ['Lactase', 'cuts milk sugar'], ['Blood and lymph', 'carry the food away']],
    now: (g, b) => { const F = [...new Set(g.ids.filter((i) => FOODS[i].fuel && FOODS[i].fuel !== 'lactose').map((i) => FOODS[i].fuel))].slice(0, 2); if (g.missed > .3) F.unshift('lactose'); return F.length ? `Not absorbed: ${F.join('; ')}. ${F.length > 1 ? 'These carry' : 'This carries'} on to the bacteria.` : b.lactase && g.lactose > .3 ? 'Pip has plenty of lactase, so the lactose is cut up and absorbed.' : 'Nearly everything is absorbed, so the bacteria get very little.'; } },
  { id: 'sweep', organ: 'small-intestine', path: 'small', name: 'The cleaning wave', time: 'Comes back every hour and a half or more, until you eat again', clock: (g) => `${Math.round(g.wait + 4)} hours in`, zoom: 'squeeze', text: 'Once the gut is nearly empty, slow strong waves sweep it from the stomach down. They push crumbs and stray bacteria towards the large intestine. Air and liquid get squeezed together, and that is the growl of a hungry belly.', team: [['Motilin', 'the hormone that helps start the sweep'], ['Ileocaecal valve', 'the one-way door to the large intestine']], rumble: true,
    now: (g) => g.water > .4 ? `There is extra liquid in the gut${named(g, (i) => FOODS[i].water >= .35) ? ' because of the ' + named(g, (i) => FOODS[i].water >= .35) : ''}, so the rumbling will be lively.` : 'The growl has a real name: borborygmus. Food usually quiets it.' },
  { id: 'microbes', organ: 'colon', path: 'colon', name: 'Large intestine: the microbe feast', time: 'Starts within hours, goes on for a day or more', clock: (g) => `${Math.round(g.wait + 5)} hours in`, text: 'Trillions of bacteria eat what we could not cut. This is fermentation. They pay us back with fatty acids that feed the gut wall, and they give off gas. Some of the gas goes into the blood and leaves through the lungs.', team: [['Bacteria', 'cut fibre that our enzymes cannot'], ['Fatty acids', 'food for the cells of the gut wall'], ['Hydrogen, CO₂, methane', 'the gas they leave behind']],
    now: (g, b) => `${Math.round(g.ferment)} ml of gas made by bacteria${g.grams[3] + g.missed * 12 >= 1 ? ` from about ${Math.round(g.grams[3] + g.missed * 12)} g of fibre and stubborn sugars` : ''}.${b.methane && g.ferment > 40 ? ' Pip’s microbes turn some of the hydrogen into methane.' : ''}${g.smell >= 5 ? ' Sulphur is becoming smelly hydrogen sulphide.' : ''}` },
  { id: 'water', organ: 'colon', path: 'colon', name: 'Large intestine: taking back the water', time: 'The whole colon takes 10 to 59 hours', clock: () => 'about a day in', text: 'Around 9 litres of liquid enter the gut each day, most of it our own juices. The small intestine takes back most of it. The colon recovers almost all the rest, and what remains slowly firms up.', team: [['Colon wall', 'soaks up water and salts'], ['Mass movements', 'big pushes a few times a day, often after a meal']],
    now: (g) => g.water > .5 ? `Something here holds on to water${named(g, (i) => FOODS[i].water >= .35) ? ': ' + named(g, (i) => FOODS[i].water >= .35) : ''}. Things stay soft, and gas has to bubble through.` : g.grams[3] >= 10 ? 'Fibre holds water like a sponge, so things stay soft and easy to move.' : 'Little fibre and little extra water, so what is left becomes firmer.' },
  { id: 'sensors', organ: 'rectum', path: 'rectum', name: 'Rectum: gas or not gas?', time: 'Leaves whenever you like', clock: () => 'a day or two in', text: 'The wall stretches, and that is the urge. The inner ring relaxes for a moment so sensitive skin can sample what has arrived: gas, liquid or solid. The outer ring is yours to control. What finally leaves is about three quarters water, and a good part of the rest is bacteria.', team: [['Inner ring', 'works on its own'], ['Outer ring', 'the one you squeeze on purpose'], ['Nerve endings', 'tell gas from solids']],
    now: (g) => `${Math.round(g.gas)} ml of gas is waiting. Set the muscles, then let it out.` },
];
if (typeof module !== 'undefined') module.exports = { NUTRIENTS, mealAt, FOODS, digest, bodyResponse, makeToot, explain, KINDS, STOPS, BURPS, MOVES, burpResponse, makeBurp, explainBurp };
