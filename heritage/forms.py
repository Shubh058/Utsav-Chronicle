from django import forms
from django.contrib.auth.models import User
from .models import CommunityCapsule, Festival, IndianState


class CommunityCapsuleForm(forms.ModelForm):
    festival = forms.ModelChoiceField(
        queryset=Festival.objects.all(),
        required=False,
        empty_label="— Hyper-local / Unlisted Village Tradition —",
        widget=forms.Select(attrs={
            'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800'
        })
    )

    class Meta:
        model = CommunityCapsule
        fields = ['title', 'festival', 'village_town_name', 'state', 'family_tradition_story', 'photo']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
                'placeholder': "e.g. My Grandmother's Palm Jaggery Pongal in Madurai"
            }),
            'village_town_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
                'placeholder': "e.g. Alanganallur village or Guwahati"
            }),
            'state': forms.Select(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800'
            }),
            'family_tradition_story': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800 h-36',
                'placeholder': "Describe the unique family ritual, oral folklore, ancestral recipe variation, or indigenous village practices..."
            }),
            'photo': forms.FileInput(attrs={
                'class': 'w-full text-sm text-stone-600 file:mr-4 file:py-2 file:px-4 file:rounded-md file:border-0 file:text-sm file:font-semibold file:bg-amber-600 file:text-white hover:file:bg-amber-700 cursor-pointer'
            })
        }


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
            'placeholder': 'Create a secure password'
        })
    )
    password_confirm = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
            'placeholder': 'Confirm your password'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
                'placeholder': 'Unique username'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
                'placeholder': 'First Name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
                'placeholder': 'Last Name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-2.5 rounded-lg border border-amber-300/60 bg-amber-50/40 focus:ring-2 focus:ring-amber-500 focus:outline-none text-stone-800',
                'placeholder': 'name@example.com'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password')
        p2 = cleaned_data.get('password_confirm')
        if p1 and p2 and p1 != p2:
            self.add_error('password_confirm', "Passwords do not match.")
        return cleaned_data
