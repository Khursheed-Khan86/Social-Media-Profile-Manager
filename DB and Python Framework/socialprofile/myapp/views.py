# Create your views here.
from django.shortcuts import render, redirect
from .models import Profile
from .forms import ProfileForm
from django.http import HttpResponse
import csv


# LIST VIEW
def profile_list(request):
    profiles = Profile.objects.all()

    return render(request, 'myapp/profile_list.html', {
        'profiles': profiles
    })


# CREATE VIEW
def create_profile(request):

    if request.method == 'POST':
        form = ProfileForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('profile_list')

    else:
        form = ProfileForm()

    return render(request, 'myapp/profile_form.html', {
        'form': form
    })


# EXPORT CSV VIEW
def export_profiles(request):

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="profiles.csv"'

    writer = csv.writer(response)

    writer.writerow(['Name', 'Email', 'Age', 'Bio'])

    profiles = Profile.objects.all()

    # Context Manager
    with open('profiles_export.csv', 'w', newline='') as file:

        csv_writer = csv.writer(file)

        csv_writer.writerow(['Name', 'Email', 'Age', 'Bio'])

        for profile in profiles:
            csv_writer.writerow([
                profile.name,
                profile.email,
                profile.age,
                profile.bio
            ])

            writer.writerow([
                profile.name,
                profile.email,
                profile.age,
                profile.bio
            ])

    return response