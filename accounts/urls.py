from django.urls import path
from .views import logout_view
from .views import (
    login_view,
    signup_view,
    dashboard_view,
    profile_view,
    courses_view,
    notices_view,
    results_view
)

urlpatterns = [
    path('', login_view),
    path('login/', login_view),
    path('signup/', signup_view),
    path('dashboard/', dashboard_view),
    path('profile/', profile_view),
    path('courses/', courses_view),
    path('notices/', notices_view),
    path('results/', results_view),
    path('logout/', logout_view),

]




