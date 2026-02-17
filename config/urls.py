from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from education.views import TeacherViewSet, CourseViewSet, StudentViewSet, BranchViewSet, home_page
from education.views import register_view, login_view, logout_view, enroll_course

router = DefaultRouter()
router.register(r'teachers', TeacherViewSet)
router.register(r'courses', CourseViewSet)
router.register(r'students', StudentViewSet)
router.register(r'branches', BranchViewSet) # Новый путь в API

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', home_page, name='home'),
path('register/', register_view, name='register'),
path('login/', login_view, name='login'),
path('logout/', logout_view, name='logout'),
path('enroll/<int:course_id>/', enroll_course, name='enroll'),

]