from django.shortcuts import get_object_or_404, redirect, render,HttpResponse
from django.urls import reverse
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import TODO


def signupPage(request):
    if request.method == 'POST':
        user_name = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password1')
        confirm_password = request.POST.get('password2')

        if password != confirm_password:
            messages.error(request, 'كلمتا السر غير متطابقتين')
        else:
            user = User.objects.create_user(username=user_name, email=email, password=password)
            user.save()
            return redirect('login')  # أو أي صفحة تريد التوجيه إليها بعد التسجيل

    return render(request, "signup.html")


def loginPage(request):
    if request.method=='POST':
        user_name=request.POST.get('username')
        user_password=request.POST.get('password')

        loggeduser=authenticate(request,username=user_name,password=user_password)
        if loggeduser is not None:
            login(request,loggeduser)
            return redirect('todo')
        else:
           return  redirect('login')


    return render(request,"login.html")










def todo(request):
    user = request.user
    if request.method == 'POST':
        task_tittle = request.POST.get('task')
        task = TODO.objects.create(task_tittle=task_tittle, task_user=user)
        task.save()

    context = TODO.objects.filter(task_user=user)
    return render(request, 'todo.html', {'tasks': context})


@login_required(login_url='/login')
def edittaks(request,id):
    user = request.user
    if request.method == 'POST':
        task_tittle = request.POST.get('task')
        task = TODO.objects.get(task_id=id)
        task.task_tittle=task_tittle
        task.save()
        return redirect('/todo')
        
    task=TODO.objects.get(task_id=id)
    context = TODO.objects.filter(task_user=user)
    return render(request, 'edit-todo.html', {'tasks': context})

@login_required(login_url='/login')

def deleteTask(request, id):
    task = get_object_or_404(TODO,task_id=id)  # تأكد من اسم الحقل الصحيح
    task.delete()
    return redirect('todo') 


@login_required(login_url='/login')
def logOut(request):
    logout(request)
    return redirect ('/login')