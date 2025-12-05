from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.signupPage,name='signup'),
    path('login/',views.loginPage,name='login'),
    path('todo/',views.todo,name='todo'),
    path('edit/<int:id>',views.edittaks,name='edit-task'),
    path('deletetask/<int:id>',views.deleteTask,name='delete-task'),
    path('logout/',views.logOut,name='logout'),

]
