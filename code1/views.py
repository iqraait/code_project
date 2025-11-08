
from django.shortcuts import render, redirect
from .forms import CodeBlueAssessmentForm
from .models import CodeBlueAssessment, CodePinkAssessment, CodeYellowAssessment


def code_blue_form(request):
    if request.method == 'POST':
        form = CodeBlueAssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = CodeBlueAssessmentForm()

    # Group fields for template rendering
    immediate_fields = [
        'checking_scene_safety', 'keeping_the_patient_in_supine_position', 'shout_for_nearby_help',
        'activate_emergency_response_system', 'get_Aed_or_Defibrillator',
        'check_response_by_shaking_shoulder_or_Tap_on_foot',
        'check_central_pulse_respiration', 'find_out_the_center_of_chest', 
        'compressor_position_with_the_patient', 'rate_of_compression', 
        'depth_of_compression', 'airway_management', 'head_tilt_chin_lift_or_jaw_thrust',
        'compression_respiration_ratio', 'cpr_quality'
    ]

    code_info_fields = ['code_number', 'code_call_time', 'code_announced_time', 'auditability', 'clarity']
    team_fields = ['team_leader', 'compressor', 'airway_bmv', 'monitor_defibrillator', 'iv_io_medication']
    defibrillator_fields = ['defibrillator_connected', 'defibrillator_connect_time', 'first_identified_rhythm', 'shock_time']
    communication_fields = ['team_communication', 'code_debriefing', 'bystander_communication', 'crowd_control']
    documentation_fields = ['code_form_posting', 'discrepancies_found', 'correction_advised', 'number_of_variations']
    assessment_fields = ['assessed_by_1', 'assessed_by_2', 'assessed_by_3']

    context = {
        'form': form,
        'immediate_fields': immediate_fields,
        'code_info_fields': code_info_fields,
        'team_fields': team_fields,
        'defibrillator_fields': defibrillator_fields,
        'communication_fields': communication_fields,
        'documentation_fields': documentation_fields,
        'assessment_fields': assessment_fields
    }

    return render(request, 'code1/code_blue_form.html', context)


def success(request):
    return render(request, 'code1/success.html')



def dashboard(request):
    context = {
        'code_blue_count': CodeBlueAssessment.objects.count(),
        'code_pink_count': CodePinkAssessment.objects.count(),
        'code_yellow_count': CodeYellowAssessment.objects.count(),
    }
    return render(request,'code1/dashboard.html')




from django.contrib import messages
from .forms import CodeYellowAssessmentForm
from .models import CodeYellowAssessment

from django.shortcuts import render, redirect
from .forms import CodePinkAssessmentForm

def code_pink_form_view(request):
    if request.method == 'POST':
        form = CodePinkAssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = CodePinkAssessmentForm()
    return render(request, 'code1/code_pink.html', {'form': form})





def code_yellow_assessment_view(request):
    if request.method == "POST":
        form = CodeYellowAssessmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Code Yellow Assessment submitted successfully!")
            return redirect('success')
    else:
        form = CodeYellowAssessmentForm()

    return render(request, 'code1/code_yellow_form.html', {'form': form})