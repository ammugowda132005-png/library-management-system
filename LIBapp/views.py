from django.shortcuts import render, redirect
from .models import Library

def library_list(request):
    data = Library.objects.all()
    return render(request, 'LIB/list.html', {'data':data})

def add_library_details(request):
    if request.method == 'POST':
        Library.objects.create(
         Student_Name = request.POST['Student_Name'],
         Enrollment = request.POST['Enrollment'],
         Book_Name = request.POST['Book_Name'],
         Author = request.POST['Author'],
         Issued_Date = request.POST['Issued_Date'],
         Expiry_Date = request.POST['Expiry_Date'],
         Fine = request.POST['Fine']
        )
        return redirect('library_list')
    return render(request,'LIB/add.html')

def delete_student_details(request, id):
    lib = Library.objects.get(id=id)
    lib.delete()
    return redirect('library_list')

def update_student_details(request, id):
    lib = Library.objects.get(id=id)

    if request.method == 'POST':
        lib.Student_Name = request.POST['Student_Name']
        lib.Enrollment = request.POST['Enrollment']
        lib.Book_Name = request.POST['Book_Name']
        lib.Author = request.POST['Author']
        lib.Issued_Date = request.POST['Issued_Date']
        lib.Expiry_Date = request.POST['Expiry_Date']
        lib.Fine = request.POST['Fine']
        lib.save()
        return redirect('library_list')
    return render(request, 'LIB/update.html', {'lib' : lib})