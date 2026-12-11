from django.urls import path
from . import views

urlpatterns = [
    # Core Public Views
    path('', views.home_view, name='home'),
    path('festival/<slug:slug>/', views.festival_detail_view, name='festival_detail'),
    path('compare/', views.compare_view, name='compare'),
    path('capsules/', views.capsules_list_view, name='capsules_list'),
    path('capsules/submit/', views.capsule_submit_view, name='capsule_submit'),
    path('insights/', views.insights_view, name='insights'),
    path('regions/', views.regional_explorer_view, name='regional_explorer'),

    # JSON API Endpoints
    path('api/festivals/', views.api_festivals_search, name='api_festivals_search'),
    path('api/capsule/<int:capsule_id>/upvote/', views.api_capsule_upvote, name='api_capsule_upvote'),
    path('api/analytics/', views.api_analytics_data, name='api_analytics_data'),

    # Authentication & User Profiles
    path('signup/', views.register_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
]
