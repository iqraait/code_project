from django.contrib import admin
from .models import CodeBlueAssessment

@admin.register(CodeBlueAssessment)
class CodeBlueAssessmentAdmin(admin.ModelAdmin):
    # Fields to display in the list view
    list_display = ('date', 'time', 'location', 'team_leader', 'compressor', 'airway_bmv')
    
    # Fields to search by
    search_fields = ('location', 'team_leader', 'compressor', 'airway_bmv')
    
    # Filter options in the sidebar
    list_filter = ('date', 'checking_scene_safety', 'activate_emergency_response_system', 'defibrillator_connected')
    
    # Group fields into sections for better readability
    fieldsets = (
        ('Patient Information', {
            'fields': ('date', 'time', 'location', 'patient_unresponsive_time', 'immediate_response')
        }),
        ('Immediate Response Actions', {
            'fields': (
                'checking_scene_safety',
                'keeping_the_patient_in_supine_position',
                'shout_for_nearby_help',
                'activate_emergency_response_system',
                'get_Aed_or_Defibrillator',
                'check_response_by_shaking_shoulder_or_Tap_on_foot',
                'check_central_pulse_respiration',
                'find_out_the_center_of_chest',
                'compressor_position_with_the_patient',
                'rate_of_compression',
                'depth_of_compression',
                'airway_management',
                'head_tilt_chin_lift_or_jaw_thrust',
                'compression_respiration_ratio',
                'cpr_quality',
            )
        }),
        ('Code Information', {
            'fields': ('code_number', 'code_call_time', 'code_announced_time', 'auditability', 'clarity')
        }),
        ('Team Members', {
            'fields': ('team_leader', 'compressor', 'airway_bmv', 'monitor_defibrillator', 'iv_io_medication')
        }),
        ('Defibrillator & Shock', {
            'fields': ('defibrillator_connected', 'defibrillator_connect_time', 'first_identified_rhythm', 'shock_time')
        }),
        ('Communication & Debriefing', {
            'fields': ('team_communication', 'code_debriefing', 'bystander_communication', 'crowd_control')
        }),
        ('Documentation', {
            'fields': ('code_form_posting', 'discrepancies_found', 'correction_advised', 'number_of_variations')
        }),
        ('Assessment', {
            'fields': ('assessed_by_1', 'assessed_by_2', 'assessed_by_3')
        }),
    )

    # Optional: display checkboxes nicely in list view
    list_editable = ('team_leader', 'compressor', 'airway_bmv')

    # Optional: ordering
    ordering = ('-date', 'time')




from django.contrib import admin
from .models import CodePinkAssessment

@admin.register(CodePinkAssessment)
class CodePinkAssessmentAdmin(admin.ModelAdmin):
    # Columns displayed in the list view
    list_display = (
        'date',
        'time',
        'location',
        'mock_drill_start_time',
        'code_pink_reported_time',
        'code_pink_called_off',
        'assessed_by_1',
    )

    # Fields to filter by in the sidebar
    list_filter = (
        'date',
        'location',
        'assessed_by_1',
        'assessed_by_2',
        'assessed_by_3',
    )

    # Fields searchable via the search box
    search_fields = (
        'location',
        'assessed_by_1',
        'assessed_by_2',
        'assessed_by_3',
    )

    # Organize fields in the detail view
    fieldsets = (
        ('Basic Info', {
            'fields': ('date', 'time', 'location')
        }),
        ('Event Timings', {
            'fields': (
                'mock_drill_start_time',
                'code_pink_reported_time',
                'code_pink_announced_time',
                'security_guard_arrival_time',
                'gates_closed_time',
                'code_pink_called_off',
            )
        }),
        ('Event Duration (Minutes)', {
            'fields': (
                'point_7', 'point_8', 'point_9', 'point_10',
                'point_11', 'point_12', 'point_13', 'point_14',
                'point_15', 'point_16', 'point_17', 'point_18',
                'point_19',
            )
        }),
        ('Observations', {
            'fields': (
                'discrepancies_observed',
                'corrections_advised',
                'variations_observed',
            )
        }),
        ('Assessed By', {
            'fields': (
                'assessed_by_1',
                'assessed_by_2',
                'assessed_by_3',
            )
        }),
    )

    # Optional: make list editable
    list_editable = ('mock_drill_start_time', 'code_pink_reported_time', 'code_pink_called_off')



