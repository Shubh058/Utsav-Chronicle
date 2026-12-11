from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.urls import reverse
from django.db.models import Q


class CulturalZone(models.Model):
    ZONE_CHOICES = [
        ('North', 'North India (Uttarapatha)'),
        ('South', 'South India (Dakshinapatha)'),
        ('East', 'East India (Prachya)'),
        ('West', 'West India (Pratichya)'),
        ('North-East', 'North-East India (Ashtalakshmi)'),
        ('Central', 'Central India (Madhya Desha)'),
    ]

    name = models.CharField(max_length=50, choices=ZONE_CHOICES, unique=True)
    slug = models.SlugField(max_length=60, unique=True, blank=True)
    description = models.TextField(help_text="Historical, geographical, and cultural overview of this zone.")
    climate_profile = models.TextField(help_text="Seasonal transitions, monsoon rhythms, and agricultural patterns.")
    color_code = models.CharField(max_length=20, default="#D97706", help_text="Hex code or Tailwind color theme.")
    icon_name = models.CharField(max_length=50, default="sun", help_text="Symbolic motif icon identifier.")

    class Meta:
        verbose_name = "Cultural Zone"
        verbose_name_plural = "Cultural Zones"
        ordering = ['name']

    def __str__(self):
        return self.get_name_display()

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def total_festivals_count(self):
        return Festival.objects.filter(states__cultural_zone=self).distinct().count()

    @property
    def total_states_count(self):
        return self.states.count()


class IndianState(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    capital = models.CharField(max_length=100)
    cultural_zone = models.ForeignKey(CulturalZone, on_delete=models.CASCADE, related_name='states')
    primary_languages = models.CharField(max_length=255, help_text="e.g. Tamil, Assamese, Punjabi, Gujarati")
    svg_map_identifier = models.CharField(
        max_length=20, 
        help_text="ISO/SVG state code (e.g. IN-TN, IN-AS, IN-PB, IN-GJ, IN-NL, IN-OR, IN-KL, IN-LA)"
    )
    traditional_art_form = models.CharField(max_length=200, help_text="Signature folk/classical art or craft.")
    summary = models.TextField(blank=True, help_text="Brief cultural essence of the state.")

    class Meta:
        verbose_name = "Indian State / UT"
        verbose_name_plural = "Indian States & UTs"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.cultural_zone.name})"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def active_festivals_count(self):
        return self.festivals.count()


class FestivalQuerySet(models.QuerySet):
    def featured(self):
        return self.filter(featured=True)

    def by_zone(self, zone_slug):
        if not zone_slug or zone_slug == 'all':
            return self
        return self.filter(states__cultural_zone__slug=zone_slug).distinct()

    def by_ritu(self, ritu):
        if not ritu or ritu == 'all':
            return self
        return self.filter(ritu=ritu)

    def by_cluster(self, cluster_tag):
        if not cluster_tag or cluster_tag == 'all':
            return self
        return self.filter(harvest_cluster_tag__iexact=cluster_tag)

    def search(self, query):
        if not query:
            return self
        return self.filter(
            Q(name__icontains=query) |
            Q(summary__icontains=query) |
            Q(mythological_historical_origin__icontains=query) |
            Q(ecological_astronomical_significance__icontains=query) |
            Q(harvest_cluster_tag__icontains=query) |
            Q(states__name__icontains=query)
        ).distinct()


class FestivalManager(models.Manager):
    def get_queryset(self):
        return FestivalQuerySet(self.model, using=self._db)

    def featured(self):
        return self.get_queryset().featured()

    def by_zone(self, zone_slug):
        return self.get_queryset().by_zone(zone_slug)

    def by_ritu(self, ritu):
        return self.get_queryset().by_ritu(ritu)

    def by_cluster(self, cluster_tag):
        return self.get_queryset().by_cluster(cluster_tag)

    def search(self, query):
        return self.get_queryset().search(query)


