from django import forms
from .models import CodeBlueAssessment

class CodeBlueAssessmentForm(forms.ModelForm):
    class Meta:
        model = CodeBlueAssessment
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-input'}),
            'location': forms.TextInput(attrs={'class': 'form-input'}),
            'patient_unresponsive_time': forms.TextInput(attrs={'class': 'form-input'}),
            'immediate_response': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only main fields are required
        required_fields = [
            'date', 'time', 'location', 'patient_unresponsive_time',
             
        ]
        for field_name, field in self.fields.items():
            field.required = False  # Set all fields optional first
        for field_name in required_fields:
            if field_name in self.fields:
                self.fields[field_name].required = True  # Make only main fields required




from django import forms
from .models import CodePinkAssessment

class CodePinkAssessmentForm(forms.ModelForm):
    class Meta:
        model = CodePinkAssessment
        fields = '__all__'
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'mock_drill_start_time': forms.TimeInput(attrs={'type': 'time'}),
            'code_pink_reported_time': forms.TimeInput(attrs={'type': 'time'}),
            'code_pink_announced_time': forms.TimeInput(attrs={'type': 'time'}),
            'security_guard_arrival_time': forms.TimeInput(attrs={'type': 'time'}),
            'gates_closed_time': forms.TimeInput(attrs={'type': 'time'}),
            'code_pink_called_off': forms.TimeInput(attrs={'type': 'time'}),
        }
        labels = {
            'point_7': 'The announcement of Code PINK was provided correctly over the PA system & was heard in all areas of the premises as “Code PINK + location” with age & gender of the missing child, three times',
            'point_8': 'Upon notification of the abduction, via the overhead announcement, staff responded with a sense of urgency & seriousness',
            'point_9': 'The charge person reassure and support parents.',
            'point_10': 'The in-charge should function as communication point and gather as much information as possible about the missing child',
            'point_11': 'Upon notification of the abduction, staff quickly proceeded to egress points to secure the exits & stairwells in the area',
            'point_12': 'PRO visited the area from where the child/baby is missing and take information about the situation, meet the parents and assure them of all possible efforts on part of hospital.',
            'point_13': 'Staff from nearby department (1 each) and attender staff (8) have reached the location to form search team',
            'point_14': 'Security supervisor take up the role of incident commander and allocate the area for the search team into 4.',
            'point_15': 'Security checked all visitors/suspicious persons observed with infants meeting the Code Pink announcement criteria and/or carrying bags or containers large enough to conceal an infant or small child',
            'point_16': 'The charge person or designee in every department initiated the proper search plan and took charge of their area',
            'point_17': 'The video surveillance system was able to be utilized for reviewing camera surveillance of facility',
            'point_18': 'The emergency response provided by the Code Pink team was timely & appropriate',
            'point_19': 'Code PINK called off at',

        }






from django import forms
from .models import CodeYellowAssessment

YES_NO_NA = [
    ('Yes', 'Yes'),
    ('No', 'No'),
    ('NA', 'N/A'),
]


class CodeYellowAssessmentForm(forms.ModelForm):
    class Meta:
        model = CodeYellowAssessment
        fields = '__all__'
        widgets = {
            'date_of_drill': forms.DateInput(attrs={'type': 'date', 'class': 'border rounded-md p-2 w-full'}),
            'department': forms.TextInput(attrs={'class': 'border rounded-md p-2 w-full'}),
            'remarks': forms.Textarea(attrs={'class': 'border rounded-md p-2 w-full', 'rows': 3}),
            'other_comments': forms.Textarea(attrs={'class': 'border rounded-md p-2 w-full', 'rows': 3}),
            'observer_name': forms.TextInput(attrs={'class': 'border rounded-md p-2 w-full'}),
        }

        labels = {
            'point_1': 'Are users informed about the interruption in HIS due to unplanned down time.',
            'point_2': 'Are staff aware of their roles during unplanned HIS  downtime',
            'point_3': 'Staff aware of location of the manual back up forms and the forms were easily accessible',
            'point_4': 'Transformation to manual documentation by the staff was smooth',
            'point_5': 'Are the essential manual forms available for continuity of patient care',
            'point_6': 'Patient care continued without any interruption',
            'point_7': 'After the successful Downtime, whether the  staff are aware that all manual documentation to be entered in HIS for data recovery',
            'point_8': 'Are staff aware that the documented manual forms are to be sent to MRD to upload in patient EMR',
            'point_9': 'Any untoward incident/event reported/observed during the code.',
            'remarks': 'General Observations',
            'other_comments': 'Additional Comments',
            'observer_name': 'Observer Name',
        }