from django.contrib import admin
from .models import CodeYellowAssessment

@admin.register(CodeYellowAssessment)
class CodeYellowAssessmentAdmin(admin.ModelAdmin):
    # Columns displayed in the list view
    list_display = ('date_of_drill', 'department', 'observer_name', 'remarks_summary')
    
    # Fields you can search by
    search_fields = ('department', 'observer_name')
    
    # Filters on the right sidebar
    list_filter = ('date_of_drill', 'department')
    
    # Make the admin form more organized using fieldsets
    fieldsets = (
        ('Basic Information', {
            'fields': ('date_of_drill', 'department')
        }),
        ('Criteria Checks', {
            'fields': (
                ('point_1', 'point_1_remark'),
                ('point_2', 'point_2_remark'),
                ('point_3', 'point_3_remark'),
                ('point_4', 'point_4_remark'),
                ('point_5', 'point_5_remark'),
                ('point_6', 'point_6_remark'),
                ('point_7', 'point_7_remark'),
                ('point_8', 'point_8_remark'),
                ('point_9', 'point_9_remark'),
            ),
            'classes': ('collapse',),
        }),
        ('Observations', {
            'fields': ('remarks', 'other_comments', 'observer_name'),
            'classes': ('collapse',),
        }),
    )

    # Optional: Show a short version of remarks in the list view
    def remarks_summary(self, obj):
        return (obj.remarks[:50] + '...') if obj.remarks and len(obj.remarks) > 50 else obj.remarks
    remarks_summary.short_description = 'Remarks'




POINT_LABELS = {
    "point_no1_date": "1️⃣ Activate the spill - Date",
    "point_no1_remarks": "1️⃣ Activate the spill - Remarks",
    "point_no2_date": "2️⃣ Primary witness ensured the chemical - Date",
    "point_no2_remarks": "2️⃣ Primary witness ensured the chemical - Remarks",
    "point_no3_date": "3️⃣ Witness activate the spill - Date",
    "point_no3_remarks": "3️⃣ Witness activate the spill - Remarks",
    "point_no4_date": "4️⃣ Vacate people from the vicinity - Date",
    "point_no4_remarks": "4️⃣ Vacate people from the vicinity - Remarks",
    "point_no5_date": "5️⃣ Place caution board - Date",
    "point_no5_remarks": "5️⃣ Place caution board - Remarks",
    "point_no6_date": "6️⃣ Confine contaminated area with warning board - Date",
    "point_no6_remarks": "6️⃣ Confine contaminated area with warning board - Remarks",
    "point_no7_date": "7️⃣ Fire and safety officer to refer Material Safety Data Sheet and supervise the spill management - Date",
    "point_no7_remarks": "7️⃣  Fire and safety officer to refer Material Safety Data Sheet and supervise the spill management - Remarks",
    "point_no8_date": "8️⃣ Fire and safety officer to inform electrician (if required) - Date",
    "point_no8_remarks": "8️⃣ Fire and safety officer to inform electrician (if required) - Remarks",
    "point_no9_date": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Date",
    "point_no9_remarks": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Remarks",
    "point_no10_date": "🔟 Remove all combustible material near to the spill - Date",
    "point_no10_remarks": "🔟 Remove all combustible material near to the spill - Remarks",
    "point_no11_date": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Date",
    "point_no11_remarks": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Remarks",
    "point_no12_date": "🔟 Remove all combustible material near to the spill - Date",
    "point_no12_remarks": "🔟 Remove all combustible material near to the spill - Remarks",
    "point_no13_date": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Date",
    "point_no13_remarks": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Remarks",
    "point_no14_date": "🔟 Remove all combustible material near to the spill - Date",
    "point_no14_remarks": "🔟 Remove all combustible material near to the spill - Remarks",
    "point_no15_date": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Date",
    "point_no15_remarks": "9️⃣ Electrician to control all sources of ignition - turn off all electrical and heat generating equipment - Remarks",
    "point_no16_date": "🔟 Remove all combustible material near to the spill - Date",
    "point_no16_remarks": "🔟 Remove all combustible material near to the spill - Remarks",
    
}