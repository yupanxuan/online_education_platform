"""
URL configuration for education_server project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView, TemplateView
from home.views import DashboardView
from django.contrib.auth.decorators import login_required

# 项目URL配置
urlpatterns = [
    # 管理员后台管理页面
    path("admin/", admin.site.urls),
    # 默认启动页,指向登录页面
    path('', TemplateView.as_view(template_name='index.html')),
    # 登录后跳转的页面
    path('dashboard/', login_required(DashboardView.as_view())),
    # 富文本编辑器
    path('tinymce/', include('tinymce.urls')),
    path('home/', include('home.urls')),
    path('shop/', include('shop.urls')),
    path('school/', include('school.urls')),

]

# 在urlpatterns定义后添加
# 添加媒体文件的URL处理
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
