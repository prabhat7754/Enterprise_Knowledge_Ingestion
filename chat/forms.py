from django import forms


class ChatForm(forms.Form):

    question = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ask anything about your uploaded documents..."
            }
        )
    )