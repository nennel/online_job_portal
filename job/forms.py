from django.forms import ModelForm
from .models import Company, Candidates

class ApplyForm(ModelForm):
    class Meta:
        model = Candidates
        fields = '__all__'