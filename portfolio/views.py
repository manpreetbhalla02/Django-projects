from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from .forms import ContactMessageForm
from .models import Certificate, Education, Internship, Project, SiteProfile, SkillCategory


def home(request):
	profile = SiteProfile.objects.first()
	educations = Education.objects.all()
	skill_categories = SkillCategory.objects.prefetch_related("skills").all()
	projects = Project.objects.all()
	internships = Internship.objects.all()
	certificates = Certificate.objects.all()

	if request.method == "POST":
		form = ContactMessageForm(request.POST)
		if form.is_valid():
			contact_message = form.save()

			if settings.DEFAULT_FROM_EMAIL:
				send_mail(
					subject="Thanks for contacting me",
					message=(
						f"Hi {contact_message.name},\n\n"
						"Thank you for reaching out through my portfolio website. "
						"I have received your message and will get back to you soon.\n\n"
						"Best regards"
					),
					from_email=settings.DEFAULT_FROM_EMAIL,
					recipient_list=[contact_message.email],
					fail_silently=True,
				)

			messages.success(request, "Your message has been sent successfully.")
			return redirect("home")
	else:
		form = ContactMessageForm()

	context = {
		"profile": profile,
		"educations": educations,
		"skill_categories": skill_categories,
		"projects": projects,
		"internships": internships,
		"certificates": certificates,
		"contact_form": form,
	}
	return render(request, "portfolio/home.html", context)
