"""
URL configuration for Zen project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from journalapp import views
from django.conf import settings
from django.contrib.staticfiles.urls import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path("admin/", admin.site.urls),
    path("Homepage/", views.Homepage , name="Homepage"),
    path("navbar/", views.navbar, name= "navbar" ),
    path("footer/", views.footer, name="footer"),
    path("aboutus/", views.aboutus, name="aboutus"),
    path("contact/", views.contact, name="contact"),
    path("login/", views.login,name="login"),
    path("register/", views.register, name="register"),
    path("all_faq/" , views.all_faq, name="FAQ"),
    path("myreviews/", views.myreviews, name="Reviews"),
    path("user_profile/", views.user_profile, name="UserProfile"),
    path("change_password/", views.change_password, name="Changepw"),
    path("edit_profile/", views.edit_profile, name="Editprofile"),
    path("forget_password/", views.forget_password, name="forgetPw"),
    path("sidebar/" , views.sidebar, name="sidebar"),
    path("logout/" , views.logout, name="logout"),
    path("allcategories/" , views.allcategory, name="categories"),
    path("addcategories/", views.addcategory, name="addcat"),
    path("delete_cat/<int:id>/", views.delete_cat, name="delete_cat"),
    path("editcategory/<int:id>/", views.editcategory, name="editcategory"),
    path("addjournal/", views.addjournal, name="addjournal"),
    path("viewjournal/", views.view_journal, name="viewjournal"),
    path("editjournal/<int:id>/", views.edit_journal, name="editjournal"),
    path("deletejournal/<int:id>/", views.delete_journal, name="deletejournal"),
    path("blog/", views.blog_list, name="blog"),
    path("blog/<int:id>/", views.blog_detail, name="blog_detail"),
    path("videos/", views.all_video, name='videos'),
    path("videos/<int:id>/", views.video_detail, name='video_detail'),
    path("publicfeed/", views.public_feed, name='publicfeed'),
    path("journal_calendar/", views.journal_calendar, name='journal_calendar'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('chat_api/', views.chat_api, name='chat_api'),
]


urlpatterns+= staticfiles_urlpatterns()
urlpatterns+= static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)