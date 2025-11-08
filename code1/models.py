from django.db import models

class CodeBlueAssessment(models.Model):
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    patient_unresponsive_time = models.CharField(max_length=100, blank=True)
    immediate_response = models.TextField(blank=True)

    checking_scene_safety = models.BooleanField(default=False)
    keeping_the_patient_in_supine_position = models.BooleanField(default=False)
    shout_for_nearby_help = models.BooleanField(default=False)
    activate_emergency_response_system = models.BooleanField(default=False)
    get_Aed_or_Defibrillator = models.BooleanField(default=False)
    check_response_by_shaking_shoulder_or_Tap_on_foot = models.BooleanField(default=False)
    check_central_pulse_respiration = models.BooleanField(default=False)
    find_out_the_center_of_chest = models.BooleanField(default=False)
    compressor_position_with_the_patient = models.BooleanField(default=False)
    rate_of_compression = models.BooleanField(default=False)
    depth_of_compression = models.BooleanField(default=False)
    airway_management = models.BooleanField(default=False)
    head_tilt_chin_lift_or_jaw_thrust = models.BooleanField(default=False)
    compression_respiration_ratio = models.BooleanField(default=False)
    cpr_quality = models.BooleanField(default=False)

    code_number = models.CharField(max_length=50, blank=True)
    code_call_time = models.CharField(max_length=100, blank=True)
    code_announced_time = models.CharField(max_length=100, blank=True)
    auditability = models.CharField(max_length=100, blank=True)
    clarity = models.CharField(max_length=100, blank=True)

    team_leader = models.CharField(max_length=100, blank=True)
    compressor = models.CharField(max_length=100, blank=True)
    airway_bmv = models.CharField(max_length=100, blank=True)
    monitor_defibrillator = models.CharField(max_length=100, blank=True)
    iv_io_medication = models.CharField(max_length=100, blank=True)

    defibrillator_connected = models.BooleanField(default=False)
    defibrillator_connect_time = models.CharField(max_length=100, blank=True)
    first_identified_rhythm = models.CharField(max_length=100, blank=True)
    shock_time = models.CharField(max_length=100, blank=True)
    team_communication = models.TextField(blank=True)

    code_debriefing = models.TextField(blank=True)
    bystander_communication = models.TextField(blank=True)
    crowd_control = models.TextField(blank=True)
    code_form_posting = models.BooleanField(default=False)
    discrepancies_found = models.TextField(blank=True)
    correction_advised = models.TextField(blank=True)
    number_of_variations = models.IntegerField(null=True, blank=True)

    assessed_by_1 = models.CharField(max_length=100, blank=True)
    assessed_by_2 = models.CharField(max_length=100, blank=True)
    assessed_by_3 = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Code Blue Assessment - {self.date} @ {self.location}"
from django.db import models



class CodePinkAssessment(models.Model):
    # --- Basic Info ---
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255)

    # --- Event Timings ---
    mock_drill_start_time = models.CharField(null=True, blank=True)
    code_pink_reported_time = models.CharField(null=True, blank=True)
    code_pink_announced_time = models.CharField(null=True, blank=True)
    security_guard_arrival_time = models.CharField(null=True, blank=True)
    gates_closed_time = models.CharField(null=True, blank=True)
    code_pink_called_off = models.CharField(null=True, blank=True)

    # --- Event Duration (TIME IN MINS) ---
    point_7 = models.PositiveIntegerField(null=True, blank=True)
    point_8 = models.PositiveIntegerField(null=True, blank=True)
    point_9 = models.PositiveIntegerField(null=True, blank=True)
    point_10 = models.PositiveIntegerField(null=True, blank=True)
    point_11 = models.PositiveIntegerField(null=True, blank=True)
    point_12 = models.PositiveIntegerField(null=True, blank=True)
    point_13 = models.PositiveIntegerField(null=True, blank=True)
    point_14 = models.PositiveIntegerField(null=True, blank=True)
    point_15 = models.PositiveIntegerField(null=True, blank=True)
    point_16 = models.PositiveIntegerField(null=True, blank=True)
    point_17 = models.PositiveIntegerField(null=True, blank=True)
    point_18 = models.PositiveIntegerField(null=True, blank=True)
    point_19 = models.PositiveIntegerField(null=True, blank=True)


    # --- Observations ---
    discrepancies_observed = models.TextField(blank=True)
    corrections_advised = models.TextField(blank=True)
    variations_observed = models.PositiveIntegerField(default=0)

    # --- Assessed By ---
    assessed_by_1 = models.CharField(max_length=255, blank=True)
    assessed_by_2 = models.CharField(max_length=255, blank=True)
    assessed_by_3 = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Code Pink Assessment - {self.date} ({self.location})"




