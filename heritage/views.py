import json
from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse, HttpResponseBadRequest
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db.models import Count, Q
from django.core.paginator import Paginator

from .models import (
    CulturalZone,
    IndianState,
    Festival,
    RitualStep,
    HeirloomRecipe,
    RecipeIngredient,
    CommunityCapsule
)
from .forms import CommunityCapsuleForm, UserRegistrationForm


def global_almanac_context(request):
    """Context processor providing high-level almanac metadata across templates."""
    return {
        'nav_zones': CulturalZone.objects.all(),
        'all_ritus': Festival.RITU_CHOICES,
        'total_festivals_count': Festival.objects.count(),
        'total_recipes_count': HeirloomRecipe.objects.count(),
        'total_steps_count': RitualStep.objects.count(),
        'total_capsules_count': CommunityCapsule.objects.filter(is_verified=True).count(),
    }


def home_view(request):
    """Cultural Almanac Dashboard: Hero, Spotlight, Regional Explorer & Dynamic Filters."""
    selected_zone = request.GET.get('zone', 'all')
    selected_ritu = request.GET.get('ritu', 'all')
    selected_cluster = request.GET.get('cluster', 'all')
    search_query = request.GET.get('q', '').strip()

    festivals = Festival.objects.all()

    if selected_zone and selected_zone != 'all':
        festivals = festivals.filter(states__cultural_zone__slug=selected_zone).distinct()
    if selected_ritu and selected_ritu != 'all':
        festivals = festivals.filter(ritu=selected_ritu)
    if selected_cluster and selected_cluster != 'all':
        festivals = festivals.filter(harvest_cluster_tag__iexact=selected_cluster)
    if search_query:
        festivals = festivals.search(search_query)

    # Spotlight Festival: Featured festival or Thai Pongal / Makar Sankranti
    spotlight_festival = Festival.objects.filter(featured=True).first()
    if not spotlight_festival:
        spotlight_festival = Festival.objects.filter(slug='pongal').first() or Festival.objects.first()

    # Cultural zones and states
    zones = CulturalZone.objects.prefetch_related('states').all()

    # Harvest clusters available
    harvest_clusters = (
        Festival.objects.values_list('harvest_cluster_tag', flat=True)
        .distinct()
        .exclude(harvest_cluster_tag='')
    )

    # Recent verified capsules
    recent_capsules = CommunityCapsule.objects.filter(is_verified=True).select_related('user', 'state', 'festival')[:4]

    context = {
        'spotlight_festival': spotlight_festival,
        'festivals': festivals,
        'zones': zones,
        'harvest_clusters': harvest_clusters,
        'recent_capsules': recent_capsules,
        'selected_zone': selected_zone,
        'selected_ritu': selected_ritu,
        'selected_cluster': selected_cluster,
        'search_query': search_query,
    }
    return render(request, 'heritage/home.html', context)


def festival_detail_view(request, slug):
    """
    Deep-Dive Festival Detail Page:
    - Lore vs Logic Dual-Perspective Switcher for each RitualStep
    - Heirloom Kitchen with Interactive Serving Size Scaler & Ingredient Checklist
    - Parallel traditions in the same seasonal cluster
    """
    festival = get_object_or_404(
        Festival.objects.prefetch_related('states__cultural_zone', 'ritual_steps', 'recipes__ingredients'),
        slug=slug
    )
    
    ritual_steps = festival.ritual_steps.all().order_by('step_order')
    recipes = festival.recipes.all().prefetch_related('ingredients')
    
    # Parallel festivals in the same harvest cluster
    parallel_festivals = (
        Festival.objects.filter(harvest_cluster_tag=festival.harvest_cluster_tag)
        .exclude(id=festival.id)
        .prefetch_related('states')[:3]
    )
    
    # Community capsules for this festival
    festival_capsules = (
        CommunityCapsule.objects.filter(festival=festival, is_verified=True)
        .select_related('user', 'state')
        .order_by('-created_at')[:6]
    )

    context = {
        'festival': festival,
        'ritual_steps': ritual_steps,
        'recipes': recipes,
        'parallel_festivals': parallel_festivals,
        'festival_capsules': festival_capsules,
    }
    return render(request, 'heritage/festival_detail.html', context)


