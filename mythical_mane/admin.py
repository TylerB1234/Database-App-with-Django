from django.contrib import admin

from .models import CareNote, Diagnosis, Employee, Owner, Patient, ProcedureDefinition, Universe, Visit


@admin.register(Universe)
class UniverseAdmin(admin.ModelAdmin):
    list_display = ("universe_id", "name")
    search_fields = ("name",)


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ("owner_id", "name", "phone", "email", "universe")
    search_fields = ("name", "phone", "email")
    list_filter = ("universe",)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "patient_id",
        "name",
        "color",
        "owner",
        "universe",
        "species_id",
        "breed_id",
        "dob",
    )
    search_fields = ("name", "color", "owner__name")
    list_filter = ("universe", "owner", "dob")
    date_hierarchy = "dob"


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("employee_id", "name", "job_role", "specialty", "email", "phone", "hire_date")
    search_fields = ("name", "job_role", "specialty", "email", "phone")
    list_filter = ("job_role", "specialty", "hire_date")
    date_hierarchy = "hire_date"


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ("visit_id", "patient", "vet", "start_at", "end_at", "reason")
    search_fields = ("patient__name", "vet__name", "reason")
    list_filter = ("vet", "start_at")
    date_hierarchy = "start_at"


@admin.register(Diagnosis)
class DiagnosisAdmin(admin.ModelAdmin):
    list_display = ("diagnosis_id", "code", "name", "description")
    search_fields = ("code", "name", "description")


@admin.register(ProcedureDefinition)
class ProcedureDefinitionAdmin(admin.ModelAdmin):
    list_display = ("procedure_id", "name", "standard_cost", "description")
    search_fields = ("name", "description")


@admin.register(CareNote)
class CareNoteAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "follow_up_date", "resolved", "created_at")
    search_fields = ("patient__name", "note_text")
    list_filter = ("resolved", "follow_up_date", "created_at")
    date_hierarchy = "created_at"