YES_NO_NA = [
    ('Yes', 'Yes'),
    ('No', 'No'),
    ('NA', 'N/A'),
]



class CodeYellowAssessment(models.Model):
    # --- Basic Info ---
    date_of_drill = models.DateField()
    department = models.CharField(max_length=255)


    # --- Criteria Checks ---
    point_1 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_1_remark = models.TextField(blank=True)

    point_2 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_2_remark = models.TextField(blank=True)

    point_3 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_3_remark = models.TextField(blank=True)

    point_4 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_4_remark = models.TextField(blank=True)

    point_5 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_5_remark = models.TextField(blank=True)

    point_6 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_6_remark = models.TextField(blank=True)

    point_7 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_7_remark = models.TextField(blank=True)

    point_8 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_8_remark = models.TextField(blank=True)

    point_9 = models.CharField(max_length=10, choices=YES_NO_NA, blank=True)
    point_9_remark = models.TextField(blank=True)


    # --- Observations ---
    remarks = models.TextField(blank=True)
    other_comments = models.TextField(blank=True)
    observer_name = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Code Yellow Assessment - {self.date_of_drill} ({self.department})"
    




class CodeBrown(models.Model):
    CHEMICAL_TYPES = [
        ('ACID_ALKALI', 'Acid / Alkaline'),
        ('FLAMMABLE', 'Flammable'),
        ('OTHER', 'Other Chemical'),
    ]
    date = models.DateField()
    location = models.CharField(max_length=255)
    chemical_type = models.CharField(max_length=20, choices=CHEMICAL_TYPES)

    point_no1_date = models.DateField(blank=True, null=True)
    point_no1_remarks = models.TextField(blank=True, null=True)
    point_no2_date = models.DateField(blank=True, null=True)
    point_no2_remarks = models.TextField(blank=True, null=True)
    point_no3_date = models.DateField(blank=True, null=True)
    point_no3_remarks = models.TextField(blank=True, null=True)
    point_no4_date = models.DateField(blank=True, null=True)
    point_no4_remarks = models.TextField(blank=True, null=True)
    point_no5_date = models.DateField(blank=True, null=True)
    point_no5_remarks = models.TextField(blank=True, null=True)
    point_no6_date = models.DateField(blank=True, null=True)
    point_no6_remarks = models.TextField(blank=True, null=True)
    point_no7_date = models.DateField(blank=True, null=True)
    point_no7_remarks = models.TextField(blank=True, null=True)
    point_no8_date = models.DateField(blank=True, null=True)
    point_no8_remarks = models.TextField(blank=True, null=True)
    point_no9_date = models.DateField(blank=True, null=True)
    point_no9_remarks = models.TextField(blank=True, null=True)
    point_no10_date = models.DateField(blank=True, null=True)
    point_no10_remarks = models.TextField(blank=True, null=True)
    point_no11_date = models.DateField(blank=True, null=True)
    point_no11_remarks = models.TextField(blank=True, null=True)
    point_no12_date = models.DateField(blank=True, null=True)
    point_no12_remarks = models.TextField(blank=True, null=True)
    point_no13_date = models.DateField(blank=True, null=True)
    point_no13_remarks = models.TextField(blank=True, null=True)
    point_no14_date = models.DateField(blank=True, null=True)
    point_no14_remarks = models.TextField(blank=True, null=True)
    point_no15_date = models.DateField(blank=True, null=True)
    point_no15_remarks = models.TextField(blank=True, null=True)
    point_no16_date = models.DateField(blank=True, null=True)
    point_no16_remarks = models.TextField(blank=True, null=True)
    point_no17_date = models.DateField(blank=True, null=True)
    point_no17_remarks = models.TextField(blank=True, null=True)
    point_no18_date = models.DateField(blank=True, null=True)
    point_no19_remarks = models.TextField(blank=True, null=True)
    point_no19_date = models.DateField(blank=True, null=True)
    point_no20_remarks = models.TextField(blank=True, null=True)
    point_no20_date = models.DateField(blank=True, null=True)
    point_no21_remarks = models.TextField(blank=True, null=True)
    point_no21_date = models.DateField(blank=True, null=True)
    point_no22_remarks = models.TextField(blank=True, null=True)
    point_no22_date = models.DateField(blank=True, null=True)
    flammable_point_no1_date = models.DateField(blank=True, null=True)
    flammable_point_no1_remarks = models.TextField(blank=True, null=True)
    flammable_point_no2_date = models.DateField(blank=True, null=True)
    flammable_point_no2_remarks = models.TextField(blank=True, null=True)
    flammable_point_no3_date = models.DateField(blank=True, null=True)
    flammable_point_no3_remarks = models.TextField(blank=True, null=True)
    flammable_point_no4_date = models.DateField(blank=True, null=True)
    flammable_point_no4_remarks = models.TextField(blank=True, null=True)
    flammable_point_no5_date = models.DateField(blank=True, null=True)
    flammable_point_no5_remarks = models.TextField(blank=True, null=True)
    flammable_point_no6_date = models.DateField(blank=True, null=True)
    flammable_point_no6_remarks = models.TextField(blank=True, null=True)
    flammable_point_no7_date = models.DateField(blank=True, null=True)
    flammable_point_no7_remarks = models.TextField(blank=True, null=True)
    flammable_point_no8_date = models.DateField(blank=True, null=True)
    flammable_point_no8_remarks = models.TextField(blank=True, null=True)
    flammable_point_no9_date = models.DateField(blank=True, null=True)
    flammable_point_no9_remarks = models.TextField(blank=True, null=True)
    flammable_point_no10_date = models.DateField(blank=True, null=True)
    flammable_point_no10_remarks = models.TextField(blank=True, null=True)
    flammable_point_no11_date = models.DateField(blank=True, null=True)
    flammable_point_no11_remarks = models.TextField(blank=True, null=True)
    flammable_point_no12_date = models.DateField(blank=True, null=True)
    flammable_point_no12_remarks = models.TextField(blank=True, null=True)
    flammable_point_no13_date = models.DateField(blank=True, null=True)
    flammable_point_no13_remarks = models.TextField(blank=True, null=True)
    flammable_point_no14_date = models.DateField(blank=True, null=True)
    flammable_point_no14_remarks = models.TextField(blank=True, null=True)
    flammable_point_no15_date = models.DateField(blank=True, null=True)
    flammable_point_no15_remarks = models.TextField(blank=True, null=True)
    flammable_point_no16_date = models.DateField(blank=True, null=True)
    flammable_point_no16_remarks = models.TextField(blank=True, null=True)
    flammable_point_no17_date = models.DateField(blank=True, null=True)
    flammable_point_no17_remarks = models.TextField(blank=True, null=True)
    flammable_point_no18_date = models.DateField(blank=True, null=True)
    flammable_point_no18_remarks = models.TextField(blank=True, null=True)
    flammable_point_no19_date = models.DateField(blank=True, null=True)
    flammable_point_no19_remarks = models.TextField(blank=True, null=True)
    flammable_point_no20_date = models.DateField(blank=True, null=True)
    flammable_point_no20_remarks = models.TextField(blank=True, null=True)
    flammable_point_no21_date = models.DateField(blank=True, null=True)
    flammable_point_no21_remarks = models.TextField(blank=True, null=True)
    flammable_point_no22_date = models.DateField(blank=True, null=True)
    flammable_point_no22_remarks = models.TextField(blank=True, null=True)
    flammable_point_no23_date = models.DateField(blank=True, null=True)
    flammable_point_no23_remarks = models.TextField(blank=True, null=True)
    liquids_points_no1_date = models.DateField(blank=True,null=True)
    liquids_points_no1_remarks = models.TextField(blank=True,null=True)
    liquids_points_no2_date = models.DateField(blank=True,null=True)
    liquids_points_no2_remarks = models.TextField(blank=True,null=True)
    liquids_points_no3_date = models.DateField(blank=True,null=True)
    liquids_points_no3_remarks = models.TextField(blank=True,null=True)
    liquids_points_no4_date = models.DateField(blank=True,null=True)
    liquids_points_no4_remarks = models.TextField(blank=True,null=True)
    liquids_points_no5_date = models.DateField(blank=True,null=True)
    liquids_points_no5_remarks = models.TextField(blank=True,null=True)
    liquids_points_no6_date = models.DateField(blank=True,null=True)
    liquids_points_no6_remarks = models.TextField(blank=True,null=True)

    variations_observed = models.TextField(blank=True, null=True)
    

    def __str__(self):
        return f"{self.date} - {self.location}"



