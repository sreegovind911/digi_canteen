from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class CustomerSignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('role',)

    def clean_role(self):
        role = self.cleaned_data.get('role')
        if role != 'customer':
            raise forms.ValidationError("Only customers can sign up through this form.")
        return role

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')