from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils.text import slugify
from .models import Festival, IndianState, CulturalZone, HeirloomRecipe, CommunityCapsule


@receiver(pre_save, sender=Festival)
def ensure_festival_slug(sender, instance, **kwargs):
    if not instance.slug:
        base_slug = slugify(instance.name)
        instance.slug = base_slug


@receiver(pre_save, sender=IndianState)
def ensure_state_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = slugify(instance.name)


@receiver(pre_save, sender=CulturalZone)
def ensure_zone_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = slugify(instance.name)


@receiver(pre_save, sender=HeirloomRecipe)
def ensure_recipe_slug(sender, instance, **kwargs):
    if not instance.slug:
        instance.slug = slugify(f"{instance.dish_name}-{instance.festival.slug if instance.festival_id else 'dish'}")


@receiver(post_save, sender=CommunityCapsule)
def notify_new_capsule(sender, instance, created, **kwargs):
    if created:
        print(f"[Cultural Almanac Signal] New community capsule submitted: '{instance.title}' from {instance.village_town_name}, {instance.state.name} (Verified: {instance.is_verified})")
