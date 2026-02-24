from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class TimeStampedModel(models.Model):
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		abstract = True


class SiteProfile(TimeStampedModel):
	full_name = models.CharField(max_length=120)
	title = models.CharField(max_length=180)
	short_bio = models.TextField(help_text="Short intro shown in hero section")
	detailed_intro = models.TextField(help_text="Detailed introduction for About section")
	profile_photo = models.ImageField(upload_to="profile/", blank=True, null=True)
	resume = models.FileField(upload_to="resume/", blank=True, null=True)
	github_url = models.URLField(blank=True)
	linkedin_url = models.URLField(blank=True)
	email = models.EmailField(blank=True)
	phone = models.CharField(max_length=20, blank=True)
	experience_summary = models.TextField(blank=True)

	class Meta:
		verbose_name = "Site Profile"
		verbose_name_plural = "Site Profile"

	def __str__(self):
		return self.full_name


class Education(TimeStampedModel):
	institution = models.CharField(max_length=180)
	degree = models.CharField(max_length=180)
	start_date = models.DateField()
	end_date = models.DateField(blank=True, null=True)
	is_current = models.BooleanField(default=False)
	description = models.TextField(blank=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["order", "-start_date"]

	def __str__(self):
		return f"{self.degree} - {self.institution}"


class SkillCategory(TimeStampedModel):
	name = models.CharField(max_length=80, unique=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		verbose_name_plural = "Skill Categories"
		ordering = ["order", "name"]

	def __str__(self):
		return self.name


class Skill(TimeStampedModel):
	category = models.ForeignKey(
		SkillCategory, related_name="skills", on_delete=models.CASCADE
	)
	name = models.CharField(max_length=100)
	level = models.PositiveIntegerField(
		validators=[MinValueValidator(0), MaxValueValidator(100)]
	)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["category__order", "order", "name"]

	def __str__(self):
		return f"{self.name} ({self.level}%)"


class Project(TimeStampedModel):
	title = models.CharField(max_length=180)
	description = models.TextField()
	tech_stack = models.CharField(max_length=255, help_text="Comma-separated tech stack")
	github_link = models.URLField(blank=True)
	live_demo_link = models.URLField(blank=True)
	image = models.ImageField(upload_to="projects/", blank=True, null=True)
	completion_date = models.DateField(blank=True, null=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["order", "-completion_date", "title"]

	def __str__(self):
		return self.title


class Internship(TimeStampedModel):
	company_name = models.CharField(max_length=180)
	role = models.CharField(max_length=180)
	duration = models.CharField(max_length=100, help_text="e.g. Jan 2024 - Jun 2024")
	description = models.TextField()
	certificate = models.FileField(upload_to="internships/certificates/", blank=True, null=True)
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["order", "company_name"]

	def __str__(self):
		return f"{self.role} @ {self.company_name}"


class Certificate(TimeStampedModel):
	title = models.CharField(max_length=180)
	issuing_organization = models.CharField(max_length=180)
	issue_date = models.DateField()
	file = models.FileField(upload_to="certificates/")
	order = models.PositiveIntegerField(default=0)

	class Meta:
		ordering = ["order", "-issue_date", "title"]

	def __str__(self):
		return self.title


class ContactMessage(TimeStampedModel):
	name = models.CharField(max_length=120)
	email = models.EmailField()
	message = models.TextField()
	is_responded = models.BooleanField(default=False)

	class Meta:
		ordering = ["-created_at"]

	def __str__(self):
		return f"{self.name} - {self.email}"