def compare_view(request):
    """
    Parallel Traditions Comparator:
    Visual side-by-side comparison engine grouping parallel celebrations across India
    (e.g., Pongal in Tamil Nadu vs. Magh Bihu in Assam vs. Uttarayan in Gujarat vs. Lohri in Punjab).
    """
    selected_cluster = request.GET.get('cluster', 'Winter Solstice Harvest')
    all_clusters = (
        Festival.objects.values_list('harvest_cluster_tag', flat=True)
        .distinct()
        .exclude(harvest_cluster_tag='')
    )

    # Allow custom festival selection via query params e.g. ?ids=1,2,3
    custom_ids = request.GET.get('ids', '')
    if custom_ids:
        try:
            id_list = [int(i.strip()) for i in custom_ids.split(',') if i.strip().isdigit()]
            festivals = (
                Festival.objects.filter(id__in=id_list)
                .prefetch_related('states__cultural_zone', 'ritual_steps', 'recipes__ingredients')
            )
        except Exception:
            festivals = (
                Festival.objects.filter(harvest_cluster_tag__iexact=selected_cluster)
                .prefetch_related('states__cultural_zone', 'ritual_steps', 'recipes__ingredients')
            )
    else:
        festivals = (
            Festival.objects.filter(harvest_cluster_tag__iexact=selected_cluster)
            .prefetch_related('states__cultural_zone', 'ritual_steps', 'recipes__ingredients')
        )

    all_festivals = Festival.objects.all().order_by('name')

    context = {
        'festivals': festivals,
        'all_clusters': all_clusters,
        'selected_cluster': selected_cluster,
        'all_festivals': all_festivals,
    }
    return render(request, 'heritage/compare.html', context)


