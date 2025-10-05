from django.shortcuts import render
from .models import club,store
from django.shortcuts import get_object_or_404
from .forms import clubform



# Create your views here.
def unoapp(request):
    team=club.objects.all()
    return render(request,'unoapp/unoapp.html',{'team':team})


def details(request, team_id):
    team_details = get_object_or_404(club, pk=team_id)
    return render(request, 'unoapp/details.html', {'club': team_details})


def team_store_view(request):
    stores=None
    
    if request.method ==  'POST':
      form=clubform(request.POST)
      
      if form.is_valid ():
        club_varity=form.cleaned_data['club_varity']
        stores=store.objects.filter( team_varities=club_varity)  
        
    else :
        form=clubform()
        
                
    return render(request, 'unoapp/teamstore.html',{'stores':stores, 'form':form})



    
    