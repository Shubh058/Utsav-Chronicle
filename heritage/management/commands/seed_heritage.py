import os
from django.conf import settings
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils.text import slugify
from heritage.models import (
    CulturalZone,
    IndianState,
    Festival,
    RitualStep,
    HeirloomRecipe,
    RecipeIngredient,
    CommunityCapsule
)


class Command(BaseCommand):
    help = "Seeds the Utsav-Chronicle database with 8 comprehensive Indian festivals, ritual steps, recipes, and community capsules."

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("Clearing existing heritage records..."))
        CommunityCapsule.objects.all().delete()
        RecipeIngredient.objects.all().delete()
        HeirloomRecipe.objects.all().delete()
        RitualStep.objects.all().delete()
        Festival.objects.all().delete()
        IndianState.objects.all().delete()
        CulturalZone.objects.all().delete()

        self.stdout.write(self.style.SUCCESS("✓ Cleaned existing records."))

        # 1. Superuser & Contributor Accounts
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'curator@utsavchronicle.in',
                'first_name': 'Prof. Raghavan',
                'last_name': 'Shastri',
                'is_staff': True,
                'is_superuser': True
            }
        )
        admin_user.set_password('admin123')
        admin_user.save()

        # Demo contributors
        users = {}
        contributor_data = [
            ('ananya_iyer', 'Ananya', 'Iyer', 'ananya@heritage.in'),
            ('tapan_baruah', 'Tapan', 'Baruah', 'tapan@heritage.in'),
            ('harpreet_singh', 'Harpreet', 'Singh', 'harpreet@heritage.in'),
            ('chintan_patel', 'Chintan', 'Patel', 'chintan@heritage.in'),
            ('temjen_ao', 'Temjen', 'Ao', 'temjen@heritage.in'),
            ('soumya_nayak', 'Soumya', 'Nayak', 'soumya@heritage.in'),
            ('reshma_menon', 'Reshma', 'Menon', 'reshma@heritage.in'),
            ('stanzin_dorje', 'Stanzin', 'Dorje', 'stanzin@heritage.in'),
        ]
        for uname, fn, ln, email in contributor_data:
            u, _ = User.objects.get_or_create(username=uname, defaults={'first_name': fn, 'last_name': ln, 'email': email})
            u.set_password('almanac123')
            u.save()
            users[uname] = u

        self.stdout.write(self.style.SUCCESS("✓ Seeded admin and community contributor accounts."))

        # 2. Cultural Zones
        zones_data = [
            {
                'name': 'North',
                'description': 'The Himalayan river basins of the Indus and Ganga, defined by high-altitude trans-Himalayan valleys, fertile alluvial plains, and dramatic seasonal swings.',
                'climate_profile': 'Severe continental winters giving way to scorching Loo winds in summer, and intense agricultural cycles of Rabi wheat and mustard.',
                'color_code': '#B45309',
                'icon_name': 'mountain'
            },
            {
                'name': 'South',
                'description': 'The peninsular Deccan plateau framed by the Western and Eastern Ghats, nurtured by perennial rivers like the Kaveri, Godavari, and Krishna.',
                'climate_profile': 'Dual-monsoon rhythm (Southwest and Northeast Monsoons), tropical warmth, rich paddy cultivation, and coconut palm groves.',
                'color_code': '#D97706',
                'icon_name': 'sun'
            },
            {
                'name': 'East',
                'description': 'The floodplains of the Lower Ganga, Mahanadi, and coastal deltaic ecosystems rich in fertile alluvial silt, maritime trade, and sacred terracotta temples.',
                'climate_profile': 'Heavy monsoon deluges, humid maritime air, vast paddy and jute wetlands, and deep veneration of Shakti and Jagannatha.',
                'color_code': '#059669',
                'icon_name': 'lotus'
            },
            {
                'name': 'West',
                'description': 'Arid Thar dunes, rugged volcanic Sahyadri ridges, and expansive Kathiawar coastal belts alive with pastoral trade routes and maritime ports.',
                'climate_profile': 'Dry winter skies, intense desert sunlight, winter solstice kite thermals, and dryland millets and sesame agriculture.',
                'color_code': '#EA580C',
                'icon_name': 'flame'
            },
            {
                'name': 'North-East',
                'description': 'The biodiverse sub-Himalayan valleys of the Brahmaputra, Patkai hills, and rainforest canopies sheltering indigenous tribal self-governance and sacred agroforestry.',
                'climate_profile': 'Temperate montane winters, torrential monsoon runoffs, rich terrace farming, bamboo ecology, and silk-weaving traditions.',
                'color_code': '#0D9488',
                'icon_name': 'feather'
            },
            {
                'name': 'Central',
                'description': 'The ancient Gondwana teak and sal plateaus, Narmada river cleft, and indigenous tribal heartlands mediating North and South India.',
                'climate_profile': 'Semi-arid deciduous forests, mild winters, and indigenous harvest dances honoring forest spirits and Mahua trees.',
                'color_code': '#7C3AED',
                'icon_name': 'tree'
            },
        ]

        zones = {}
        for zd in zones_data:
            z = CulturalZone.objects.create(
                name=zd['name'],
                slug=slugify(zd['name']),
                description=zd['description'],
                climate_profile=zd['climate_profile'],
                color_code=zd['color_code'],
                icon_name=zd['icon_name']
            )
            zones[zd['name']] = z

        self.stdout.write(self.style.SUCCESS("✓ Seeded 6 Cultural Zones."))

        # 3. Indian States
        states_data = [
            ('Tamil Nadu', 'Chennai', 'South', 'Tamil', 'IN-TN', 'Kolam & Tanjore Glass Painting', 'Land of ancient Sangam poetry, majestic granite Chola temple gopurams, and aromatic sesame-gingelly traditions.'),
            ('Assam', 'Dispur', 'North-East', 'Assamese, Bodo', 'IN-AS', 'Bihu Dance & Muga Silk Weaving', 'Verdant Brahmaputra river valley famous for one-horned rhinos, indigenous granaries, and golden silk.'),
            ('Punjab', 'Chandigarh', 'North', 'Punjabi', 'IN-PB', 'Phulkari Needlework & Giddha', 'The legendary land of five rivers, golden wheat fields, fearless valor, and open-hearted community langars.'),
            ('Gujarat', 'Gandhinagar', 'West', 'Gujarati', 'IN-GJ', 'Bandhani & Pithora Wall Art', 'Dynamic trade coast, vibrant Garba circles, rooftop kite battles, and rich vegetarian culinary chemistry.'),
            ('Maharashtra', 'Mumbai', 'West', 'Marathi', 'IN-MH', 'Warli Painting & Lavani', 'Rugged Sahyadri fortress history, coastal Konkan coconut groves, and sweet sesame-jaggery exchanges.'),
            ('Nagaland', 'Kohima', 'North-East', 'Nagamese, English, Ao, Angami', 'IN-NL', 'Indigenous Woodcarving & Shawl Weaving', 'Misty forested highlands home to 17 vibrant indigenous tribes celebrating warrior heritage and sacred harvest songs.'),
            ('Odisha', 'Bhubaneswar', 'East', 'Odia', 'IN-OR', 'Pattachitra & Jhoti Chita Art', 'Ancient Kalinga maritime kingdom of Lord Jagannatha, sun stone architecture, and sacred first-grain offerings.'),
            ('Kerala', 'Thiruvananthapuram', 'South', 'Malayalam', 'IN-KL', 'Kathakali, Theyyam & Pookkalam', 'Spicy Malabar coast, palm-fringed backwaters, elephant pageants, and egalitarian harvest banquets on banana leaves.'),
            ('Ladakh', 'Leh', 'North', 'Ladakhi, Bhoti', 'IN-LA', 'Thangka Painting & Wood Block Printing', 'High-altitude Himalayan desert of snow leopards, dramatic gompas, juniper-smoke purifications, and solar new year bonfires.'),
            ('Himachal Pradesh', 'Shimla', 'North', 'Pahari, Hindi', 'IN-HP', 'Kangra Miniature Painting & Chamba Rumal', 'Valley of gods, cedar forests, step orchards, and vibrant winter village devata gatherings.'),
            ('West Bengal', 'Kolkata', 'East', 'Bengali', 'IN-WB', 'Alpana Rice Art & Dhunuchi Dance', 'Ganges delta brimming with literary genius, terracotta temple craftsmanship, and divine Mother Durga festivities.'),
            ('Madhya Pradesh', 'Bhopal', 'Central', 'Hindi, Malvi, Gondi', 'IN-MP', 'Gond Tribal Art & Mandana Motifs', 'Heart of India, ancient Bhimbetka rock shelters, Khajuraho sculptures, and sacred Narmada river ghats.'),
        ]

        states = {}
        for sname, cap, zname, langs, svg_id, art, summary in states_data:
            st = IndianState.objects.create(
                name=sname,
                slug=slugify(sname),
                capital=cap,
                cultural_zone=zones[zname],
                primary_languages=langs,
                svg_map_identifier=svg_id,
                traditional_art_form=art,
                summary=summary
            )
            states[sname] = st

        self.stdout.write(self.style.SUCCESS("✓ Seeded 12 Indian States with cultural metadata."))

        # 4. Festivals, Ritual Steps, Recipes, and Capsules
        # =========================================================================
        # Festival 1: PONGAL (Tamil Nadu / South)
        # =========================================================================
        pongal = Festival.objects.create(
            name="Thai Pongal",
            slug="thai-pongal",
            ritu='SHISHIRA',
            lunar_solar_timing="Thai 1st (Mid-January) — Solar ingress into Makara Rashi (Capricorn), commencing Uttarayana",
            harvest_cluster_tag="Winter Solstice Harvest",
            featured=True,
            summary="A four-day Dravidian solar thanksgiving festival dedicated to Surya, nature, and farm cattle, marking the auspicious month of Thai when agricultural abundance promises renewed hope.",
            mythological_historical_origin="Deeply rooted in Sangam era literature (c. 300 BCE) as 'Dravida Vadavar' and 'Nirrum Pongal'. According to lore, Lord Shiva once commanded his sacred bull Nandi to instruct humans to take an oil bath daily and eat once a month. The bewildered bull reversed the decree, causing Shiva to banish him to Earth to help humans plow fields and harvest enough food. Pongal is also celebrated as the dawn when the Sun God's cosmic chariot turns northward.",
            ecological_astronomical_significance="Astronomically aligns with the Winter Solstice transition (Uttarayana Punyakala) where daylight hours begin to lengthen in the Northern Hemisphere. Agronomically, it marks the exact reaping of the samba paddy harvest, winter sugarcane, and turmeric. The ceremonial boiling over in porous clay earthenware provides an ancient bio-indicator for wind currents and thermal atmospheric pressure.",
            primary_attire="Kanchipuram Silk Sarees with gold temple borders, unstitched cream Cotton Pattu Veshti with Angavastram",
            primary_art_form="Intricate Kolam hand-drawn at dawn using wet rice-flour paste, decorated with yellow pumpkin blossoms and mango leaf toranams"
        )
        pongal.states.add(states['Tamil Nadu'])

        # Ritual Steps for Pongal
        r1_pongal = RitualStep.objects.create(
            festival=pongal,
            step_order=1,
            ritual_title="Bhogi Agni & Domestic Cleansing",
            time_of_day="Brahma Muhurta (Dawn, 4:30 AM – 6:00 AM)",
            description="Villagers wake before dawn, thoroughly clean their homes, and light a sacred community bonfire (Bhogi Agni) burning obsolete agricultural and household refuse like dried palmyra mats and thatch.",
            symbolic_meaning="Homage to Lord Indra, the rain-bearer. Symbolizes 'Pazhayana Kazhithalum, Pudhiyana Pugudhalum'—the conscious psychic shedding of accumulated psychological baggage, stale ego, and past grievances to embrace renewal.",
            scientific_ayurvedic_rationale="Winter hygiene and sanitation: After the damp Northeast monsoon, domestic storage accumulates mildew, mold, and dust mites. Burning dry foliage combined with medicinal Samidha (Margosa/Neem leaves, Vitex negundo) creates an organic herbal smoke that fumigates living quarters, neutralizes pathogenic airborne bacteria, and eliminates insect vectors."
        )

        r2_pongal = RitualStep.objects.create(
            festival=pongal,
            step_order=2,
            ritual_title="Surya Pongal: The Boiling Over Ceremony",
            time_of_day="Morning Sun (8:00 AM – 10:00 AM)",
            description="Families install an open-air clay hearth in their courtyards facing directly east. A brand new unglazed terracotta pot (Manpaanai) tied with fresh green turmeric and ginger rhizomes is filled with raw milk and water. Freshly harvested new rice and split moong dal are dropped in. As the milk froths and boils over, the family shouts 'Pongalo Pongal!' while blowing conches.",
            symbolic_meaning="A direct, unmediated offering of the earth's first yield back to Surya (the cosmic source of photosynthetic life). The vigorous overflow represents uncontainable household abundance and divine auspiciousness.",
            scientific_ayurvedic_rationale="Terracotta cooking maintains uniform alkaline mineral diffusion (calcium, magnesium, iron) without chemical leaching. Facing the morning sun exposes families to winter morning UV-A and UV-B rays, triggering natural Cholecalciferol (Vitamin D3) synthesis. The essential oils from the fresh bruised turmeric and ginger tied to the vessel vaporize into the steam, acting as an inhalable immune booster."
        )

        r3_pongal = RitualStep.objects.create(
            festival=pongal,
            step_order=3,
            ritual_title="Mattu Pongal: Cattle Sanctification & Jallikattu",
            time_of_day="Afternoon to Sunset",
            description="Draught cattle and milch cows are gently washed at dawn, their horns polished and brightly painted, beaded with bells and sugarcane necklaces. Cows are fed sweet pongal and worshipped, followed by village gatherings for Jallikattu (traditional native bull embrace).",
            symbolic_meaning="Reverence for Kamadhenu and Nandi. Acknowledges non-human agrarian partners as sacred equals whose toil underpins human food security and survival.",
            scientific_ayurvedic_rationale="Agrarian biodiversity and veterinary care: Grooming and horn-oiling cleanses parasitic mites and prevents infectious horn-canker. Jallikattu served as an evolutionary field test: only the most agile, resilient indigenous Bos indicus bulls (Kangayam, Pulikulam, Umblachery breeds) were chosen as village seed-sires, conserving drought-hardy, heat-tolerant native gene pools."
        )

        r4_pongal = RitualStep.objects.create(
            festival=pongal,
            step_order=4,
            ritual_title="Kaanum Pongal & Avian Offerings",
            time_of_day="Dawn to Afternoon",
            description="Women place sweet and colored rice balls on broad turmeric and ginger leaves in open terraces or fields for crows and native birds, followed by community family visits and folk dances.",
            symbolic_meaning="Honoring the bond between siblings and extending compassion to all sentient creatures. Crows are treated as messengers between the living and ancestral realms (Pitrus).",
            scientific_ayurvedic_rationale="Ecological rewilding and mutualism: Leaving nutritious grain offerings during the lean post-monsoon winter aids wild bird populations and preserves biodiversity in human settlements."
        )

        # Recipe for Pongal
        rec_pongal = HeirloomRecipe.objects.create(
            festival=pongal,
            dish_name="Sakkarai Pongal (Sacred Earthen-Pot Jaggery Rice)",
            slug="sakkarai-pongal",
            region="Thanjavur, Tamil Nadu",
            prep_time_minutes=15,
            cooking_time_minutes=35,
            dietary_tag="Sattvic",
            cultural_story="Cooked in a consecrated clay pot adorned with sandalwood paste and fresh turmeric leaves, this sacred pudding is the heart of Tamil harvest celebrations. Handed down across centuries, each family preserves its proportion of rice to whole yellow dal and dark palm jaggery.",
            ayurvedic_seasonal_benefit="According to Ayurveda, Shishira Ritu aggrevates Vata and depresses Agni if unaddressed. Unrefined palm jaggery is thermogenic and delivers bioavailable non-heme iron and magnesium. Paired with easily digestible split moong dal, A2 cow ghee, and warming cardamom-nutmeg spices, it sustains core metabolic heat.",
            serving_base=4,
            cooking_vessel="Unglazed Terracotta Pot (Manpaanai) or Bell Metal Uruli"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Raw Ponni Harvest Rice (Pacharisi)", base_quantity=200.0, unit="grams", traditional_note="Use newly harvested raw rice, not parboiled"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Split Yellow Moong Dal (Paasi Paruppu)", base_quantity=50.0, unit="grams", traditional_note="Lightly dry-roasted until fragrant and golden"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Unrefined Dark Palm / Cane Jaggery (Vellam)", base_quantity=250.0, unit="grams", traditional_note="Pure chemical-free dark jaggery crushed into syrup"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Pure Desi Cow Ghee (A2 Neyyi)", base_quantity=60.0, unit="ml", traditional_note="Hand-churned cultured cow ghee"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Green Cardamom Pods (Elaichi)", base_quantity=4.0, unit="pieces", traditional_note="Freshly crushed seeds for digestive warmth"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Whole Cashew Nuts", base_quantity=30.0, unit="grams", traditional_note="Golden-fried in a spoon of pure ghee"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Golden Kishmish (Raisins)", base_quantity=20.0, unit="grams", traditional_note="Plumped in hot ghee"),
            RecipeIngredient(recipe=rec_pongal, ingredient_name="Nutmeg (Jaiphal) & Edible Camphor (Pachai Karpooram)", base_quantity=1.0, unit="pinch", traditional_note="Microscopic pinch of edible camphor for temple aroma"),
        ])

        # Capsules for Pongal
        c1 = CommunityCapsule.objects.create(
            user=users['ananya_iyer'],
            festival=pongal,
            title="The 70-Year-Old Earthen Uruli in Our Kumbakonam Courtyard",
            village_town_name="Kumbakonam",
            state=states['Tamil Nadu'],
            family_tradition_story="Every Pongal dawn, my grandmother brings out the bell-metal 'Vengala Paanai' handed down from her great-grandmother. We tie five whole wild turmeric roots around the rim with yellow threads. As the milk foams over, three generations of women chant the holy names together while my grandfather blows a conch shell three times across our paddy field.",
            is_verified=True
        )
        c1.upvotes.add(users['harpreet_singh'], users['tapan_baruah'], users['chintan_patel'], admin_user)

        c2 = CommunityCapsule.objects.create(
            user=users['reshma_menon'],
            festival=pongal,
            title="Drawing the 108-Pulli Sikku Kolam on Alanganallur Street",
            village_town_name="Alanganallur",
            state=states['Tamil Nadu'],
            family_tradition_story="Before the Jallikattu bulls are released, our village street transforms into an uninterrupted carpet of white rice-flour Kolams. We do not use chemical chalk; our paste is soaked raw rice stone-ground with water so that ants and morning sparrows have their first feast of the year right on our doorsteps.",
            is_verified=True
        )
        c2.upvotes.add(users['ananya_iyer'], users['soumya_nayak'])

        c3 = CommunityCapsule.objects.create(
            user=users['chintan_patel'],
            festival=pongal,
            title="Scent of Fresh Sugarcane Bundles Arriving on Bull Carts",
            village_town_name="Madurai",
            state=states['Tamil Nadu'],
            family_tradition_story="On Mattu Pongal eve, our farm cattle are walked into the Vaigai river for an invigorating bath. We paint their horns in bright crimson and peacock turquoise, dangling sweet jaggery-coconut balls from their ears. No bull is harnessed to a plow for three days; they reign as our honored guests.",
            is_verified=True
        )
        c3.upvotes.add(users['ananya_iyer'], users['harpreet_singh'], users['temjen_ao'])

        c4 = CommunityCapsule.objects.create(
            user=users['tapan_baruah'],
            festival=pongal,
            title="Kaanum Pongal Picnic on the Kaveri Riverbank",
            village_town_name="Thiruvaiyaru",
            state=states['Tamil Nadu'],
            family_tradition_story="On the final day, seven varieties of spiced rice (lemon, tamarind, curd, sesame, coconut, mint, and sweet jaggery) are wrapped in toasted banana leaf packets. We gather under the ancient banyan trees near the river, listening to Nadaswaram recitals while elders narrate the genealogy of our village.",
            is_verified=True
        )
        c4.upvotes.add(users['ananya_iyer'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Pongal with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 2: MAGH BIHU (Assam / North-East)
        # =========================================================================
        magh_bihu = Festival.objects.create(
            name="Magh Bihu (Bhogali Bihu)",
            slug="magh-bihu",
            ritu='SHISHIRA',
            lunar_solar_timing="1st of Magh month (Mid-January) — Marks the culmination of the Aghon paddy harvesting season",
            harvest_cluster_tag="Winter Solstice Harvest",
            featured=True,
            summary="The great Assamese harvest festival of feast and fire, celebrating the overflowing granaries (Bhorol) with midnight banquets inside architectural thatch pavilions (Bhelaghar) and dawn bonfires (Meji).",
            mythological_historical_origin="Traceable to the indigenous Tibeto-Burman and Austroasiatic roots of the Brahmaputra valley and patronized under the Ahom kings (1228–1826 CE). Dedicated to Agni, Brahmadatta, and Goddess Annapurna. Oral lore tells of wandering forest spirits who are pacified with roasted pitha and sticky rice cakes around communal bonfires during the coldest night of winter.",
            ecological_astronomical_significance="Occurs at the winter solstice sun transition, celebrating the harvest of native Bora and Joha rice cultivars. Burning the straw Meji towers deposits hundreds of kilograms of potash and alkaline mineral ash directly onto the acidic floodplain fields, naturally neutralizing soil pH and exterminating latent crop-borer eggs prior to the spring sowing cycle.",
            primary_attire="Golden Muga Silk Mekhela Sador woven with red Kingkhap motifs and traditional handwoven red-and-white Assamese Gamosa",
            primary_art_form="Architectural bamboo and thatch Meji towers and artistic Bhelaghar cottages constructed in open post-harvest paddy fields"
        )
        magh_bihu.states.add(states['Assam'])

        r1_bihu = RitualStep.objects.create(
            festival=magh_bihu,
            step_order=1,
            ritual_title="Uruka: Community Field Architecture & Night Vigil",
            time_of_day="Dusk to Midnight",
            description="On Uruka eve, entire village clans migrate into harvested fields to construct monumental Bhelaghars (temporary huts designed like miniature temples) using harvested bamboo, reeds, and paddy straw. Inside, they host an elaborate community feast (Bhoj) of Chira, curd, river fish, and roasted tubers, keeping vigil by singing Bihu songs around burning hearths until dawn.",
            symbolic_meaning="Communal unity and casteless communion. Sleeping in the open field bridges human dwelling with the sacred soil that generated the year's bread.",
            scientific_ayurvedic_rationale="Social psychological resilience against severe winter depression: The sub-Himalayan January cold of the Brahmaputra plains induces seasonal affective lethargy; communal outdoor gathering with radiant thermal embers stimulates circulation, while slow-cooked fermented and fish proteins replenish zinc, Omega-3 fatty acids, and selenium."
        )

        r2_bihu = RitualStep.objects.create(
            festival=magh_bihu,
            step_order=2,
            ritual_title="Meji Dahan: The Dawn Fire Offering to Agni",
            time_of_day="Brahma Muhurta (Dawn, 5:00 AM – 6:30 AM)",
            description="At daybreak after taking a cold river or pond bath, villagers assemble before the towering conical Meji. An elder consecrates the pyre with sacred chants, setting it ablaze. As flames roar toward the pink dawn sky, families throw sesame seeds (Til), puffed rice (Akhoi), betel nuts (Tamul-Paan), and pieces of jaggery into the flames, bowing in prostration.",
            symbolic_meaning="A sacred offering of gratitude to Agni Deva, the cosmic purifier, asking that the heat of the fire burn away sloth, sickness, and famine from the clan.",
            scientific_ayurvedic_rationale="Agrarian pest elimination and soil mineralization: The intense localized heat sterilizes field margins, incinerating fungal mycelia and subterranean stem-borer larvae. The resulting potassium-rich wood ash is scattered across winter vegetable patches to restore potassium and trace minerals."
        )

        r3_bihu = RitualStep.objects.create(
            festival=magh_bihu,
            step_order=3,
            ritual_title="Moh-Juj & Traditional Winter Martial Games",
            time_of_day="Midday (11:00 AM – 2:00 PM)",
            description="Villages host historic Moh Juj (wild-spirited water buffalo horn clashes in muddy arenas), Koni-Juj (egg-cracking endurance contests), and Tekeli-Bhonga (blindfolded clay pot smashing) accompanied by the pounding rhythm of Dhol, Pepa (buffalo horn flute), and Gogona.",
            symbolic_meaning="A celebration of primal vitality, youthful physical valor, and martial heritage dating back to the Ahom militia regiments.",
            scientific_ayurvedic_rationale="Physical thermogenesis: Intense cardiovascular exertion and outdoor games counteract winter arterial vasoconstriction, raising internal core body temperature and elevating mood hormones."
        )

        rec_bihu = HeirloomRecipe.objects.create(
            festival=magh_bihu,
            dish_name="Til Pitha (Crispy Glutinous Rice Rolls with Sweet Black Sesame)",
            slug="til-pitha",
            region="Majuli Island, Assam",
            prep_time_minutes=30,
            cooking_time_minutes=25,
            dietary_tag="Vegetarian",
            cultural_story="Crafted without a single drop of oil or water on a hot cast iron tawa, Til Pitha requires masterful tactile precision. Soaked indigenous Bora rice is pounded in a wooden Dhekhi, sifted into silken flour, patted into thin circular sheets, filled with jaggery-roasted black sesame, and swiftly rolled before it crisps.",
            ayurvedic_seasonal_benefit="Indigenous black sesame seeds (Kala Til) are unmatched in their concentration of lignans, calcium, and healthy thermogenic lipids that fortify bone density and insulate the body against bitter Himalayan valley drafts.",
            serving_base=6,
            cooking_vessel="Cast Iron Tawa (Karahi) or Clay Griddle with Banana Leaf"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_bihu, ingredient_name="Bora Saul (Indigenous Sticky Glutinous Rice)", base_quantity=300.0, unit="grams", traditional_note="Must be traditional Assamese Bora rice soaked 4 hours and fresh-pounded"),
            RecipeIngredient(recipe=rec_bihu, ingredient_name="Black Sesame Seeds (Kala Til)", base_quantity=120.0, unit="grams", traditional_note="Washed, dried, and dry-roasted until popping and nutty"),
            RecipeIngredient(recipe=rec_bihu, ingredient_name="Dark Liquid Date Palm / Sugarcane Jaggery (Lali Gur)", base_quantity=150.0, unit="grams", traditional_note="Slow melted with the sesame to form a fragrant fudge filling"),
            RecipeIngredient(recipe=rec_bihu, ingredient_name="Green Cardamom Powder", base_quantity=0.5, unit="tsp", traditional_note="Fresh crushed for floral aromatic note"),
        ])

        # Capsules for Magh Bihu
        c_b1 = CommunityCapsule.objects.create(
            user=users['tapan_baruah'],
            festival=magh_bihu,
            title="Building the Two-Story Bhelaghar on Majuli Island",
            village_town_name="Kamalabari, Majuli",
            state=states['Assam'],
            family_tradition_story="For five days before Uruka, our youth harvest bamboo and dry straw from the sandbars. Last year we built our Bhelaghar in the shape of a classical Namghar temple! At night, thirty of us crowded inside around the wood coals, roasting sweet river fish and reciting verses from the Kirtan Ghosha until dawn broke over the Brahmaputra.",
            is_verified=True
        )
        c_b1.upvotes.add(users['ananya_iyer'], users['temjen_ao'], users['stanzin_dorje'], admin_user)

        c_b2 = CommunityCapsule.objects.create(
            user=users['temjen_ao'],
            festival=magh_bihu,
            title="The Dawn Scent of Pounded Bora Rice in Grandmother's Dhekhi",
            village_town_name="Sibsagar",
            state=states['Assam'],
            family_tradition_story="The rhythmic thud-thud of the heavy wooden Dhekhi starts at 3:00 AM. My Aita (grandmother) teaches us to pat the Bora rice flour on the dry cast-iron griddle using only fingertips. If you press too hard, the pitha breaks; if you are too gentle, it will not roll. It is a meditation on balance.",
            is_verified=True
        )
        c_b2.upvotes.add(users['tapan_baruah'], users['soumya_nayak'])

        c_b3 = CommunityCapsule.objects.create(
            user=users['soumya_nayak'],
            festival=magh_bihu,
            title="The Grand Meji Ash Scattering in our Vegetable Patch",
            village_town_name="Bokakhat",
            state=states['Assam'],
            family_tradition_story="When the giant bamboo Meji collapsed into glowing embers at sunrise, my father collected two wicker baskets of pure ash. He scattered it across our mustard and winter cabbage patches. That soil yields the sweetest greens every spring without a drop of chemical fertilizer.",
            is_verified=True
        )
        c_b3.upvotes.add(users['tapan_baruah'], users['harpreet_singh'])

        c_b4 = CommunityCapsule.objects.create(
            user=users['ananya_iyer'],
            festival=magh_bihu,
            title="Roasting Sweet Potatoes in the Post-Meji Embers",
            village_town_name="Tezpur",
            state=states['Assam'],
            family_tradition_story="After bowing to Agni, the children bury sweet potatoes and winter yams wrapped in banana leaves deep into the hot ash bed of the Meji. By noon, they are dug out—smoky, caramel-sweet, and piping hot against the frosty morning mist.",
            is_verified=True
        )
        c_b4.upvotes.add(users['tapan_baruah'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Magh Bihu with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 3: LOHRI (Punjab / North)
        # =========================================================================
        lohri = Festival.objects.create(
            name="Lohri",
            slug="lohri",
            ritu='SHISHIRA',
            lunar_solar_timing="Eve of Makar Sankranti / Last day of Pausha month (January 13th) — Longest winter night in North India",
            harvest_cluster_tag="Winter Solstice Harvest",
            featured=True,
            summary="The vibrant northern harvest bonfire festival celebrating the Rabi crop yield (especially sugarcane and mustard), fertility of newly wedded couples, and the historic valor of folk hero Dulla Bhatti.",
            mythological_historical_origin="Traces to ancient Vedic Agni-hotra rites and the folk legend of Dulla Bhatti (Abdullah Bhatti), a Robin Hood-esque folk hero during Mughal Emperor Akbar's reign who rescued innocent Hindu village daughters from slave traders and arranged their marriages with dowries of jaggery.",
            ecological_astronomical_significance="Celebrated on the astronomical culmination of Pausha, the peak of severe winter in the Indo-Gangetic plains before the sun begins its northward trajectory (Uttarayan). Agronomically marks the flourishing of winter wheat stalks and the peak sweetness of winter sugarcane sap.",
            primary_attire="Vibrant Kurta-Pajama with colorful Phulkari Dupattas hand-embroidered with silk floss and embroidered Punjabi Juttis",
            primary_art_form="Energetic Bhangra and Giddha circular dances accompanied by live double-headed Dhol drums and traditional Boliyan folk chants"
        )
        lohri.states.add(states['Punjab'])

        r1_lohri = RitualStep.objects.create(
            festival=lohri,
            step_order=1,
            ritual_title="Dulla Bhatti Boliyan & Fuel Collection",
            time_of_day="Late Afternoon (3:00 PM – 5:30 PM)",
            description="Bands of neighborhood children visit every home in the village singing classical folk ballads of Dulla Bhatti ('Sunder mundriye ho! Tera kaun vicharaa ho! Dulla Bhatti walla ho!'), collecting cowdung cakes, dry logs, peanuts, and rewri for the evening bonfire.",
            symbolic_meaning="Communal interdependence and social solidarity: No household is isolated; wealth and warmth are pooled collectively so that even the poorest home receives food and heating.",
            scientific_ayurvedic_rationale="Vigorous aerobic play and outdoor vocalization in cold dry winter air enhances pulmonary lung capacity and breaks indoor sedentary lethargy."
        )

        r2_lohri = RitualStep.objects.create(
            festival=lohri,
            step_order=2,
            ritual_title="Agni Parikrama & Til-Chidwa Samarpan",
            time_of_day="Nightfall (7:00 PM – 10:00 PM)",
            description="At twilight, families light a roaring bonfire in the central courtyard. Dancing in circular Parikrama around the flames, they offer handfuls of sesame seeds (Til), popcorn, rewri, and roasted peanuts into the fire, chanting 'Aadar aye dilather jaye' (May honor and health arrive, and misery depart).",
            symbolic_meaning="Surrendering negative afflictions, envy, and physical illness into the all-consuming fire of Agni, seeking vitality and fertility for infants and newly wedded brides.",
            scientific_ayurvedic_rationale="Infrared thermal radiation and micro-fumigation: Sitting within 3 to 6 feet of high-heat wood-and-cowdung embers stimulates cutaneous capillary vasodilation, easing chronic winter arthritic pain, while vaporized sesame and cedar samidha oils emit antimicrobial terpene fumes that clear bronchial congestion."
        )

        r3_lohri = RitualStep.objects.create(
            festival=lohri,
            step_order=3,
            ritual_title="Community Saag-Makki Feast Around Charpoys",
            time_of_day="Late Night (9:30 PM onwards)",
            description="Families sit around low woven wooden charpoys near the dying coals to feast on freshly churned Sarson Ka Saag slathered with unpasteurized white cultured butter (Makhan), paired with crisp hand-patted Makki di Roti and raw sugarcane jaggery.",
            symbolic_meaning="A sacramental communion with the rustic earth: consuming the raw fertility of the soil alongside neighbors without hierarchy.",
            scientific_ayurvedic_rationale="Nutritional density: Mustard, bathua, and spinach greens are rich in cancer-protective glucosinolates, carotenoids, and chlorophyll; paired with complex carbohydrates from coarse maize meal and cultured butyric acid in fresh white butter, it optimizes winter gut microbiome flora and sustained blood glucose."
        )

        rec_lohri = HeirloomRecipe.objects.create(
            festival=lohri,
            dish_name="Pind-Style Sarson Ka Saag with Makki Di Roti & Homemade Makhan",
            slug="sarson-ka-saag",
            region="Amritsar, Punjab",
            prep_time_minutes=35,
            cooking_time_minutes=60,
            dietary_tag="Vegetarian",
            cultural_story="True Punjabi saag is slow-simmered for hours in an earthen handi over dying wood embers, rhythmically mashed with a wooden churner (Madhaani) with sprinkles of coarse makki atta to achieve its velvety emulsion. Served with hot yellow cornbread and an enormous dollop of freshly churned white cultured butter.",
            ayurvedic_seasonal_benefit="In peak winter, the body requires unctuous, grounding foods (Snigdha and Guru guna) to balance dry Vata. Mustard greens possess Tikta (bitter) and Katu (pungent) tastes that stimulate digestive Agni, while white butter lubricates the intestinal tract and aids absorption of fat-soluble vitamins A and K.",
            serving_base=4,
            cooking_vessel="Heavy Iron Kadhai or Terracotta Handi with Wooden Madhaani"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Fresh Tender Mustard Greens (Sarson Ke Patte)", base_quantity=500.0, unit="grams", traditional_note="Peeled fibrous stems and tender leaves only"),
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Fresh Bathua Greens (Chenopodium)", base_quantity=200.0, unit="grams", traditional_note="Essential wild winter green for silkiness"),
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Tender Spinach Greens (Palak)", base_quantity=200.0, unit="grams", traditional_note="Balances the natural bitterness of sarson"),
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Makki Ka Atta (Coarse Yellow Cornmeal)", base_quantity=300.0, unit="grams", traditional_note="Stone ground for dough and saag thickening"),
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Fresh Cultured White Butter (Makhan)", base_quantity=80.0, unit="grams", traditional_note="Freshly churned from buffalo milk curd"),
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Fresh Ginger & Garlic", base_quantity=50.0, unit="grams", traditional_note="Coarsely pounded in stone mortar"),
            RecipeIngredient(recipe=rec_lohri, ingredient_name="Pure Cold-Pressed Mustard Oil (Sarson Ka Tel)", base_quantity=30.0, unit="ml", traditional_note="Heated to smoking point for the tempering"),
        ])

        # Capsules for Lohri
        c_l1 = CommunityCapsule.objects.create(
            user=users['harpreet_singh'],
            festival=lohri,
            title="Lighting the First Lohri for My Daughter in Tarn Taran",
            village_town_name="Tarn Taran",
            state=states['Punjab'],
            family_tradition_story="In our village, Lohri was historically only celebrated for newborn sons. But when our daughter Nimrat was born in November, our family resolved to celebrate 'Kudiyaan Di Lohri' with twice the grandeur! We lit a nine-foot bonfire, distributed 50 kilos of rewri and dry fruits, and the Dhol players played until 2 AM. Now seven other families in our pind do the same for their daughters.",
            is_verified=True
        )
        c_l1.upvotes.add(users['ananya_iyer'], users['tapan_baruah'], users['chintan_patel'], admin_user)

        c_l2 = CommunityCapsule.objects.create(
            user=users['chintan_patel'],
            festival=lohri,
            title="The Secret of My Biji's Overnight Slow-Churned Saag",
            village_town_name="Gurdaspur",
            state=states['Punjab'],
            family_tradition_story="My grandmother never used a blender. She would place the earthen handi over the dying embers of the hearth at 6 PM. Every 15 minutes she would work the wooden Madhaani in rhythmic circular motions, dusting tablespoons of cornmeal until the greens melted into emerald cream. The taste is impossible to replicate on a modern gas stove.",
            is_verified=True
        )
        c_l2.upvotes.add(users['harpreet_singh'], users['reshma_menon'])

        c_l3 = CommunityCapsule.objects.create(
            user=users['stanzin_dorje'],
            festival=lohri,
            title="Dancing the Malwai Giddha in freezing minus two degrees",
            village_town_name="Faridkot",
            state=states['Punjab'],
            family_tradition_story="The fog was so thick you could barely see your hands, but once the bonfire caught fire and the uncle started playing the Algoza and Chimta, the whole courtyard broke into uncontainable laughter. Within ten minutes we had discarded our woolen coats—the heat of the bonfire and dance warmed our blood.",
            is_verified=True
        )
        c_l3.upvotes.add(users['harpreet_singh'], users['ananya_iyer'])

        c_l4 = CommunityCapsule.objects.create(
            user=users['soumya_nayak'],
            festival=lohri,
            title="Chanting Sunder Mundriye with Three Generations",
            village_town_name="Jalandhar",
            state=states['Punjab'],
            family_tradition_story="We still hold hands in a giant circle around the fire. Every child takes a turn leading a Boli, throwing popcorn and sesame seeds with every chorus. Watching my 85-year-old grandfather dance shoulder-to-shoulder with his 4-year-old great-granddaughter is the pure essence of Lohri.",
            is_verified=True
        )
        c_l4.upvotes.add(users['harpreet_singh'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Lohri with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 4: MAKAR SANKRANTI / UTTARAYAN (Gujarat & Maharashtra / West)
        # =========================================================================
        sankranti = Festival.objects.create(
            name="Makar Sankranti & Uttarayan",
            slug="makar-sankranti-uttarayan",
            ritu='SHISHIRA',
            lunar_solar_timing="Solar transit into Makara Rashi (Capricorn, January 14–15) — The formal celestial dawn of Uttarayana",
            harvest_cluster_tag="Winter Solstice Harvest",
            featured=True,
            summary="A pan-western solar festival marking the northward celestial journey of the Sun, celebrated through sky-darkening rooftop kite battles in Gujarat and sweet sesame-jaggery reconciliation exchanges in Maharashtra.",
            mythological_historical_origin="Celebrates the reconciliation between the Sun God Surya and his son Shani (Saturn), the presiding lord of Capricorn. On this day, Surya sets aside his wrath to visit his son's house, making it the supreme day for resolving family grudges. In the Mahabharata, Bhishma Pitamaha waited on his bed of arrows for the auspicious advent of Uttarayana before choosing to leave his mortal body.",
            ecological_astronomical_significance="Astronomical marker of the solar transit from Dakshinayana to Uttarayana. After months of short cold days, the angle of the sun shifts, generating warm rooftop thermal updrafts perfect for kite flying. Prolonged rooftop exposure provides much-needed phototherapy (Vitamin D3) after winter confinement.",
            primary_attire="Embroidered Kutchi Kediyu, vibrant Bandhani dupattas, and iridescent Paithani silk sarees with peacock pallus",
            primary_art_form="Competitive Patang aerial combat with cotton manjha, dynamic terrace DJ music, and decorative rice-and-flower Rangolis"
        )
        sankranti.states.add(states['Gujarat'], states['Maharashtra'])

        r1_sankranti = RitualStep.objects.create(
            festival=sankranti,
            step_order=1,
            ritual_title="Patang Mahotsav: Rooftop Sun Exposure & Kite Battles",
            time_of_day="Dawn to Sunset (6:30 AM – 6:00 PM)",
            description="Entire cities (Ahmedabad, Surat, Vadodara, Mumbai) ascend their rooftop terraces at daybreak. Millions of colorful paper kites take to the sky, engaging in deft tactical dogfights. When a string is cut, joyous triumphant cries of 'Kai Po Che!' and 'Lapet!' reverberate across the urban sky.",
            symbolic_meaning="Reaching upward toward the celestial realm. The kite symbolizes the liberated human soul soaring toward divine illumination, tethered only by the slender thread of karmic duty.",
            scientific_ayurvedic_rationale="Natural Heliotherapy (Sun Therapy): Spending 6 to 8 hours under the mild mid-January sun triggers cutaneous synthesis of Vitamin D3 and nitric oxide, regulating circadian sleep cycles, elevating mood, and destroying pathogenic respiratory microbes accumulated over winter months."
        )

        r2_sankranti = RitualStep.objects.create(
            festival=sankranti,
            step_order=2,
            ritual_title="Tilgul Vatap: The Sesame-Jaggery Reconciliation",
            time_of_day="Afternoon to Twilight",
            description="In Maharashtra and Gujarat, women and families exchange sweet sesame-jaggery laddoos and multicolored sugar droplets (Halwa), greeting each other with the affectionate Marathi benediction: 'Tilgul ghya, aani god god bola' (Accept this sweet sesame-jaggery, and speak only sweet words).",
            symbolic_meaning="Forgiveness, emotional detoxification, and social cohesion: Overcoming past bitterness, burying old quarrels, and pledging harmonious relationships for the coming year.",
            scientific_ayurvedic_rationale="Thermogenic metabolic fuel: Sesame seeds are exceptionally rich in calcium, polyunsaturated fatty acids, and zinc, while jaggery supplies bioavailable non-heme iron; their synergistic combination raises core metabolic warmth, counteracting dry winter wind chill and lubricating epithelial tissues."
        )

        r3_sankranti = RitualStep.objects.create(
            festival=sankranti,
            step_order=3,
            ritual_title="Matka Undhiyu Underground Steam Roasting",
            time_of_day="Midday Feast (12:00 PM – 2:30 PM)",
            description="Rural Gujarati communities pack unglazed earthen pots (Matka) with seasonal winter root vegetables, purple yam, flat beans, and fenugreek muthiyas. The pot is sealed with fresh banana and mango leaves, turned upside down, and buried under smoldering dry cowdung cakes in open farm fields.",
            symbolic_meaning="Sacred inverted offering: Cooked upside-down directly in the lap of Mother Earth before being consumed in gratitude.",
            scientific_ayurvedic_rationale="Inverted clay-pot steaming retains volatile phytonutrients, enzymes, and water-soluble minerals that are destroyed by conventional boiling; winter root vegetables provide complex inulin and resistant starches that nourish beneficial Bifidobacteria in the gut."
        )

        rec_sankranti = HeirloomRecipe.objects.create(
            festival=sankranti,
            dish_name="Surti Matka Undhiyu with Fenugreek Muthiyas",
            slug="surti-undhiyu",
            region="Surat, Gujarat",
            prep_time_minutes=40,
            cooking_time_minutes=45,
            dietary_tag="Sattvic",
            cultural_story="Undhiyu derives its name from 'Undhu', meaning inverted in Gujarati. Traditionally cooked upside down in rural farm pits under burning wood and hay, it is an opulent seasonal symphony of winter greens, Surti papdi beans, and spiced fenugreek dumplings that no Gujarati Uttarayan is complete without.",
            ayurvedic_seasonal_benefit="Winter roots like purple yam (Kand), sweet potato, and raw plantain are heavy and grounding, pacifying hyperactive winter Vata. Fenugreek (Methi) contains natural galactomannans and bitter glycosides that regulate blood sugar spikes, while cold-pressed sesame oil supplies healthy lipid insulation.",
            serving_base=6,
            cooking_vessel="Heavy Terracotta Handi or Brass Degchi"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Surti Papdi (Flat Broad Beans)", base_quantity=200.0, unit="grams", traditional_note="Split open along the seam by hand"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Purple Yam (Kand / Ratalu)", base_quantity=150.0, unit="grams", traditional_note="Diced into hearty rustic cubes"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Small Baby Brinjals (Ravaiya)", base_quantity=150.0, unit="grams", traditional_note="Slit in quarters and stuffed with coconut masala"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Sweet Potato (Shakarkandi)", base_quantity=100.0, unit="grams", traditional_note="Peeled and cubed"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Fresh Fenugreek (Methi) Muthiya Dumplings", base_quantity=120.0, unit="grams", traditional_note="Spiced gram-flour and fresh methi dumplings, lightly steamed"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Fresh Grated Coconut & Green Garlic", base_quantity=80.0, unit="grams", traditional_note="Fresh winter green garlic with leafy stems"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Cold-Pressed Sesame Oil (Til Ka Tel)", base_quantity=50.0, unit="ml", traditional_note="Cold pressed for authentic winter nutty flavor"),
            RecipeIngredient(recipe=rec_sankranti, ingredient_name="Carom Seeds (Ajwain)", base_quantity=1.0, unit="tsp", traditional_note="Pounded for carminative digestion"),
        ])

        # Capsules for Makar Sankranti
        c_s1 = CommunityCapsule.objects.create(
            user=users['chintan_patel'],
            festival=sankranti,
            title="The Dawn Manjha String Weaving in Jamalpur, Ahmedabad",
            village_town_name="Jamalpur, Ahmedabad",
            state=states['Gujarat'],
            family_tradition_story="A week before Uttarayan, the night markets of the old walled city stay open 24 hours. My father and I stretch hundreds of yards of pure cotton thread between street poles, coating it with natural rice glue, isabgol, and powdered glass. By 6:00 AM on the 14th, our terrace has 40 family members, the tape recorder is blaring, and our first Tukkal lantern is lit at dusk.",
            is_verified=True
        )
        c_s1.upvotes.add(users['ananya_iyer'], users['harpreet_singh'], users['reshma_menon'], admin_user)

        c_s2 = CommunityCapsule.objects.create(
            user=users['reshma_menon'],
            festival=sankranti,
            title="Haldi-Kunku & Black Saree Traditions in Pune",
            village_town_name="Pune",
            state=states['Maharashtra'],
            family_tradition_story="In Maharashtra, Makar Sankranti is the only auspicious Hindu day where black attire is celebrated! Because black absorbs the maximum solar thermal energy on the coldest day of the year, married women wear black Chandrakala and Paithani sarees for Haldi-Kunku ceremonies, gifting handwoven pots and tilgul to every visitor.",
            is_verified=True
        )
        c_s2.upvotes.add(users['chintan_patel'], users['ananya_iyer'])

        c_s3 = CommunityCapsule.objects.create(
            user=users['ananya_iyer'],
            festival=sankranti,
            title="Farm-Pit Undhiyu Under the Open Skies of Navsari",
            village_town_name="Navsari",
            state=states['Gujarat'],
            family_tradition_story="In our ancestral sugarcane farm, we dig a shallow two-foot trench in the dry soil. We pack an unglazed earthen pot with 10 varieties of freshly plucked winter vegetables, invert it, and pile dry sugarcane bagasse over it. Two hours later, when cracked open, the aroma of earthen baked herbs drifts across the entire village.",
            is_verified=True
        )
        c_s3.upvotes.add(users['chintan_patel'], users['tapan_baruah'])

        c_s4 = CommunityCapsule.objects.create(
            user=users['tapan_baruah'],
            festival=sankranti,
            title="Night Sky Tukkal Lanterns Floating Over the Sabarmati",
            village_town_name="Ahmedabad",
            state=states['Gujarat'],
            family_tradition_story="When the sun dips below the horizon, the kite battles cease and the night sky transforms. We string illuminated paper lanterns called Tukkal along our kite lines. By 8:00 PM, looking across the Sabarmati riverfront, the sky looks like an upside-down ocean of floating stars.",
            is_verified=True
        )
        c_s4.upvotes.add(users['chintan_patel'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Makar Sankranti with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 5: HORNBILL FESTIVAL (Nagaland / North-East)
        # =========================================================================
        hornbill = Festival.objects.create(
            name="Hornbill Festival",
            slug="hornbill-festival",
            ritu='HEMANTA',
            lunar_solar_timing="December 1st to 10th (Hemanta Ritu) — Annual inter-tribal cultural convergence at Naga Heritage Village",
            harvest_cluster_tag="Tribal Winter Gathering",
            featured=False,
            summary="Known as the 'Festival of Festivals', this monumental 10-day cultural convergence brings together all 17 recognized indigenous Naga tribes at Kisama to celebrate warrior lore, sacred harvest music, architectural Morungs, and indigenous mountain gastronomy.",
            mythological_historical_origin="Named in tribute to the great Indian Hornbill bird, revered in Naga folklore for its majestic plumage, monogamous loyalty, and acute alertness. Historically, individual Naga tribes had independent seasonal festivals; the Hornbill Festival was instituted to forge pan-tribal harmony, cultural renaissance, and inter-generational preservation of endangered oral dialects, weaving techniques, and ancestral warfare rituals.",
            ecological_astronomical_significance="Held during the early sub-Himalayan winter when mountain terrace paddy harvesting is complete and granaries are sealed. Symbolizes the agro-ecological truce period where warriors put down weapons to honor the forest spirits and celebrate indigenous seed preservation.",
            primary_attire="Handwoven ceremonial tribal shawls (Tsungkotepsu, Rongsu, Rhikho), boar-tusk neck torcs, hornbill feather headdresses, and brass armlets",
            primary_art_form="Synchronized log-drum beating by morung youths, bamboo stilt dances, war chants, and intricate indigenous woodcarving"
        )
        hornbill.states.add(states['Nagaland'])

        r1_hornbill = RitualStep.objects.create(
            festival=hornbill,
            step_order=1,
            ritual_title="The Morung Log-Drum Awakening",
            time_of_day="Dawn (6:00 AM – 7:30 AM)",
            description="At the crack of dawn in the Kisama village amphitheater, youth from each tribe's Morung (traditional bachelor dormitory) line up beside giant hollowed-out log-drums carved from single tree trunks. Using heavy wooden pestles, they strike the wood in complex polyrhythmic acoustic patterns.",
            symbolic_meaning="Acoustic sanctification and ancestral communication: The resonant thunder of the log-drum carries for miles across the mountain ridges, calling upon the spirits of warrior ancestors to bless the assembly with vigor.",
            scientific_ayurvedic_rationale="Acoustic vibration therapy and social rhythm synchronization: Rhythmic percussive drumming stimulates bilateral brain hemisphere entrainment, promoting collective cohesion, high adrenaline, and elevated core thermal temperature in misty mountain chill."
        )

        r2_hornbill = RitualStep.objects.create(
            festival=hornbill,
            step_order=2,
            ritual_title="Indigenous Fire-Making by Friction (Mithun Fat)",
            time_of_day="Midday (11:00 AM – 1:00 PM)",
            description="Tribal elders demonstrate the ancient pre-modern technique of lighting ritual hearths without matches, using dried split bamboo canes, friction thongs, and dry wood shavings rubbed violently back and forth until glowing embers ignite.",
            symbolic_meaning="Homage to elemental friction and self-reliance: Reminds the youth of the hard-won survival resilience of their ancestors in untamed mountain rain forests.",
            scientific_ayurvedic_rationale="Biomechanical physical conditioning: Requires explosive upper-body muscular power, wrist torque, and respiratory coordination, keeping tribal youth physically fit for mountain terrain."
        )

        r3_hornbill = RitualStep.objects.create(
            festival=hornbill,
            step_order=3,
            ritual_title="Sacred Rice Beer & Smoked Hearth Offerings",
            time_of_day="Dusk to Nightfall (5:00 PM – 9:00 PM)",
            description="Inside the dark smoky interior of the Morung hearth, elders pour the first ladle of freshly brewed sweet rice beer (Zutho) into bamboo mugs, sprinkling droplets onto the dirt floor for the earth spirits before passing it around the circle.",
            symbolic_meaning="Reverence for the spirit of the mountain forest and the sacred grains that sustain tribal sovereignty.",
            scientific_ayurvedic_rationale="Microbiome probiotic nourishment: Traditionally fermented wild yeast rice beer (Zutho/Thutse) contains active probiotic lactobacilli, B-complex vitamins, and natural organic acids that fortify gastrointestinal immunity against waterborne pathogens."
        )

        rec_hornbill = HeirloomRecipe.objects.create(
            festival=hornbill,
            dish_name="Naga Galho (Aromatic Rice, Mountain Greens & Bamboo Shoot Broth)",
            slug="naga-galho",
            region="Kohima, Nagaland",
            prep_time_minutes=20,
            cooking_time_minutes=40,
            dietary_tag="Tribal/Indigenous",
            cultural_story="Galho is the quintessential comfort broth of Nagaland, balancing indigenous mountain rice with freshly plucked forest herbs, fermented bamboo shoots (Bastenga), and pungent wild Sichuan pepper leaves. Nourishing, warming, and deeply aromatic, it warms warriors after long mountain treks.",
            ayurvedic_seasonal_benefit="Fermented bamboo shoot is rich in natural prebiotic fiber and bioactive phytochemicals that stimulate sluggish winter digestion. Combined with wild coriander and bitter nightshade greens, it purifies blood and alleviates winter respiratory congestion.",
            serving_base=4,
            cooking_vessel="Cast Iron Kettle or Traditional Clay Pot over Woodfire"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_hornbill, ingredient_name="Indigenous Naga Mountain Rice", base_quantity=250.0, unit="grams", traditional_note="Short-grain aromatic red or sticky mountain rice"),
            RecipeIngredient(recipe=rec_hornbill, ingredient_name="Fermented Bamboo Shoot (Bastenga)", base_quantity=60.0, unit="grams", traditional_note="Authentic fermented wet bamboo shoot for pungent umami"),
            RecipeIngredient(recipe=rec_hornbill, ingredient_name="Fresh Wild Mountain Greens (Gorkha Saag / Mustard)", base_quantity=150.0, unit="grams", traditional_note="Hand-torn wild forest greens"),
            RecipeIngredient(recipe=rec_hornbill, ingredient_name="Ghost Pepper / Raja Mircha (Bhut Jolokia)", base_quantity=0.5, unit="pieces", traditional_note="Torn gently for intense fruity heat without overwhelming"),
            RecipeIngredient(recipe=rec_hornbill, ingredient_name="Fresh Ginger & Garlic Paste", base_quantity=30.0, unit="grams", traditional_note="Pounded in stone mortar"),
            RecipeIngredient(recipe=rec_hornbill, ingredient_name="Spring Water", base_quantity=1000.0, unit="ml", traditional_note="Simmered into a thick porridge consistency"),
        ])

        # Capsules for Hornbill
        c_h1 = CommunityCapsule.objects.create(
            user=users['temjen_ao'],
            festival=hornbill,
            title="Carving the Log-Drum for the Ao Morung at Kisama",
            village_town_name="Ungma Village, Mokokchung",
            state=states['Nagaland'],
            family_tradition_story="Six months before the Hornbill festival, twelve young men from our village selected a fallen hardwood tree in the forest. We carved the log-drum with a buffalo head using only hand adzes and chisels. When our youth struck it for the first time in the amphitheater, the vibration could be felt directly in your chest.",
            is_verified=True
        )
        c_h1.upvotes.add(users['tapan_baruah'], users['stanzin_dorje'], users['ananya_iyer'], admin_user)

        c_h2 = CommunityCapsule.objects.create(
            user=users['stanzin_dorje'],
            festival=hornbill,
            title="The Warmth of the Woodfire Hearth in an Angami Morung",
            village_town_name="Khonoma",
            state=states['Nagaland'],
            family_tradition_story="Outside in Kisama, the December mountain wind was biting cold. But inside the thatched Angami Morung, surrounded by drying bundles of red chillies and wild herbs hanging over the central stone hearth, our hosts served us steaming bamboo mugs of Galho and sweet Zutho. It felt like walking into another century.",
            is_verified=True
        )
        c_h2.upvotes.add(users['temjen_ao'], users['harpreet_singh'])

        c_h3 = CommunityCapsule.objects.create(
            user=users['tapan_baruah'],
            festival=hornbill,
            title="Learning the Rhythm of the Chakesang Hornbill Dance",
            village_town_name="Pfutsero",
            state=states['Nagaland'],
            family_tradition_story="The male dancers wear towering crowns of black-and-white hornbill feathers and heavy brass leg coils. As they leap into the air, the coils clash in perfect unison like thunderclaps. It is an extraordinary display of stamina that leaves modern gym athletes breathless.",
            is_verified=True
        )
        c_h3.upvotes.add(users['temjen_ao'], users['ananya_iyer'])

        c_h4 = CommunityCapsule.objects.create(
            user=users['ananya_iyer'],
            festival=hornbill,
            title="The Intricate Weaving of the Tsungkotepsu Shawl",
            village_town_name="Mokokchung",
            state=states['Nagaland'],
            family_tradition_story="My host mother spent three weeks on her backstrap loom weaving the sacred warrior motifs: the sun, the tiger, and the Mithun horn. In Naga tradition, a shawl is not merely clothing; it is a wearable parchment recounting the bravery and generosity of the lineage.",
            is_verified=True
        )
        c_h4.upvotes.add(users['temjen_ao'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Hornbill Festival with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 6: NUAKHAI (Odisha / East)
        # =========================================================================
        nuakhai = Festival.objects.create(
            name="Nuakhai",
            slug="nuakhai",
            ritu='VARSHA',
            lunar_solar_timing="Panchami Tithi of Bhadrapada Shukla Paksha (August–September) — The morning after Ganesh Chaturthi",
            harvest_cluster_tag="Monsoon Sowing & First Grain Harvest",
            featured=False,
            summary="The supreme agricultural thanksgiving festival of Western Odisha, where farmers and families consecrate and partake of the season's very first harvested rice grain (Nua) offered to Goddess Samaleswari and mother earth.",
            mythological_historical_origin="Dates back to the 12th century CE under the Chauvan King Ramai Deva of Patnagarh, who transformed agricultural harvest offerings into a powerful ritual of social solidarity. Legend holds that consuming the first grain before offering it to the presiding deity (Gramadevati) brings spiritual and agricultural ruin; offering it first consecrates the clan for the agrarian year.",
            ecological_astronomical_significance="Marks the harvesting of early upland Autumn paddy (Aus/Biali rice) planted at the onset of the Southwest monsoon. In the rain-fed agro-ecosystem of Western Odisha, this first harvest breaks the seasonal monsoon lean period (famine gap) before the main winter crop matures.",
            primary_attire="Handwoven Sambalpuri Ikat silk sarees with temple border motifs (Bandha art) and cotton dhotis with red borders",
            primary_art_form="Jhoti Chita intricate floor drawings created with rice flour slurry, accompanied by spirited Dalkhai, Rasarkeli, and Maelajada folk dances"
        )
        nuakhai.states.add(states['Odisha'])

        r1_nuakhai = RitualStep.objects.create(
            festival=nuakhai,
            step_order=1,
            ritual_title="Nabanna Lagi: Consecrating the First Paddy at the Temple",
            time_of_day="Lagana Muhurta (Auspicious Astronomical Moment, Morning 9:00 AM – 10:30 AM)",
            description="At the astrologically ordained Lagana minute, priests at Goddess Samaleswari temple in Sambalpur crush newly harvested raw paddy grains with milk, molasses, and holy basil into 'Nabanna', offering it at the sanctum sanctorum before public consumption.",
            symbolic_meaning="Radical surrender of human ownership: Recognizing that the earth does not belong to humanity, but humanity to the earth; the harvest belongs first to the divine Mother.",
            scientific_ayurvedic_rationale="Preserving genetic seed diversity: The ritual requires utilizing traditional early-maturing native paddy cultivars (Biali rice), ensuring smallholder farmers maintain heirloom landraces alongside commercial hybrids."
        )

        r2_nuakhai = RitualStep.objects.create(
            festival=nuakhai,
            step_order=2,
            ritual_title="Nuakhai Juhar: Universal Reconciliation & Elder Blessing",
            time_of_day="Afternoon (1:00 PM – 4:00 PM)",
            description="Immediately after sharing the sanctified Nabanna meal, family members and village neighbors initiate 'Nuakhai Juhar'. The young touch the feet of all elders, who embrace them with blessings. Longstanding family quarrels, court cases, and petty jealousies are formally buried.",
            symbolic_meaning="Inter-generational psychological healing and conflict resolution: Re-establishing familial harmony so the clan can work together through the grueling harvest months.",
            scientific_ayurvedic_rationale="Stress-reducing social cohesion: Resolving chronic psychological grudges lowers circulating cortisol and arterial blood pressure, reinforcing communal agrarian mental health."
        )

        r3_nuakhai = RitualStep.objects.create(
            festival=nuakhai,
            step_order=3,
            ritual_title="Dalkhai Sambalpuri Folk Dance in Village Squares",
            time_of_day="Evening to Late Night",
            description="Unmarried women and young men gather in village squares dressed in vibrant Sambalpuri handlooms. Accompanied by the Dhol, Nishan, Tasa, and Mahuri instruments, they perform dynamic Dalkhai dances enacting the courtship of Radha and Krishna and the splendor of monsoon nature.",
            symbolic_meaning="Ecstatic celebration of youth, agrarian vigor, and fertility of both the human body and the soil.",
            scientific_ayurvedic_rationale="Cardiovascular conditioning and social bonding: Dynamic rotational dancing releases beta-endorphins and serotonin, dispelling monsoon dampness and mental melancholy."
        )

        rec_nuakhai = HeirloomRecipe.objects.create(
            festival=nuakhai,
            dish_name="Nuakhai Steamed Manda Pitha with Jaggery-Coconut Core",
            slug="nuakhai-manda-pitha",
            region="Sambalpur, Western Odisha",
            prep_time_minutes=25,
            cooking_time_minutes=30,
            dietary_tag="Sattvic",
            cultural_story="Steamed inside fresh sal or banana leaves, Manda Pitha is the sacred offering prepared in every home for Nuakhai. A dough of freshly harvested new rice flour is worked into smooth balls, stuffed with fresh coconut cooked in dark liquid molasses and black pepper, and steamed gently until glossy.",
            ayurvedic_seasonal_benefit="During the late monsoon (Varsha Ritu), Agni (digestive fire) is naturally compromised by humidity. Steamed rice flour is gentle on digestion (Laghu), while crushed black pepper and green cardamom dispel Kapha accumulation and prevent respiratory congestion.",
            serving_base=4,
            cooking_vessel="Traditional Clay Steamer (Pitha Handi) or Brass Steamer"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_nuakhai, ingredient_name="Fresh Harvested Biali Raw Rice Flour", base_quantity=250.0, unit="grams", traditional_note="Stone ground from the newly harvested paddy"),
            RecipeIngredient(recipe=rec_nuakhai, ingredient_name="Fresh Grated Coconut", base_quantity=150.0, unit="grams", traditional_note="Freshly grated from sweet mature coconuts"),
            RecipeIngredient(recipe=rec_nuakhai, ingredient_name="Organic Palm / Sugarcane Jaggery", base_quantity=120.0, unit="grams", traditional_note="Melted into syrup with the coconut filling"),
            RecipeIngredient(recipe=rec_nuakhai, ingredient_name="Crushed Black Peppercorns (Gol Marich)", base_quantity=1.0, unit="tsp", traditional_note="Essential for Ayurvedic warmth and contrast"),
            RecipeIngredient(recipe=rec_nuakhai, ingredient_name="Green Cardamom Powder", base_quantity=0.5, unit="tsp", traditional_note="Freshly pounded for delicate aroma"),
            RecipeIngredient(recipe=rec_nuakhai, ingredient_name="Desi Ghee", base_quantity=1.0, unit="tbsp", traditional_note="For kneading the dough smooth"),
        ])

        # Capsules for Nuakhai
        c_n1 = CommunityCapsule.objects.create(
            user=users['soumya_nayak'],
            festival=nuakhai,
            title="Receiving Nabanna on Lotus Leaves in Our Sambalpur Home",
            village_town_name="Bargarh",
            state=states['Odisha'],
            family_tradition_story="At exactly 9:42 AM—the Lagana announced by the temple priests—our family of twenty sat cross-legged on the courtyard floor. My grandfather handed each of us a fresh green lotus leaf containing the Nabanna: crushed new paddy rice mixed with pure cow milk, jaggery, crushed sugarcane, banana, and holy basil. We closed our eyes and swallowed it reverently.",
            is_verified=True
        )
        c_n1.upvotes.add(users['ananya_iyer'], users['tapan_baruah'], users['harpreet_singh'], admin_user)

        c_n2 = CommunityCapsule.objects.create(
            user=users['ananya_iyer'],
            festival=nuakhai,
            title="The Reconciliation of Nuakhai Juhar Between Estranged Brothers",
            village_town_name="Balangir",
            state=states['Odisha'],
            family_tradition_story="My father and his elder brother had not spoken for three years over a property boundary dispute. But on Nuakhai afternoon, when the village brass drums sounded, my father walked to his brother's doorstep, knelt down, and touched his feet saying 'Nuakhai Juhar'. My uncle burst into tears and pulled him into a bear hug. All grudges vanished in ten seconds.",
            is_verified=True
        )
        c_n2.upvotes.add(users['soumya_nayak'], users['reshma_menon'])

        c_n3 = CommunityCapsule.objects.create(
            user=users['tapan_baruah'],
            festival=nuakhai,
            title="Drawing Jhoti Chita Rice Murals with Fingertips",
            village_town_name="Sambalpur",
            state=states['Odisha'],
            family_tradition_story="The women in our street wake before dawn to draw Jhoti Chita. They soak raw rice for three hours, grind it into a velvety white milk, and using a small piece of clean cotton cloth held between thumb and middle finger, sketch divine footprints of Goddess Lakshmi and stalks of paddy across the threshold.",
            is_verified=True
        )
        c_n3.upvotes.add(users['soumya_nayak'], users['stanzin_dorje'])

        c_n4 = CommunityCapsule.objects.create(
            user=users['chintan_patel'],
            festival=nuakhai,
            title="The Unstoppable Energy of Sambalpuri Dhol at Midnight",
            village_town_name="Kalahandi",
            state=states['Odisha'],
            family_tradition_story="After the Juhar ceremonies finish, the entire village gathers in the school playground. Three master drummers start with the slow Dalkhai beat, gradually accelerating until hundreds of women in red-and-black Sambalpuri sarees are dancing in concentric rotating circles. You cannot feel tired even if you try.",
            is_verified=True
        )
        c_n4.upvotes.add(users['soumya_nayak'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Nuakhai with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 7: ONAM (Kerala / South)
        # =========================================================================
        onam = Festival.objects.create(
            name="Onam",
            slug="onam",
            ritu='SHARAD',
            lunar_solar_timing="Chingam month (August–September) — Culmination on the sacred Thiruvonam asterism",
            harvest_cluster_tag="Post-Monsoon Harvest & Homecoming",
            featured=False,
            summary="Kerala's legendary 10-day egalitarian harvest festival celebrating the mythic homecoming of the benevolent Asura King Mahabali, celebrated through floral carpets (Pookkalam), grand banana-leaf feasts (Onasadya), and majestic snake-boat pageants (Vallam Kali).",
            mythological_historical_origin="Commemorates the golden reign of King Mahabali, during whose righteous rule all citizens were equal, deceit was nonexistent, and the land knew neither poverty nor theft. When the Devas grew insecure, Lord Vishnu descended as the dwarf sage Vamana, asking for three paces of land. Mahabali offered his own head for the third step, earning the divine boon to return to visit his beloved subjects every year on Thiruvonam day.",
            ecological_astronomical_significance="Celebrated when the torrential Southwest monsoon clouds part to reveal pristine blue skies and golden autumn sun. Marks the reaping of the monsoon paddy crop and the lush blooming of indigenous post-monsoon wildflowers in the Western Ghats rainforest belt.",
            primary_attire="Kasavu Mundu and Neriyathu handwoven from unbleached ivory cotton with gleaming gold zari temple borders",
            primary_art_form="Pookkalam (intricate multi-ring floral mandala carpet), Vallam Kali snake-boat regattas, Pulikkali tiger dances, and Kathakali"
        )
        onam.states.add(states['Kerala'])

        r1_onam = RitualStep.objects.create(
            festival=onam,
            step_order=1,
            ritual_title="Athachamayam & Pookkalam Floral Mandala Creation",
            time_of_day="Dawn (6:00 AM – 8:30 AM every day for 10 days)",
            description="Beginning on Atham asterism and culminating on Thiruvonam, young girls gather indigenous wild flora (Thumba, Kakka Poovu, Chethi, Chemparathy) to design concentric geometric floral mandalas on cowdung-purified front verandas, increasing in diameter every morning.",
            symbolic_meaning="A sacred welcome carpet for King Mahabali. Represents impermanent beauty, botanical harmony, and inviting divine grace into the domestic sphere.",
            scientific_ayurvedic_rationale="Aromatic botanical therapy: Plucking morning blossoms damp with dew stimulates olfactory nerve receptors; Thumba (Leucas aspera) and Tulsi petals possess antimicrobial volatile phytochemicals that deter post-monsoon airborne microbes around house thresholds."
        )

        r2_onam = RitualStep.objects.create(
            festival=onam,
            step_order=2,
            ritual_title="Vallam Kali: Snake Boat Regatta of Aranmula",
            time_of_day="Midday to Afternoon (1:30 PM – 5:00 PM)",
            description="Massive 100-foot-long Chundan Vallams (snake boats) carved from single Anjili tree trunks, propelled by up to 100 synchronized oarsmen and four coxswains, race across the Pamba river to the rhythmic cadence of Vanchipattu boat songs.",
            symbolic_meaning="Collective communal rhythm and maritime prowess: Transcending caste and community divides as Christian, Hindu, and Muslim oarsmen row in flawless unison.",
            scientific_ayurvedic_rationale="High-intensity cardiovascular aquatic training: Rowers maintain a peak heart rate and explosive core engagement for over two hours, building exceptional lung volume and vascular health."
        )

        r3_onam = RitualStep.objects.create(
            festival=onam,
            step_order=3,
            ritual_title="The Grand Onasadya: 26-Course Banana Leaf Banquet",
            time_of_day="Noon Feast (12:30 PM – 3:00 PM)",
            description="Families and guests sit cross-legged on reed mats before fresh green plantain leaves (tapered end to the diner's left). An opulent 26-dish purely vegetarian feast is served in strict sequence: Parippu, Sambar, Avial, Thoran, Olan, Kalan, Pachadi, Injipuli, ending with two varieties of slow-simmered Payasam.",
            symbolic_meaning="The radical ideal of egalitarian abundance: 'Kaanam Vittum Onam Unnanam' (Even if you must sell your land, feast on Onam) — ensuring that no human being remains hungry on this day.",
            scientific_ayurvedic_rationale="Six-taste (Shad-Rasa) complete nutritional balance: Incorporates Madhura (sweet), Amla (sour), Lavana (salty), Katu (pungent), Tikta (bitter), and Kashaya (astringent) in physiological order; Injipuli (ginger-tamarind) stimulates gastric acid secretion, coconut enzymes lubricate digestion, and plantain leaves impart antioxidant polyphenols."
        )

        rec_onam = HeirloomRecipe.objects.create(
            festival=onam,
            dish_name="Palada Pradhaman (Slow-Simmered Rice Flake & Milk Nectar)",
            slug="palada-pradhaman",
            region="Thrissur, Kerala",
            prep_time_minutes=20,
            cooking_time_minutes=60,
            dietary_tag="Sattvic",
            cultural_story="The undisputed king of all Kerala desserts, Palada Pradhaman is made by simmering handmade rice flakes (Ada) in whole cow milk for hours in a heavy bronze Uruli until the milk reduces to a delicate blush pink and thickens into celestial nectar perfumed with cardamom and roasted cashews.",
            ayurvedic_seasonal_benefit="In the post-monsoon Sharad Ritu, Pitta dosha naturally peaks due to sudden radiant sunlight. Cold-sweet milk preparations (Madhura rasa and Sheeta virya) soothe aggravated Pitta, coat the gastric mucosa, and restore restorative Ojas (vital essence).",
            serving_base=6,
            cooking_vessel="Traditional Heavy Bell-Metal Vengala Uruli"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_onam, ingredient_name="Rice Ada (Thin Sun-Dried Rice Flakes)", base_quantity=100.0, unit="grams", traditional_note="Soaked in boiling water until soft and drained"),
            RecipeIngredient(recipe=rec_onam, ingredient_name="Whole Fresh Cow Milk", base_quantity=1200.0, unit="ml", traditional_note="Full cream farm milk reduced slowly"),
            RecipeIngredient(recipe=rec_onam, ingredient_name="Raw Cane Sugar / Palm Sugar", base_quantity=200.0, unit="grams", traditional_note="Melted slowly to achieve the signature blush pink hue"),
            RecipeIngredient(recipe=rec_onam, ingredient_name="Pure Desi Cow Ghee", base_quantity=40.0, unit="ml", traditional_note="For frying cashews and raisins"),
            RecipeIngredient(recipe=rec_onam, ingredient_name="Crushed Green Cardamom Seeds", base_quantity=1.0, unit="tsp", traditional_note="Freshly powdered"),
            RecipeIngredient(recipe=rec_onam, ingredient_name="Whole Cashew Nuts & Golden Kishmish", base_quantity=30.0, unit="grams", traditional_note="Golden-toasted in ghee"),
        ])

        # Capsules for Onam
        c_o1 = CommunityCapsule.objects.create(
            user=users['reshma_menon'],
            festival=onam,
            title="The Ten-Day Pookkalam Competition on Our Thrissur Porch",
            village_town_name="Thrissur",
            state=states['Kerala'],
            family_tradition_story="From Atham to Thiruvonam, my sister and I would wake at 5:30 AM to forage wild Thumba flowers from the roadside hedges. On the tenth day, our floral carpet covered the entire portico—ten rings representing the ten deities, with a miniature clay Thrikkakara Appan (Vamana deity) consecrated in the center with red mud.",
            is_verified=True
        )
        c_o1.upvotes.add(users['ananya_iyer'], users['tapan_baruah'], users['harpreet_singh'], admin_user)

        c_o2 = CommunityCapsule.objects.create(
            user=users['ananya_iyer'],
            festival=onam,
            title="Serving 26 Dishes on Fresh Banana Leaves in Palakkad",
            village_town_name="Palakkad",
            state=states['Kerala'],
            family_tradition_story="Serving a Sadya is an exact science! The salt goes on the extreme left corner; the banana chips and sweet sarkara varatti just below it; the pickles in the upper left; the thoran, olan, and avial across the top; and the hot steaming parippu rice right in the center. Watching thirty cousins eating with their hands in pure silence is magical.",
            is_verified=True
        )
        c_o2.upvotes.add(users['reshma_menon'], users['soumya_nayak'])

        c_o3 = CommunityCapsule.objects.create(
            user=users['temjen_ao'],
            festival=onam,
            title="Cheering on the Pamba River for the Aranmula Snake Boat Regatta",
            village_town_name="Aranmula",
            state=states['Kerala'],
            family_tradition_story="Standing on the muddy banks of the Pamba river, you can hear the boatmen singing Vanchipattu long before the snake boats appear around the river bend. The rhythm of 100 oars slicing into the emerald water simultaneously sends shivers down your spine.",
            is_verified=True
        )
        c_o3.upvotes.add(users['reshma_menon'], users['chintan_patel'])

        c_o4 = CommunityCapsule.objects.create(
            user=users['harpreet_singh'],
            festival=onam,
            title="The Painted Tigers of Swaraj Round on Pulikkali Day",
            village_town_name="Thrissur",
            state=states['Kerala'],
            family_tradition_story="On the fourth day of Onam, hundreds of robust men have their bellies and chests painted like ferocious royal Bengal tigers and leopards with tempera colors. They dance to the frenetic beat of Chenda drums through the town square, making mock charges at children. It is wild, joyous, and unforgettable.",
            is_verified=True
        )
        c_o4.upvotes.add(users['reshma_menon'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Onam with full rituals, recipe, and capsules."))

        # =========================================================================
        # Festival 8: LOSAR (Ladakh & Himachal Pradesh / North)
        # =========================================================================
        losar = Festival.objects.create(
            name="Losar",
            slug="losar",
            ritu='SHISHIRA',
            lunar_solar_timing="Tibetan lunar 1st month / Winter Solstice (December–February) — High-altitude Trans-Himalayan New Year",
            harvest_cluster_tag="Trans-Himalayan Solar New Year",
            featured=False,
            summary="The sacred 15-day Tibetan Buddhist and Himalayan New Year festival celebrated across Ladakh, Spiti, and high montane monasteries through juniper-smoke purifications, Cham sacred mask dances, family ancestral banquets, and torchlight processions.",
            mythological_historical_origin="Dates to pre-Buddhist Bon shamanistic traditions of ancient Zhangzhung, where winter incense offerings were made to mountain guardian spirits (Lhas). In the 17th century CE, Ladakhi King Jamyang Namgyal advanced the celebration by two months prior to marching into battle against Baltistan, establishing the unique Ladakhi winter timing of Losar.",
            ecological_astronomical_significance="Occurs in the depths of high-altitude Himalayan winter (-20°C to -30°C) when mountain passes are snowbound and human survival depends on grain stores, dried yak cheese, and community solidarity. Marks the astronomical turning point where the sun begins its ascent over the Karakorams, melting glaciers for spring.",
            primary_attire="Heavy woolen burgundy Gonchas tied with silk Skerag sashes, silver Gau amulet reliquaries, and turquoise-encrusted Perak headdresses",
            primary_art_form="Cham monastic sacred mask dances with cymbals and long horn Dungchen, vibrant sand Mandalas, and Metho torchlight marches"
        )
        losar.states.add(states['Ladakh'], states['Himachal Pradesh'])

        r1_losar = RitualStep.objects.create(
            festival=losar,
            step_order=1,
            ritual_title="Metho: The Night Torchlight Procession of Expulsion",
            time_of_day="Nightfall (7:00 PM – 9:30 PM on Losar Eve)",
            description="Villagers and young lamas carry blazing pine-and-cedar wood torches (Metho) through every alley and room of their mud-brick homes, shouting mantras to banish negative spirits and disease, casting the glowing torches into a collective pyre outside the settlement.",
            symbolic_meaning="A ritual purging of psychic demons, stale karma, and winter griefs: Ensuring that no lingering misfortune from the past year enters the pristine New Year.",
            scientific_ayurvedic_rationale="High-altitude thermal sanitation: Burning resinous pine and juniperSamidha releases volatile pinene and cedrol oils that sterilize indoor mud-walled chambers prone to fungal buildup during sub-zero months of shut windows."
        )

        r2_losar = RitualStep.objects.create(
            festival=losar,
            step_order=2,
            ritual_title="Juniper Sang Smoke & Wind Horse (Lungta) Prayer Flags",
            time_of_day="Dawn (6:00 AM – 8:00 AM on Losar Day)",
            description="At dawn on New Year's Day, families ascend their snow-covered rooftops. They light fragrant juniper branches (Shukpa) in outdoor clay hearths, casting roasted barley flour (Tsampa) into the sky while hoisting vibrant new五-color Lungta (Wind Horse) prayer flags.",
            symbolic_meaning="Invoking the blessings of the Lhas (mountain deities) and spreading prayers of compassion, peace, and longevity across the winds of the earth.",
            scientific_ayurvedic_rationale="Respiratory stimulation in thin air: Himalayan Juniper smoke has documented bronchodilator properties, aiding lung alveolar expansion and oxygen uptake at 11,000+ feet altitude."
        )

        r3_losar = RitualStep.objects.create(
            festival=losar,
            step_order=3,
            ritual_title="Monastic Cham Mask Dances at Hemis & Thiksey",
            time_of_day="Midday (11:00 AM – 3:30 PM)",
            description="Monks dressed in silk brocade robes and hand-carved wooden masks representing wrathful deities (Dharmapalas) and protectors perform rhythmic, hypnotic dances in monastery courtyards accompanied by the blare of 10-foot-long brass Dungchen horns and deep cymbals.",
            symbolic_meaning="Triumph of enlightened wisdom over egoic ignorance: Transforming inner destructive emotions (greed, anger, delusion) into liberating protectors.",
            scientific_ayurvedic_rationale="Visual and sonic meditative entrainment: The deep 40-60 Hz soundwaves of the monastic horns and low vocal chanting trigger calming alpha and theta brainwave states, reducing winter anxiety and blood pressure."
        )

        rec_losar = HeirloomRecipe.objects.create(
            festival=losar,
            dish_name="Ladakhi Skyu (Hand-Rolled Wheat Pasta & Root Stew)",
            slug="ladakhi-skyu",
            region="Leh & Nubra Valley, Ladakh",
            prep_time_minutes=30,
            cooking_time_minutes=45,
            dietary_tag="Vegetarian",
            cultural_story="Skyu is the ancestral life-sustaining winter stew of the Trans-Himalayas. Mothers and daughters roll small thumb-sized dumplings of whole wheat dough, indenting each one with a thumbprint so it cradles the rich broth of dried winter turnip, potatoes, and yak butter.",
            ayurvedic_seasonal_benefit="In bitter sub-zero high-altitude cold, the body burns massive amounts of glycogen. Dense whole wheat dumplings combined with root vegetables and churned butter supply complex slow-burning carbohydrates and thermogenic fats that prevent hypothermia.",
            serving_base=4,
            cooking_vessel="Heavy Cast Iron Cauldron or Copper Handi"
        )
        RecipeIngredient.objects.bulk_create([
            RecipeIngredient(recipe=rec_losar, ingredient_name="Whole Wheat Flour (Atta)", base_quantity=300.0, unit="grams", traditional_note="Kneaded into a firm dough and hand-dimpled into thumbprint shapes"),
            RecipeIngredient(recipe=rec_losar, ingredient_name="Sun-Dried Winter Turnips (Nyungma)", base_quantity=60.0, unit="grams", traditional_note="Traditional sun-dried mountain turnips rehydrated in broth"),
            RecipeIngredient(recipe=rec_losar, ingredient_name="Mountain Potatoes diced", base_quantity=150.0, unit="grams", traditional_note="Locally grown cold-climate potatoes"),
            RecipeIngredient(recipe=rec_losar, ingredient_name="Desi Cow Ghee or Yak Butter", base_quantity=40.0, unit="grams", traditional_note="Supplies vital calories and unctuousness"),
            RecipeIngredient(recipe=rec_losar, ingredient_name="Black Cumin (Shahi Jeera) & Wild Himalayan Thyme", base_quantity=1.0, unit="tsp", traditional_note="Fragrant mountain herbs for digestion"),
            RecipeIngredient(recipe=rec_losar, ingredient_name="Warm Spring Broth", base_quantity=800.0, unit="ml", traditional_note="Slow-simmered with the pasta"),
        ])

        # Capsules for Losar
        c_ls1 = CommunityCapsule.objects.create(
            user=users['stanzin_dorje'],
            festival=losar,
            title="The Night Metho Torch Run Through Old Leh Bazaar",
            village_town_name="Leh",
            state=states['Ladakh'],
            family_tradition_story="At minus 18 degrees, the air in Leh Bazaar was so cold it froze your eyelashes. But as the conch sounded from Leh Palace, hundreds of us ignited our cedar torches. Running through the stone alleys chanting 'Don! Don! Metho Don!', holding the blazing fire above our heads, the entire town felt united in one fierce flame of life.",
            is_verified=True
        )
        c_ls1.upvotes.add(users['ananya_iyer'], users['tapan_baruah'], users['harpreet_singh'], admin_user)

        c_ls2 = CommunityCapsule.objects.create(
            user=users['harpreet_singh'],
            festival=losar,
            title="Hoisting Five-Color Prayer Flags on our Khardungla Terrace",
            village_town_name="Diskit, Nubra Valley",
            state=states['Ladakh'],
            family_tradition_story="At daybreak on Losar, my grandfather unties the old faded prayer flags and strings fresh ones across our roof. Blue for sky, white for air, red for fire, green for water, yellow for earth. As the gale winds snap them violently toward the Karakorams, we throw handfuls of roasted Tsampa barley flour shouting 'Ki Ki So So Lhagyalo!' (Victory to the Gods!).",
            is_verified=True
        )
        c_ls2.upvotes.add(users['stanzin_dorje'], users['chintan_patel'])

        c_ls3 = CommunityCapsule.objects.create(
            user=users['temjen_ao'],
            festival=losar,
            title="Rolling Skyu Thumbprint Pasta by the Bukhari Stove",
            village_town_name="Alchi",
            state=states['Ladakh'],
            family_tradition_story="In my host family's kitchen, the iron Bukhari wood-stove was glowing red hot. Four generations of women sat around a wooden board, rapidly rolling tiny spheres of wheat dough and pressing their thumbs into the center to make miniature concave cups. They can roll sixty in a minute without looking.",
            is_verified=True
        )
        c_ls3.upvotes.add(users['stanzin_dorje'], users['ananya_iyer'])

        c_ls4 = CommunityCapsule.objects.create(
            user=users['soumya_nayak'],
            festival=losar,
            title="Monastic Cham Dances in the Courtyard of Thiksey",
            village_town_name="Thiksey",
            state=states['Ladakh'],
            family_tradition_story="Surrounded by snow-capped Himalayan peaks, the lamas stepped out in silk robes and terrifying wooden masks of Mahakala. The blast of the 10-foot copper horns echoed off the mountain cliffs like thunder. You lose all sense of modern time.",
            is_verified=True
        )
        c_ls4.upvotes.add(users['stanzin_dorje'], admin_user)

        self.stdout.write(self.style.SUCCESS("✓ Seeded Losar with full rituals, recipe, and capsules."))

        # Attach generated festival banner images if present in media/festivals/
        banner_map = {
            'thai-pongal': 'festivals/pongal.jpg',
            'magh-bihu': 'festivals/magh_bihu.jpg',
            'lohri': 'festivals/lohri.jpg',
            'makar-sankranti-uttarayan': 'festivals/uttarayan.jpg',
            'hornbill-festival': 'festivals/hornbill.jpg',
            'nuakhai': 'festivals/nuakhai.jpg',
            'onam': 'festivals/onam.jpg',
            'losar': 'festivals/losar.jpg',
        }
        attached_count = 0
        for slug_val, rel_path in banner_map.items():
            abs_path = os.path.join(settings.MEDIA_ROOT, rel_path)
            if os.path.exists(abs_path):
                Festival.objects.filter(slug=slug_val).update(banner_image=rel_path)
                attached_count += 1
        self.stdout.write(self.style.SUCCESS(f"✓ Attached {attached_count} festival banner images from media/festivals/."))

        # Summary count
        self.stdout.write(self.style.SUCCESS(
            f"\n======================================================\n"
            f"🎉 SUCCESS: Database seeded successfully!\n"
            f"• Cultural Zones: {CulturalZone.objects.count()}\n"
            f"• Indian States: {IndianState.objects.count()}\n"
            f"• Festivals: {Festival.objects.count()}\n"
            f"• Ritual Steps (Lore vs Logic): {RitualStep.objects.count()}\n"
            f"• Heirloom Recipes: {HeirloomRecipe.objects.count()}\n"
            f"• Recipe Ingredients: {RecipeIngredient.objects.count()}\n"
            f"• Community Capsules: {CommunityCapsule.objects.count()} (All verified with upvotes)\n"
            f"• Admin User: admin (password: admin123)\n"
            f"======================================================\n"
        ))
