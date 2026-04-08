from django.urls import path

from . import views

urlpatterns = [
    path("", views.splash, name="splash"),
    path("login/", views.login_page, name="login"),
    path("login/mother/", views.mother_login, name="mother-login"),
    path("login/child/", views.child_login, name="child-login"),
    path("signup/", views.signup_page, name="signup"),
    path("role-select/", views.role_select, name="role-select"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("checkin/", views.checkin, name="checkin"),
    path("journey/", views.journey, name="journey"),
    path("family/", views.family_dashboard, name="family"),
    path("family-view/", views.family_view, name="family-view"),
    path("child-dashboard/", views.child_dashboard, name="child-dashboard"),
    path("sanctuary/", views.sanctuary, name="sanctuary"),
    path("reports/", views.reports, name="reports"),
    path("settings/", views.settings_page, name="settings"),
]
