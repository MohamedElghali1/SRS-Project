from django.urls import path

from market import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.sign_in, name='login'),
    path('logout/', views.sign_out, name='logout'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('notifications/', views.notifications, name='notifications'),
    path('request/new/', views.new_request, name='new_request'),
    path('request/<int:pk>/', views.request_page, name='request'),
    path('quotation/<int:pk>/accept/', views.accept, name='accept'),
    path('booking/<int:pk>/', views.booking_page, name='booking'),
    path('verify/', views.upload_id, name='upload_id'),
    path('manage/', views.manage, name='manage'),
    path('leak/', views.leak, name='leak'),
]
