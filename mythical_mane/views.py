from django.shortcuts import render

from .models import Patient


def patient_list(request):
	patients = (
		Patient.objects.select_related("owner", "universe")
		.order_by("name")[:20]
	)
	return render(
		request,
		"mythical_mane/patient_list.html",
		{"patients": patients, "title": "Mythical Mane Patients"},
	)
