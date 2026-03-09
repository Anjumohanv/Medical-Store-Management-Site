from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import Medicine
from django.core.paginator import Paginator
from django.http import JsonResponse



def home(request):
    return render(request, 'store/home.html')
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'store/signup.html', {'form': form})
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'store/login.html', {'form': form})
def logout_view(request):
    logout(request)
    return redirect('home')
@login_required
def add_medicine(request):
    count = Medicine.objects.filter(user=request.user).count()

    if count >= 5:
        return render(request, 'store/add_medicine.html', {'error': 'You can only add 5 medicines!'})

    if request.method == 'POST':
        name = request.POST.get('name')
        stock = request.POST.get('stock')

        Medicine.objects.create(
            user=request.user,
            name=name,
            stock=stock
        )
        return redirect('home')

    return render(request, 'store/add_medicine.html')

@login_required
def medicine_list(request):
    medicines = Medicine.objects.filter(user=request.user).order_by('-created_at')
    
    paginator = Paginator(medicines, 2)  # show 2 medicines per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'store/medicine_list.html', {'page_obj': page_obj})
@login_required
def search_medicine(request):
    query = request.GET.get('q')
    medicines = Medicine.objects.filter(
        user=request.user,
        name__icontains=query
    )

    data = list(medicines.values('name', 'stock', 'created_at'))
    return JsonResponse(data, safe=False)
