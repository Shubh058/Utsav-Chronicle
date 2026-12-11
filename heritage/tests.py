from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from heritage.models import (
    CulturalZone,
    IndianState,
    Festival,
    RitualStep,
    HeirloomRecipe,
    RecipeIngredient,
    CommunityCapsule
)


class CulturalAlmanacModelTests(TestCase):
    def setUp(self):
        self.zone = CulturalZone.objects.create(
            name="South",
            description="Peninsular India",
            climate_profile="Tropical maritime",
            color_code="#D97706"
        )
        self.state = IndianState.objects.create(
            name="Tamil Nadu",
            capital="Chennai",
            cultural_zone=self.zone,
            primary_languages="Tamil",
            svg_map_identifier="IN-TN",
            traditional_art_form="Kolam Art"
        )
        self.festival = Festival.objects.create(
            name="Thai Pongal",
            ritu="SHISHIRA",
            lunar_solar_timing="Thai 1st",
            harvest_cluster_tag="Winter Solstice Harvest",
            summary="Solar thanksgiving festival",
            mythological_historical_origin="Indra and Shiva lore",
            ecological_astronomical_significance="Solar transit into Capricorn",
            primary_attire="Kanchipuram Silk",
            primary_art_form="Rice-flour Kolam",
            featured=True
        )
        self.festival.states.add(self.state)

        self.step = RitualStep.objects.create(
            festival=self.festival,
            step_order=1,
            ritual_title="Surya Pongal",
            time_of_day="Brahma Muhurta",
            description="Boiling over the fresh clay pot",
            symbolic_meaning="Homage to Sun God",
            scientific_ayurvedic_rationale="Terracotta mineral infusion and Vitamin D phototherapy"
        )

        self.recipe = HeirloomRecipe.objects.create(
            festival=self.festival,
            dish_name="Sakkarai Pongal",
            region="Thanjavur",
            prep_time_minutes=15,
            cooking_time_minutes=35,
            dietary_tag="Sattvic",
            cultural_story="Clay pot sacred pudding",
            ayurvedic_seasonal_benefit="Warming palm jaggery iron and A2 ghee",
            serving_base=4
        )

        self.ingredient = RecipeIngredient.objects.create(
            recipe=self.recipe,
            ingredient_name="Raw Ponni Rice",
            base_quantity=200.0,
            unit="grams",
            traditional_note="Fresh harvest paddy"
        )

        self.user = User.objects.create_user(username="testuser", password="testpassword123")
        self.capsule = CommunityCapsule.objects.create(
            user=self.user,
            festival=self.festival,
            title="Ancestral Pongal in Madurai",
            village_town_name="Madurai",
            state=self.state,
            family_tradition_story="Clay pot boiled facing the sun",
            is_verified=True
        )

    def test_model_string_representations(self):
        self.assertIn("South", str(self.zone))
        self.assertIn("Tamil Nadu", str(self.state))
        self.assertIn("Thai Pongal", str(self.festival))
        self.assertIn("Step 1", str(self.step))
        self.assertIn("Sakkarai Pongal", str(self.recipe))
        self.assertIn("Ancestral Pongal", str(self.capsule))

    def test_custom_queryset_filters(self):
        # Featured
        self.assertEqual(Festival.objects.featured().count(), 1)
        # By zone
        self.assertEqual(Festival.objects.by_zone(self.zone.slug).count(), 1)
        # By ritu
        self.assertEqual(Festival.objects.by_ritu('SHISHIRA').count(), 1)
        # By harvest cluster
        self.assertEqual(Festival.objects.by_cluster("Winter Solstice Harvest").count(), 1)
        # Search
        self.assertEqual(Festival.objects.search("Pongal").count(), 1)
        self.assertEqual(Festival.objects.search("NonexistentQuery").count(), 0)

    def test_properties(self):
        self.assertEqual(self.recipe.total_time_minutes, 50)
        self.assertEqual(self.festival.ritu_simple, "Shishira")
        self.assertEqual(self.capsule.upvote_count, 0)
        self.capsule.upvotes.add(self.user)
        self.assertEqual(self.capsule.upvote_count, 1)


class CulturalAlmanacViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="contributor1", password="contributorpass123")
        self.zone = CulturalZone.objects.create(name="North", description="Northern Plains")
        self.state = IndianState.objects.create(name="Punjab", capital="Chandigarh", cultural_zone=self.zone, svg_map_identifier="IN-PB")
        self.festival = Festival.objects.create(
            name="Lohri",
            slug="lohri",
            ritu="SHISHIRA",
            lunar_solar_timing="Eve of Makar Sankranti",
            harvest_cluster_tag="Winter Solstice Harvest",
            summary="Northern harvest festival",
            featured=True
        )
        self.festival.states.add(self.state)
        self.capsule = CommunityCapsule.objects.create(
            user=self.user,
            festival=self.festival,
            title="Lohri in Tarn Taran",
            village_town_name="Tarn Taran",
            state=self.state,
            family_tradition_story="Bonfire singing with Dulla Bhatti verses",
            is_verified=True
        )

    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lohri")
        self.assertContains(response, "THE LIVING")

    def test_festival_detail_view(self):
        response = self.client.get(reverse('festival_detail', kwargs={'slug': 'lohri'}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lohri")
        self.assertContains(response, "Lore vs. Logic")

    def test_compare_view(self):
        response = self.client.get(reverse('compare') + '?cluster=Winter+Solstice+Harvest')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Parallel Traditions Comparator")
        self.assertContains(response, "Lohri")

    def test_capsules_list_view(self):
        response = self.client.get(reverse('capsules_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Lohri in Tarn Taran")

    def test_insights_view(self):
        response = self.client.get(reverse('insights'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Cultural Heritage Analytics")
        self.assertContains(response, "rituChart")

    def test_regional_explorer_view(self):
        response = self.client.get(reverse('regional_explorer') + f"?zone={self.zone.slug}")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "North")

    def test_api_festivals_search(self):
        response = self.client.get(reverse('api_festivals_search') + '?q=Lohri')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['count'], 1)
        self.assertEqual(data['festivals'][0]['name'], 'Lohri')

    def test_diya_upvote_endpoint(self):
        # Anonymous should be 401
        response = self.client.post(reverse('api_capsule_upvote', kwargs={'capsule_id': self.capsule.id}))
        self.assertEqual(response.status_code, 401)

        # Authenticated should toggle upvote
        self.client.login(username="contributor1", password="contributorpass123")
        response = self.client.post(reverse('api_capsule_upvote', kwargs={'capsule_id': self.capsule.id}))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['upvoted'])
        self.assertEqual(data['upvote_count'], 1)

        # Toggle again removes upvote
        response = self.client.post(reverse('api_capsule_upvote', kwargs={'capsule_id': self.capsule.id}))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertFalse(data['upvoted'])
        self.assertEqual(data['upvote_count'], 0)

    def test_capsule_submission(self):
        # Anonymous redirects to login
        response = self.client.get(reverse('capsule_submit'))
        self.assertEqual(response.status_code, 302)

        # Authenticated can submit
        self.client.login(username="contributor1", password="contributorpass123")
        post_data = {
            'title': 'New Village Tradition',
            'festival': self.festival.id,
            'state': self.state.id,
            'village_town_name': 'Amritsar',
            'family_tradition_story': 'Special mustard leaf tempering passed down from my great grandmother.'
        }
        response = self.client.post(reverse('capsule_submit'), post_data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(CommunityCapsule.objects.filter(title='New Village Tradition').exists())
