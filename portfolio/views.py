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

			# Send email to visitor
			if settings.DEFAULT_FROM_EMAIL:
				try:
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
						fail_silently=False,
					)
					
					# Send notification email to owner
					send_mail(
						subject=f"New Contact Message from {contact_message.name}",
						message=(
							f"You have received a new message from your portfolio contact form:\n\n"
							f"Name: {contact_message.name}\n"
							f"Email: {contact_message.email}\n"
							f"Message:\n{contact_message.message}"
						),
						from_email=settings.DEFAULT_FROM_EMAIL,
						recipient_list=[settings.DEFAULT_FROM_EMAIL],
						fail_silently=False,
					)
					
					messages.success(request, "Your message has been sent successfully! Check your email for confirmation.")
				except Exception as e:
					print(f"Email sending error: {e}")
					messages.warning(request, f"Message saved but email failed: {str(e)}")
					return redirect("home")
			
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