class Festival(models.Model):
    RITU_CHOICES = [
        ('VASANTA', 'Vasanta (Spring — Chaitra & Vaishakha)'),
        ('GRISHMA', 'Grishma (Summer — Jyeshtha & Ashadha)'),
        ('VARSHA', 'Varsha (Monsoon — Shravana & Bhadrapada)'),
        ('SHARAD', 'Sharad (Autumn — Ashvina & Kartika)'),
        ('HEMANTA', 'Hemanta (Pre-Winter — Margashirsha & Pausha)'),
        ('SHISHIRA', 'Shishira (Winter — Magha & Phalguna)'),
    ]

    name = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    states = models.ManyToManyField(IndianState, related_name='festivals')
    ritu = models.CharField(
        max_length=20, 
        choices=RITU_CHOICES, 
        default='SHISHIRA',
        help_text="Vedic seasonal calendar division (Shad-Ritu)."
    )
    lunar_solar_timing = models.CharField(
        max_length=255, 
        help_text="e.g. 'Thai 1st / Makara Sankranti — Solar ingress into Capricorn (Sun northward transit)'"
    )
    harvest_cluster_tag = models.CharField(
        max_length=100, 
        help_text="Cluster tag for parallel celebrations across India (e.g. 'Winter Solstice Harvest', 'Spring Equinox', 'Monsoon Sowing')"
    )
    summary = models.TextField(help_text="Editorial synopsis of the festival.")
    mythological_historical_origin = models.TextField(help_text="Sacred lore, puranic legends, oral memory, and folk history.")
    ecological_astronomical_significance = models.TextField(help_text="Scientific, ecological, circadian, and astronomical rationale.")
    primary_attire = models.CharField(max_length=255, help_text="Ceremonial dress, textiles, and ornaments.")
    primary_art_form = models.CharField(max_length=255, help_text="Traditional floor art, dances, music, or bonfire architecture.")
    banner_image = models.ImageField(upload_to='festivals/', blank=True, null=True)
    featured = models.BooleanField(default=False, help_text="Showcase on home hero banner.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = FestivalManager()

    class Meta:
        verbose_name = "Festival"
        verbose_name_plural = "Festivals"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} [{self.get_ritu_display().split('(')[0].strip()}]"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('festival_detail', kwargs={'slug': self.slug})

    @property
    def ritu_simple(self):
        return self.get_ritu_display().split('(')[0].strip()

    @property
    def states_list_display(self):
        return ", ".join([state.name for state in self.states.all()])

    @property
    def ritual_steps_count(self):
        return self.ritual_steps.count()

    @property
    def recipes_count(self):
        return self.recipes.count()

    @property
    def capsules_count(self):
        return self.community_capsules.count()


class RitualStep(models.Model):
    festival = models.ForeignKey(Festival, on_delete=models.CASCADE, related_name='ritual_steps')
    step_order = models.PositiveIntegerField(default=1, help_text="Chronological sequence of the ritual.")
    ritual_title = models.CharField(max_length=200, help_text="e.g. 'Surya Pongal: The Boiling Over Ceremony'")
    time_of_day = models.CharField(
        max_length=100, 
        default="Brahma Muhurta (Dawn)", 
        help_text="Optimal astronomical/biological time for the rite."
    )
    description = models.TextField(help_text="Detailed procedural description of the ceremony.")
    symbolic_meaning = models.TextField(help_text="The Lore: Sacred metaphor, deity invocation, and ancestral symbolism.")
    scientific_ayurvedic_rationale = models.TextField(
        help_text="The Logic: Thermal physics, detoxification, microbial control, seasonal circadian regulation, or soil ecology."
    )

    class Meta:
        verbose_name = "Ritual Step (Lore vs Logic)"
        verbose_name_plural = "Ritual Steps (Lore vs Logic)"
        ordering = ['step_order']

    def __str__(self):
        return f"{self.festival.name} — Step {self.step_order}: {self.ritual_title}"


