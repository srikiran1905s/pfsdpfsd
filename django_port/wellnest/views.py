from urllib.parse import urlencode

from django.shortcuts import redirect, render

from .models import FamilyLink


def _normalize_email(value: str) -> str:
    return (value or "").strip().lower()


def _save_family_link(request):
    mother_email = _normalize_email(request.POST.get("mother_email"))
    child_email = _normalize_email(request.POST.get("child_email"))
    mother_name = (request.POST.get("mother_name") or "").strip()
    child_name = (request.POST.get("child_name") or "").strip()

    if not mother_email or not child_email:
        return None, "Please enter both mother and child email addresses."

    link, _ = FamilyLink.objects.update_or_create(
        child_email=child_email,
        defaults={
            "mother_email": mother_email,
            "mother_name": mother_name,
            "child_name": child_name,
        },
    )
    return link, None


def _toast_redirect(request, path: str, message: str, tone: str = "success"):
    query = urlencode({"toast": message, "tone": tone})
    return redirect(f"{path}?{query}")


def _latest_family_link():
    return FamilyLink.objects.first()


def splash(request):
    return render(request, "wellnest/splash.html")


def login_page(request):
    return render(request, "wellnest/login_choice.html")


def mother_login(request):
    if request.method == "POST":
        return _toast_redirect(request, "/dashboard/", "Mother login successful")
    return render(request, "wellnest/mother_login.html")


def child_login(request):
    if request.method == "POST":
        child_email = _normalize_email(request.POST.get("child_email"))
        mother_email = _normalize_email(request.POST.get("mother_email"))

        if not child_email:
            return _toast_redirect(request, "/login/child/", "Please enter child email", "error")

        query = FamilyLink.objects.filter(child_email=child_email)
        if mother_email:
            query = query.filter(mother_email=mother_email)

        if not query.exists():
            return _toast_redirect(
                request,
                "/login/child/",
                "No mother-child email connection found. Please connect first.",
                "error",
            )

        return _toast_redirect(request, "/child-dashboard/", "Child login successful")

    return render(request, "wellnest/child_login.html")


def signup_page(request):
    return render(request, "wellnest/signup.html")


def role_select(request):
    return render(request, "wellnest/role_select.html")


def dashboard(request):
    return render(request, "wellnest/dashboard.html", {"page": "dashboard"})


def checkin(request):
    return render(request, "wellnest/checkin.html", {"page": "checkin"})


def journey(request):
    return render(request, "wellnest/journey.html", {"page": "journey"})


def family_dashboard(request):
    return render(request, "wellnest/family_dashboard.html", {"page": "family"})


def family_view(request):
    link = _latest_family_link()
    return render(
        request,
        "wellnest/family_view.html",
        {
            "page": "family_view",
            "family_link": link,
            "mother_email": link.mother_email if link else "",
            "child_email": link.child_email if link else "",
        },
    )


def child_dashboard(request):
    if request.method == "POST":
        link, error = _save_family_link(request)
        if error:
            return _toast_redirect(request, "/child-dashboard/", error, "error")
        return _toast_redirect(request, "/child-dashboard/", f"Connected to {link.mother_email}")

    link = _latest_family_link()
    return render(
        request,
        "wellnest/child_dashboard.html",
        {
            "page": "child_dashboard",
            "family_link": link,
            "mother_email": link.mother_email if link else "",
            "child_email": link.child_email if link else "",
            "mother_name": link.mother_name if link else "",
            "child_name": link.child_name if link else "",
            "connected": bool(link),
            "mother_vitals": {
                "heart_rate": "76 bpm",
                "sleep": "6h 40m",
                "stress": "High",
                "mood": "Happy",
                "activity": "4,850 steps",
                "hydration": "5/8 glasses",
                "last_sync": "12 min ago",
            },
        },
    )


def sanctuary(request):
    return render(request, "wellnest/sanctuary.html", {"page": "sanctuary"})


def reports(request):
    return render(request, "wellnest/reports.html", {"page": "reports"})


def settings_page(request):
    if request.method == "POST":
        link, error = _save_family_link(request)
        if error:
            return _toast_redirect(request, "/settings/", error, "error")
        return _toast_redirect(request, "/settings/", f"Family link saved for {link.child_email}")

    link = _latest_family_link()
    return render(
        request,
        "wellnest/settings.html",
        {
            "page": "settings",
            "family_link": link,
            "mother_email": link.mother_email if link else "",
            "child_email": link.child_email if link else "",
        },
    )


def not_found(request, exception=None):
    return render(request, "wellnest/not_found.html", status=404)
