from django.shortcuts import render
from .models import chaiVariety,store
from django.shortcuts import get_object_or_404
from .forms import chaiVarForm

# Create your views here.
def all_chai(request):
    chais = chaiVariety.objects.all()
    return render(request,'chai/all_chai.html',{'chais':chais})

# Detail view for a specific chai variety
# to check for specific chai id
def chai_detail(request,chai_id):
    chai=get_object_or_404(chaiVariety,pk=chai_id)
    return render(request,'chai/chai_detail.html',{'chai':chai})

def chai_stores(request):
    stores=None
    if request.method=='POST':
      form=chaiVarForm(request.POST)
      if form.is_valid():
        chai_variety=form.cleaned_data['chai_variety']
        stores=store.objects.filter(chai_varieties=chai_variety)
    else:
       form=chaiVarForm()#creates a form from chaivarform
    return render(request,'chai/chai_stores.html',{'stores':stores,'form':form})