class HeirloomRecipe(models.Model):
    DIETARY_CHOICES = [
        ('Sattvic', 'Sattvic (Pure, No Onion/Garlic, Mind-Clarifying)'),
        ('Vegetarian', 'Vegetarian (Plant & Dairy Abundance)'),
        ('Coastal', 'Coastal & Marine (Seafood & Coconut)'),
        ('Tribal/Indigenous', 'Tribal & Indigenous Wild Harvest'),
        ('Vegan', 'Vegan / Strictly Plant-Based'),
    ]

    festival = models.ForeignKey(Festival, on_delete=models.CASCADE, related_name='recipes')
    dish_name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, blank=True)
    region = models.CharField(max_length=120, help_text="e.g. 'Chettinad, Tamil Nadu' or 'Majuli, Assam'")
    prep_time_minutes = models.PositiveIntegerField(default=20)
    cooking_time_minutes = models.PositiveIntegerField(default=35)
    dietary_tag = models.CharField(max_length=50, choices=DIETARY_CHOICES, default='Sattvic')
    cultural_story = models.TextField(help_text="The heirloom lore and ancestral culinary memory behind this dish.")
    ayurvedic_seasonal_benefit = models.TextField(
        help_text="Therapeutic seasonal nutrition: Dosha pacification, thermal energy balance, bioavailable micronutrients."
    )
    serving_base = models.PositiveIntegerField(default=4, help_text="Baseline portion size for ingredient multipliers.")
    cooking_vessel = models.CharField(
        max_length=150, 
        default="Terracotta Clay Pot (Manpaanai)", 
        help_text="Traditional earthenware, bronze, or cast iron cookware used."
    )
    recipe_image = models.ImageField(upload_to='recipes/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Heirloom Recipe"
        verbose_name_plural = "Heirloom Recipes"
        ordering = ['dish_name']

    def __str__(self):
        return f"{self.dish_name} ({self.festival.name})"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.dish_name}-{self.festival.slug}")
        super().save(*args, **kwargs)

    @property
    def total_time_minutes(self):
        return self.prep_time_minutes + self.cooking_time_minutes


class RecipeIngredient(models.Model):
    recipe = models.ForeignKey(HeirloomRecipe, on_delete=models.CASCADE, related_name='ingredients')
    ingredient_name = models.CharField(max_length=150, help_text="e.g. 'Fresh Raw Harvest Rice' or 'Palm Jaggery'")
    base_quantity = models.FloatField(help_text="Quantity calibrated for the base serving size.")
    unit = models.CharField(max_length=50, help_text="e.g. grams, ml, cups, tbsp, tsp, pieces, handfuls")
    traditional_note = models.CharField(
        max_length=255, 
        blank=True, 
        help_text="e.g. 'Use unrefined organic jaggery; avoids refined white sugar for winter warmth'"
    )

    class Meta:
        verbose_name = "Recipe Ingredient"
        verbose_name_plural = "Recipe Ingredients"

    def __str__(self):
        return f"{self.base_quantity} {self.unit} {self.ingredient_name}"


class CommunityCapsule(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='capsules')
    festival = models.ForeignKey(
        Festival, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='community_capsules',
        help_text="Select a festival, or leave blank for a hyper-local unlisted village celebration."
    )
    title = models.CharField(max_length=200, help_text="e.g. 'Our Ancestral Bhelaghar Vigil in Bokakhat'")
    village_town_name = models.CharField(max_length=150, help_text="Hyper-local village, town, or ancestral settlement.")
    state = models.ForeignKey(IndianState, on_delete=models.CASCADE, related_name='capsules')
    family_tradition_story = models.TextField(
        help_text="Oral family lore, rare ritual variations, grandmother's secret recipe, or village customs."
    )
    photo = models.ImageField(upload_to='capsules/', blank=True, null=True)
    is_verified = models.BooleanField(
        default=False, 
        db_index=True, 
        help_text="Admin verified authentic living tradition."
    )
    upvotes = models.ManyToManyField(User, blank=True, related_name='upvoted_capsules')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Community Heritage Capsule"
        verbose_name_plural = "Community Heritage Capsules"
        ordering = ['-created_at']

    def __str__(self):
        status = "Verified" if self.is_verified else "Pending Review"
        return f"[{status}] {self.title} — {self.village_town_name}, {self.state.name}"

    @property
    def upvote_count(self):
        return self.upvotes.count()
