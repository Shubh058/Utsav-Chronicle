from django.contrib import admin
from django.utils.html import format_html
from .models import (
    CulturalZone,
    IndianState,
    Festival,
    RitualStep,
    HeirloomRecipe,
    RecipeIngredient,
    CommunityCapsule
)

admin.site.site_header = "Utsav-Chronicle Administration"
admin.site.site_title = "Cultural & Culinary Almanac Admin"
admin.site.index_title = "National Cultural Heritage Repository"


class RitualStepInline(admin.StackedInline):
    model = RitualStep
    extra = 1
    classes = ['collapse']
    fields = ('step_order', 'ritual_title', 'time_of_day', 'description', 'symbolic_meaning', 'scientific_ayurvedic_rationale')


class HeirloomRecipeInline(admin.StackedInline):
    model = HeirloomRecipe
    extra = 0
    show_change_link = True
    fields = ('dish_name', 'region', 'dietary_tag', 'prep_time_minutes', 'cooking_time_minutes', 'serving_base', 'cooking_vessel')


class RecipeIngredientInline(admin.TabularInline):
    model = RecipeIngredient
    extra = 2
    fields = ('ingredient_name', 'base_quantity', 'unit', 'traditional_note')


@admin.register(CulturalZone)
class CulturalZoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color_badge', 'states_count_display', 'festivals_count_display')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description', 'climate_profile')

    def color_badge(self, obj):
        return format_html(
            '<span style="background-color: {}; padding: 3px 10px; border-radius: 4px; color: #fff; font-weight: bold;">{}</span>',
            obj.color_code, obj.color_code
        )
    color_badge.short_description = "Color Palette"

    def states_count_display(self, obj):
        return obj.total_states_count
    states_count_display.short_description = "States"

    def festivals_count_display(self, obj):
        return obj.total_festivals_count
    festivals_count_display.short_description = "Festivals"


@admin.register(IndianState)
class IndianStateAdmin(admin.ModelAdmin):
    list_display = ('name', 'capital', 'cultural_zone', 'svg_map_identifier', 'primary_languages', 'active_festivals_count')
    list_filter = ('cultural_zone',)
    search_fields = ('name', 'capital', 'primary_languages', 'traditional_art_form')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Festival)
class FestivalAdmin(admin.ModelAdmin):
    list_display = ('name', 'ritu_badge', 'harvest_cluster_tag', 'featured', 'states_display', 'steps_count', 'recipes_count', 'capsules_count')
    list_filter = ('ritu', 'harvest_cluster_tag', 'featured', 'states__cultural_zone')
    search_fields = ('name', 'summary', 'mythological_historical_origin', 'ecological_astronomical_significance', 'harvest_cluster_tag')
    prepopulated_fields = {'slug': ('name',)}
    filter_horizontal = ('states',)
    inlines = [RitualStepInline, HeirloomRecipeInline]
    actions = ['mark_as_featured', 'remove_from_featured']

    def ritu_badge(self, obj):
        return format_html(
            '<span style="background-color: #1E1B4B; color: #F59E0B; padding: 3px 8px; border-radius: 4px; font-weight: 600;">{}</span>',
            obj.ritu_simple
        )
    ritu_badge.short_description = "Ritu (Season)"

    def states_display(self, obj):
        return ", ".join([s.name for s in obj.states.all()[:3]]) + ("..." if obj.states.count() > 3 else "")
    states_display.short_description = "Celebrated In"

    def steps_count(self, obj):
        return obj.ritual_steps.count()
    steps_count.short_description = "Rituals"

    def recipes_count(self, obj):
        return obj.recipes.count()
    recipes_count.short_description = "Recipes"

    def capsules_count(self, obj):
        return obj.community_capsules.count()
    capsules_count.short_description = "Capsules"

    @admin.action(description="Feature selected festivals on homepage")
    def mark_as_featured(self, request, queryset):
        count = queryset.update(featured=True)
        self.message_user(request, f"Marked {count} festival(s) as featured.")

    @admin.action(description="Remove selected festivals from featured")
    def remove_from_featured(self, request, queryset):
        count = queryset.update(featured=False)
        self.message_user(request, f"Removed {count} festival(s) from featured.")


@admin.register(RitualStep)
class RitualStepAdmin(admin.ModelAdmin):
    list_display = ('festival', 'step_order', 'ritual_title', 'time_of_day')
    list_filter = ('festival', 'time_of_day')
    search_fields = ('ritual_title', 'description', 'symbolic_meaning', 'scientific_ayurvedic_rationale')
    list_editable = ('step_order', 'time_of_day')


@admin.register(HeirloomRecipe)
class HeirloomRecipeAdmin(admin.ModelAdmin):
    list_display = ('dish_name', 'festival', 'region', 'dietary_badge', 'prep_time_minutes', 'cooking_time_minutes', 'serving_base')
    list_filter = ('dietary_tag', 'festival', 'region')
    search_fields = ('dish_name', 'region', 'cultural_story', 'ayurvedic_seasonal_benefit')
    prepopulated_fields = {'slug': ('dish_name',)}
    inlines = [RecipeIngredientInline]

    def dietary_badge(self, obj):
        colors = {
            'Sattvic': '#059669',
            'Vegetarian': '#16A34A',
            'Coastal': '#0284C7',
            'Tribal/Indigenous': '#D97706',
            'Vegan': '#10B981'
        }
        color = colors.get(obj.dietary_tag, '#4B5563')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.8em; font-weight: bold;">{}</span>',
            color, obj.dietary_tag
        )
    dietary_badge.short_description = "Dietary Profile"


@admin.register(RecipeIngredient)
class RecipeIngredientAdmin(admin.ModelAdmin):
    list_display = ('recipe', 'ingredient_name', 'base_quantity', 'unit', 'traditional_note')
    list_filter = ('recipe__festival', 'unit')
    search_fields = ('ingredient_name', 'traditional_note', 'recipe__dish_name')


@admin.register(CommunityCapsule)
class CommunityCapsuleAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'state', 'festival', 'village_town_name', 'is_verified', 'upvote_count_display', 'created_at')
    list_filter = ('is_verified', 'state', 'festival', 'created_at')
    search_fields = ('title', 'village_town_name', 'family_tradition_story', 'user__username')
    list_editable = ('is_verified',)
    actions = ['approve_and_verify_capsules', 'unverify_capsules']

    def verified_badge(self, obj):
        if obj.is_verified:
            return format_html(
                '<span style="background-color: #059669; color: white; padding: 2px 8px; border-radius: 4px; font-weight: bold; font-size: 0.8em;">✓ VERIFIED</span>'
            )
        return format_html(
            '<span style="background-color: #9CA3AF; color: white; padding: 2px 8px; border-radius: 4px; font-weight: bold; font-size: 0.8em;">PENDING</span>'
        )
    verified_badge.short_description = "Status"

    def upvote_count_display(self, obj):
        return format_html('🪔 <strong>{}</strong>', obj.upvote_count)
    upvote_count_display.short_description = "Diyas (Upvotes)"

    @admin.action(description="Approve & Verify Selected Community Capsules")
    def approve_and_verify_capsules(self, request, queryset):
        updated = queryset.update(is_verified=True)
        self.message_user(request, f"Successfully approved & verified {updated} community heritage capsule(s).")

    @admin.action(description="Mark selected capsules as Unverified / Pending")
    def unverify_capsules(self, request, queryset):
        updated = queryset.update(is_verified=False)
        self.message_user(request, f"Marked {updated} capsule(s) as unverified/pending.")
