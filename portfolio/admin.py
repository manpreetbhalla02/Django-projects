from django.contrib import admin
from .models import (
	Certificate,
	ContactMessage,
	Education,
	Internship,
	Project,
	SiteProfile,
	Skill,
	SkillCategory,
)


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
	list_display = ("full_name", "title", "email", "phone", "updated_at")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
	list_display = ("institution", "degree", "start_date", "end_date", "is_current", "order")
	list_filter = ("is_current",)
	search_fields = ("institution", "degree")


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
	list_display = ("name", "order")
	search_fields = ("name",)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
	list_display = ("name", "category", "level", "order")
	list_filter = ("category",)
	search_fields = ("name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
	list_display = ("title", "completion_date", "order")
	search_fields = ("title", "tech_stack")


@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
	list_display = ("company_name", "role", "duration", "order")
	search_fields = ("company_name", "role")


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
	list_display = ("title", "issuing_organization", "issue_date", "order")
	search_fields = ("title", "issuing_organization")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
	list_display = ("name", "email", "is_responded", "created_at")
	list_filter = ("is_responded", "created_at")
	search_fields = ("name", "email", "message")
	readonly_fields = ("name", "email", "message", "created_at", "updated_at")


admin.site.site_header = "Portfolio Admin"
admin.site.site_title = "Portfolio Admin Portal"
admin.site.index_title = "Manage Portfolio Content"
