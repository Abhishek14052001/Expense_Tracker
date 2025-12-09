from django.shortcuts import render, redirect
from django.db.models import Sum
from django.utils.timezone import now
from .models import Expense, Category
from .forms import ExpenseForm, CategoryForm

def home(request):
    expenses = Expense.objects.all().order_by('-date')
    return render(request, 'tracker/home.html', {'expenses': expenses})

def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ExpenseForm()
    return render(request, 'tracker/add_expense.html', {'form': form})

def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()
    return render(request, 'tracker/add_category.html', {'form': form})

def analysis(request):
    total_expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    category_summary = Expense.objects.values('category__name').annotate(total=Sum('amount'))
    current_month = now().month
    monthly_expense = Expense.objects.filter(date__month=current_month).aggregate(total=Sum('amount'))['total'] or 0
    return render(request, 'tracker/analysis.html', {
        'total_expenses': total_expenses,
        'category_summary': category_summary,
        'monthly_expense': monthly_expense
    })
