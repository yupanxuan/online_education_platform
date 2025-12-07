from django.urls import path
from .views import SchoolView, CourseView, TeacherView, EnrollView

urlpatterns = [
    # as_view() 的作用是： 将基于类的视图转换为可调用的函数视图 。
    path('api/schools/', SchoolView.as_view()),
    path('api/courses/', CourseView.as_view()),
    path('api/teachers/', TeacherView.as_view()),
    path('api/enroll/', EnrollView.as_view()),
]