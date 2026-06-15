from django import forms

from talk.models import PostComments, CourseComments


class PostCommentForm(forms.ModelForm):
    class Meta:
        model = PostComments
        fields = ('name', 'phone_number', 'comment', 'post', 'parent')

    name = forms.CharField(label='نام و نام خانوادگی', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : سید علی الحسینی'}))
    phone_number = forms.CharField(label='شماره تلفن', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : 09900105929', 'pattern': '[0]{1}[9]{1}[0-9]{9}'}))
    comment = forms.CharField(label='متن نظر',
                              widget=forms.Textarea(attrs={'class': 'form-control', 'rows': '4'}))
    check_box = forms.BooleanField(label='قوانین سایت را مطالعه کرده و می‌پذیرم', widget=forms.CheckboxInput(
        attrs={'class': 'form-check-input mx-2'}))


class CourseCommentForm(forms.ModelForm):
    class Meta:
        model = CourseComments
        fields = ('name', 'phone_number', 'comment', 'course', 'parent')

    name = forms.CharField(label='نام و نام خانوادگی', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : سید علی الحسینی'}))
    phone_number = forms.CharField(label='شماره تلفن', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : 09900105929', 'pattern': '[0]{1}[9]{1}[0-9]{9}'}))
    comment = forms.CharField(label='متن نظر',
                              widget=forms.Textarea(attrs={'class': 'form-control', 'rows': '4'}))
    check_box = forms.BooleanField(label='قوانین سایت را مطالعه کرده و می‌پذیرم', widget=forms.CheckboxInput(
        attrs={'class': 'form-check-input mx-2'}))
