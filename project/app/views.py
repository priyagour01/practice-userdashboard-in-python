from django.shortcuts import render,redirect
from django.urls import reverse
from urllib.parse import urlencode
# from.models import Student,Query
from.models import *

# Create your views here.
def landing(req):
    return render(req,'landing.html')

def register(req):
    if req.method=='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        d=req.FILES.get('document')
        p=req.POST.get('passw')
        cp=req.POST.get('c_passw')

        data=Student.objects.filter(email=e)
        if data:
            msg="email already exist"
            return render(req,'landing.html',{'msg':msg})
        else:
            if p ==cp:
                Student.objects.create(name=n,email=e,document=d,passw=p,c_passw=cp)
                msg="reg sucess"
                # return render(req,'landing.html',{'msg':msg})
                return redirect('login')
            
            else:
                msg="pass and cpass not match"
                return render(req,'landing.html',{'msg':msg,'name':n,'email':e,'document':d})
    else:
        return render(req,'landing.html',{'register':'register'})

def login(req):
    if req.method=='POST':
        e=req.POST.get('email',)
        p=req.POST.get('passw')
        data=Student.objects.filter(email=e)
        if data:
            user=Student.objects.get(email=e)
            passw=user.passw
            if(passw==p):
                # data={ 'id':user.id ,'name':user.name, 'email':user.email, 'document':user.document, 'passw':user.passw}
                # return render(req,'userdashboard.html',{'data':data})

                req.session['id']=user.id
                url = reverse('dashboard')
                return redirect(url)
                
                # return redirect('dashboard',pk=user.id)
            else:
                msg="pass not match"
                return render(req,'login.html',{'msg':msg})
            
        else:
            msg="email id not register"

            return render(req,'landing.html',{'msg':msg})
    else:
        return render(req,'login.html')
    
# def dashboard(req,pk):
#     user = Student.objects.get(id=pk)
#     data = {
#         'id':user.id ,
#         'name':user.name, 
#         'email':user.email, 
#         'document':user.document, 
#         'passw':user.passw
#     }
#     return render(req,'userdashboard.html',{'data':data})

def dashboard(req):
    user = Student.objects.get(id=req.session['id'])
    data = {
        'id':user.id ,
        'name':user.name, 
        'email':user.email, 
        'document':user.document, 
        'passw':user.passw
    }
    return render(req, 'userdashboard.html',{'data':data})

def query(req,pk):
    user = Student.objects.get(id=pk)
    data={ 'id':user.id ,'name':user.name, 'email':user.email, 'document':user.document, 'passw':user.passw}
    return render(req,'userdashboard.html',{'data':data , 'query':'query'})

def querydata(req):
    if req.method =='POST':
        n=req.POST.get('name')
        e=req.POST.get('email')
        q=req.POST.get('query')

        Query.objects.create(name=n,email=e,query=q)
        user =Student.objects.get(email=e)
        data={ 'id':user.id ,'name':user.name, 'email':user.email, 'document':user.document, 'passw':user.passw }
        return render(req, 'userdashboard.html',{'data':data})

def showquery(req,pk):
    user = Student.objects.get(id=pk)
    all_query = Query.objects.filter(email=user.email)
    data={
        'id':user.id ,
        'name':user.name, 
        'email':user.email, 
        'document':user.document, 
        'passw':user.passw
    }    
    return render(req, 'userdashboard.html',{'data':data, 'all_query': all_query})

def edit(req,pk,pke):
    user = Student.objects.get(id=pk)

    data ={
        'id':user.id ,
        'name':user.name, 
        'email':user.email, 
        'document':user.document, 
        'passw':user.passw
    }
    olddata = Query.objects.get(id=pke)
    return render(req, 'userdashboard.html',{'data':data , 'olddata':olddata})

def updat(req,pk,pke):
    user = Student.objects.get(id=pk)
    data={
        'id':user.id ,
        'name':user.name, 
        'email':user.email, 
        'document':user.document, 
        'passw':user.passw
    }

    if req.method == 'POST':
        q = req.POST.get('query')
        olddata = Query.objects.get(id=pke)
        olddata.query = q
        olddata.save()
        all_query = Query.objects.filter(email=user.email)
        msg = "Query update successfully"
        return render(req, 'userdashboard.html',{'data':data, 'msg':msg , 'all_query': all_query})


def delete(req,pk,pke):
    deletequery= Query.objects.get(id=pke)
    deletequery.delete()
    user = Student.objects.get(id=pk)
    data={
        'id':user.id ,
        'name':user.name, 
        'email':user.email, 
        'document':user.document, 
        'passw':user.passw
    }
    all_query = Query.objects.filter(email=user.email)
    return redirect('showquery', pk=user.id)
    return render(req, 'userdashboard.html',{'data':data , 'all_query':all_query })

   


            

            

