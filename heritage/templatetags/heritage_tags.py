from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter(name='has_upvoted')
def has_upvoted(capsule, user):
    if not user.is_authenticated:
        return False
    return capsule.upvotes.filter(id=user.id).exists()

@register.filter(name='ritu_bg_color')
def ritu_bg_color(ritu_code):
    colors = {
        'VASANTA': 'from-emerald-700 to-teal-900 border-emerald-500',
        'GRISHMA': 'from-amber-600 to-orange-900 border-amber-500',
        'VARSHA': 'from-blue-700 to-indigo-950 border-blue-400',
        'SHARAD': 'from-yellow-600 to-amber-900 border-yellow-500',
        'HEMANTA': 'from-rose-800 to-stone-900 border-rose-500',
        'SHISHIRA': 'from-indigo-800 to-slate-950 border-indigo-400',
    }
    return colors.get(ritu_code, 'from-amber-700 to-indigo-950 border-amber-500')

@register.filter(name='dietary_badge_class')
def dietary_badge_class(dietary_tag):
    badges = {
        'Sattvic': 'bg-emerald-100 text-emerald-800 border-emerald-300 dark:bg-emerald-950/70 dark:text-emerald-300',
        'Vegetarian': 'bg-green-100 text-green-800 border-green-300 dark:bg-green-950/70 dark:text-green-300',
        'Coastal': 'bg-sky-100 text-sky-800 border-sky-300 dark:bg-sky-950/70 dark:text-sky-300',
        'Tribal/Indigenous': 'bg-amber-100 text-amber-800 border-amber-300 dark:bg-amber-950/70 dark:text-amber-300',
        'Vegan': 'bg-teal-100 text-teal-800 border-teal-300 dark:bg-teal-950/70 dark:text-teal-300',
    }
    return badges.get(dietary_tag, 'bg-stone-100 text-stone-800 border-stone-300')

@register.simple_tag
def fallback_festival_pattern(festival_id, name):
    palettes = [
        ("from-amber-600 via-orange-700 to-indigo-950", "#F59E0B"),
        ("from-indigo-900 via-purple-900 to-slate-950", "#A855F7"),
        ("from-red-800 via-rose-900 to-indigo-950", "#FB7185"),
        ("from-emerald-800 via-teal-900 to-slate-950", "#34D399"),
        ("from-yellow-700 via-amber-800 to-stone-950", "#FBBF24"),
    ]
    idx = (festival_id or 1) % len(palettes)
    gradient, accent = palettes[idx]
    
    svg = f'''
    <div class="w-full h-full bg-gradient-to-br {gradient} flex flex-col items-center justify-center p-6 text-center relative overflow-hidden select-none">
        <div class="absolute inset-0 opacity-10 bg-[radial-gradient(#fff_1px,transparent_1px)] [background-size:16px_16px]"></div>
        <svg class="w-20 h-20 text-white/30 mb-3 animate-pulse" viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="1.5">
            <circle cx="50" cy="50" r="42" stroke="{accent}" stroke-dasharray="4 2"/>
            <circle cx="50" cy="50" r="28" stroke="currentColor"/>
            <polygon points="50,15 58,38 82,38 63,53 70,76 50,62 30,76 37,53 18,38 42,38" fill="none" stroke="{accent}"/>
            <circle cx="50" cy="50" r="8" fill="{accent}" opacity="0.7"/>
        </svg>
        <span class="font-serif text-amber-200/90 text-sm tracking-wider uppercase drop-shadow-sm font-semibold">{name}</span>
    </div>
    '''
    return mark_safe(svg)
