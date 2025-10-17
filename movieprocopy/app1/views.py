from django.shortcuts import render,redirect
from app1.forms import MovieForm

from app1.models import Moviedetail

from django.views import View

# Create your views here.
class Addmovie(View):
    def get(self,request):
        form_instance=MovieForm()
        context={'form':form_instance}
        return render(request,'add_movie.html',context)

    def post(self,request):
        form_instance=MovieForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
        return render(request,'movielist.html')




class Movielist(View):
    def get(self,request):
        m=Moviedetail.objects.all()
        context={'detail':m}
        return render(request,'movielist.html',context)

#
#
# def addmovie(request):
#     if (request.method=='GET'):
#         form_instance=MovieForm()
#         context={'form':form_instance}
#         return render(request,'addmovie.html',context)
#
#     if (request.method=='POST'):
#         form_instance=MovieForm(request.POST,request.FILES)
#         if form_instance.is_valid():
#             form_instance.save()
#             return render(request,'addmovie.html')
# def movielist(request):
#     d=Moviedetail.objects.all()
#     context={'detail':d}
#     print(context['detail'])
#     return render(request,'movielist.html',context)
#
#
# def moviedetail(request,i):
#     if (request.method == "GET"):
#         b = Moviedetail.objects.get(id=i)
#         context = {'data': b}
#         return render(request, 'moviedetail.html', context)
#
# def editmovie(request,p):
#     if(request.method=='GET'):
#         print(p)
#         b=Moviedetail.objects.get(id=p)
#         print(b)
#         # form = MovieForm(instance=b)
#         # context = {'form': form}
#         form_instance=MovieForm(instance=b)
#         context={'form':form_instance}
#         return render(request,'editmovie.html',context)
#
#     if(request.method=='POST'):
#         b=Moviedetail.objects.get(id=p)
#         form_instance=MovieForm(request.POST,request.FILES,instance=b)
#         if(form_instance.is_valid()):
#             form_instance.save()
#             return redirect('movielist')
#
# def deletemovie(request,p):
#     b=Moviedetail.objects.get(id=p)
#     b.delete()
#     return redirect('movielist')
#