def capsules_list_view(request):
    """Community Heritage Capsules & Gamified Preservation gallery."""
    filter_type = request.GET.get('filter', 'verified')  # 'verified', 'all', 'my'
    state_slug = request.GET.get('state', '')
    festival_slug = request.GET.get('festival', '')

    capsules_qs = CommunityCapsule.objects.select_related('user', 'state', 'festival').prefetch_related('upvotes')

    if filter_type == 'verified':
        capsules_qs = capsules_qs.filter(is_verified=True)
    elif filter_type == 'my' and request.user.is_authenticated:
        capsules_qs = capsules_qs.filter(user=request.user)
    elif filter_type == 'pending' and request.user.is_staff:
        capsules_qs = capsules_qs.filter(is_verified=False)

    if state_slug:
        capsules_qs = capsules_qs.filter(state__slug=state_slug)
    if festival_slug:
        capsules_qs = capsules_qs.filter(festival__slug=festival_slug)

    paginator = Paginator(capsules_qs, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    states = IndianState.objects.all().order_by('name')
    festivals = Festival.objects.all().order_by('name')

    context = {
        'page_obj': page_obj,
        'filter_type': filter_type,
        'state_slug': state_slug,
        'festival_slug': festival_slug,
        'states': states,
        'festivals': festivals,
    }
    return render(request, 'heritage/capsules.html', context)


@login_required
def capsule_submit_view(request):
    """Submit a family or village festival tradition via clean Django ModelForm."""
    if request.method == 'POST':
        form = CommunityCapsuleForm(request.POST, request.FILES)
        if form.is_valid():
            capsule = form.save(commit=False)
            capsule.user = request.user
            capsule.is_verified = False  # Moderated by admin
            capsule.save()
            messages.success(
                request,
                f"🪔 Namaste {request.user.first_name or request.user.username}! Your ancestral heritage capsule '{capsule.title}' has been preserved and sent to our curators for verification."
            )
            return redirect('capsules_list')
        else:
            messages.error(request, "Please correct the errors in the form below.")
    else:
        initial_data = {}
        fest_id = request.GET.get('festival_id')
        if fest_id and fest_id.isdigit():
            initial_data['festival'] = fest_id
        form = CommunityCapsuleForm(initial=initial_data)

    return render(request, 'heritage/capsule_submit.html', {'form': form})


def insights_view(request):
    """Cultural Heritage Analytics View powered by Chart.js."""
    # 1. Ritu (Season) distribution
    ritu_counts = {}
    for code, label in Festival.RITU_CHOICES:
        clean_name = label.split('(')[0].strip()
        count = Festival.objects.filter(ritu=code).count()
        ritu_counts[clean_name] = count

    # 2. Zone distribution
    zone_counts = {}
    for zone in CulturalZone.objects.all():
        count = Festival.objects.filter(states__cultural_zone=zone).distinct().count()
        zone_counts[zone.name] = count

    # 3. Dietary tag distribution across recipes
    dietary_counts = {}
    for code, _ in HeirloomRecipe.DIETARY_CHOICES:
        count = HeirloomRecipe.objects.filter(dietary_tag=code).count()
        dietary_counts[code] = count

    # 4. Harvest clusters distribution
    cluster_counts = {}
    for item in Festival.objects.values('harvest_cluster_tag').annotate(total=Count('id')):
        if item['harvest_cluster_tag']:
            cluster_counts[item['harvest_cluster_tag']] = item['total']

    # 5. Top upvoted traditions
    top_capsules = (
        CommunityCapsule.objects.filter(is_verified=True)
        .annotate(num_upvotes=Count('upvotes'))
        .order_by('-num_upvotes')[:5]
    )

    context = {
        'ritu_counts_json': json.dumps(ritu_counts),
        'zone_counts_json': json.dumps(zone_counts),
        'dietary_counts_json': json.dumps(dietary_counts),
        'cluster_counts_json': json.dumps(cluster_counts),
        'top_capsules': top_capsules,
    }
    return render(request, 'heritage/insights.html', context)


def regional_explorer_view(request):
    """Interactive Regional Explorer: Clickable Indian Cultural Zones & States."""
    zones = CulturalZone.objects.prefetch_related('states__festivals').all()
    selected_zone_slug = request.GET.get('zone', 'south')
    
    current_zone = CulturalZone.objects.filter(slug=selected_zone_slug).first()
    if not current_zone:
        current_zone = zones.first()

    zone_states = current_zone.states.all().prefetch_related('festivals')
    zone_festivals = Festival.objects.filter(states__cultural_zone=current_zone).distinct().prefetch_related('states')

    context = {
        'zones': zones,
        'current_zone': current_zone,
        'zone_states': zone_states,
        'zone_festivals': zone_festivals,
    }
    return render(request, 'heritage/regional_explorer.html', context)


# --- JSON API Endpoints ---

def api_festivals_search(request):
    """AJAX/Fetch endpoint for dynamic real-time festival filtering on dashboard."""
    query = request.GET.get('q', '').strip()
    zone = request.GET.get('zone', 'all')
    ritu = request.GET.get('ritu', 'all')
    cluster = request.GET.get('cluster', 'all')

    qs = Festival.objects.all().prefetch_related('states')

    if zone and zone != 'all':
        qs = qs.filter(states__cultural_zone__slug=zone).distinct()
    if ritu and ritu != 'all':
        qs = qs.filter(ritu=ritu)
    if cluster and cluster != 'all':
        qs = qs.filter(harvest_cluster_tag__iexact=cluster)
    if query:
        qs = qs.search(query)

    results = []
    for fest in qs:
        results.append({
            'id': fest.id,
            'name': fest.name,
            'slug': fest.slug,
            'url': fest.get_absolute_url(),
            'ritu': fest.ritu_simple,
            'lunar_solar_timing': fest.lunar_solar_timing,
            'harvest_cluster_tag': fest.harvest_cluster_tag,
            'summary': fest.summary,
            'states': [s.name for s in fest.states.all()],
            'steps_count': fest.ritual_steps.count(),
            'recipes_count': fest.recipes.count(),
            'image_url': fest.banner_image.url if fest.banner_image else None,
        })

    return JsonResponse({'status': 'success', 'count': len(results), 'festivals': results})


@require_POST
def api_capsule_upvote(request, capsule_id):
    """
    AJAX endpoint for Diya (Upvote) button.
    Increments counts without page refresh. Requires authentication.
    """
    if not request.user.is_authenticated:
        return JsonResponse({
            'status': 'error',
            'message': 'Please sign in or create an account to light a Diya (appreciate this tradition).'
        }, status=401)

    capsule = get_object_or_404(CommunityCapsule, id=capsule_id)
    
    if capsule.upvotes.filter(id=request.user.id).exists():
        capsule.upvotes.remove(request.user)
        upvoted = False
        message = "Diya removed."
    else:
        capsule.upvotes.add(request.user)
        upvoted = True
        message = "Diya lighted with reverence! 🪔"

    return JsonResponse({
        'status': 'success',
        'upvoted': upvoted,
        'upvote_count': capsule.upvotes.count(),
        'message': message
    })


def api_analytics_data(request):
    """Provides pure JSON data for dynamic Chart.js updating."""
    ritu_labels = [label.split('(')[0].strip() for _, label in Festival.RITU_CHOICES]
    ritu_data = [Festival.objects.filter(ritu=code).count() for code, _ in Festival.RITU_CHOICES]

    zone_labels = [z.name for z in CulturalZone.objects.all()]
    zone_data = [Festival.objects.filter(states__cultural_zone=z).distinct().count() for z in CulturalZone.objects.all()]

    dietary_labels = [code for code, _ in HeirloomRecipe.DIETARY_CHOICES]
    dietary_data = [HeirloomRecipe.objects.filter(dietary_tag=code).count() for code, _ in HeirloomRecipe.DIETARY_CHOICES]

    return JsonResponse({
        'ritus': {'labels': ritu_labels, 'data': ritu_data},
        'zones': {'labels': zone_labels, 'data': zone_data},
        'dietary': {'labels': dietary_labels, 'data': dietary_data},
    })


# --- Authentication Views ---

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, f"Welcome to Utsav-Chronicle, {user.first_name or user.username}! Your cultural contributor pass is active.")
            return redirect('home')
        else:
            messages.error(request, "Registration could not be completed. Please review the errors below.")
    else:
        form = UserRegistrationForm()
    return render(request, 'auth/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            next_url = request.GET.get('next') or request.POST.get('next') or 'home'
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been safely signed out. Shubh Yatra!")
    return redirect('home')


@login_required
def profile_view(request):
    """User profile displaying their submitted traditions and upvoted capsules."""
    my_capsules = CommunityCapsule.objects.filter(user=request.user).select_related('state', 'festival')
    upvoted_capsules = request.user.upvoted_capsules.select_related('user', 'state', 'festival')
    return render(request, 'auth/profile.html', {
        'my_capsules': my_capsules,
        'upvoted_capsules': upvoted_capsules
    })
