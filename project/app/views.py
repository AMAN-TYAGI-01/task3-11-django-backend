from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
from django.forms.models import model_to_dict
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.
@csrf_exempt
def stu_list(request):
    if request.method == 'POST':
        data = request.body
        py_data = json.loads(data)
        print(py_data)
        Student.objects.create(name=py_data['name'],email=py_data['email'],password=py_data['password'])
        d = {'msg':'data saved successfully!'}
        js_res = json.dumps(d)
        return HttpResponse(js_res,content_type='application/json')
    else:
        all_data = Student.objects.all()
        print(all_data)
        py_all_data = list(all_data.values())
        print(py_all_data)
        js_all_data = json.dumps(py_all_data)
        return HttpResponse(js_all_data,content_type = 'application/json')


    
@csrf_exempt
def stu_detail(request,pk):
    if request.method == 'DELETE':
        data = Student.objects.get(id=pk)
        data.delete()
        d = {'msg':'object delete!'}
        j_d = json.dumps(d)
        return HttpResponse(j_d,content_type='application/json')
    elif request.method == 'PUT':
        data = request.body
        py_data = json.loads(data)
        print(py_data)
        obj_data = Student.objects.get(id=pk)
        obj_data.name = py_data['name']
        obj_data.email = py_data['email']
        obj_data.password = py_data['password']
        obj_data.save()
        d = {'msg':'data saved suffessfully!','updtaed data':model_to_dict(obj_data)}
        j_s = json.dumps(d)
        return HttpResponse(j_s,content_type='application/json')
    elif request.method == 'PATCH':
        data = request.body
        py_data = json.loads(data)
        print(py_data)
        obj_data = Student.objects.get(id=pk)
        if 'name' in py_data:
            obj_data.name = py_data['name']
        if 'email' in py_data:
            obj_data.email = py_data['email']
        if 'password' in py_data:
            obj_data.password = py_data['password']
        d = {'msg':'data saved suffessfully!','updtaed data':model_to_dict(obj_data)}
        j_s = json.dumps(d)
        return HttpResponse(j_s,content_type='application/json')
    elif request.method == 'GET':
        data = Student.objects.get(id=pk)
        py_data = model_to_dict(data)
        js_data = json.dumps(py_data)
        return HttpResponse(js_data,content_type = 'application/json')
