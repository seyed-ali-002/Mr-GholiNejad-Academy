from django import forms

from talk.models import ContactUs, CourseWanted, Tickets


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactUs
        fields = ('full_name', 'phone_number', 'message')

    full_name = forms.CharField(label='نام و نام خانوادگی', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : سید علی الحسینی'}))
    phone_number = forms.CharField(label='شماره تلفن', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : 09900105929', 'pattern': '[0]{1}[9]{1}[0-9]{9}'}))
    message = forms.CharField(label='متن نظر',
                              widget=forms.Textarea(
                                  attrs={'class': 'form-control', 'rows': '4', 'placeholder': 'پیام'}))


class CourseWantedForm(forms.ModelForm):
    class Meta:
        model = CourseWanted
        fields = ('full_name', 'course_name', 'message')

    full_name = forms.CharField(label='نام و نام خانوادگی', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : سید علی الحسینی'}))
    course_name = forms.CharField(label='نام دوره', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : آموزش درآمد از ایتا'}))
    message = forms.CharField(label='توضیح درباره دوره',
                              widget=forms.Textarea(
                                  attrs={'class': 'form-control', 'rows': '4', 'placeholder': 'سرفصل های دوره و ...'}))


class TicketForm(forms.ModelForm):
    class Meta:
        model = Tickets
        fields = ('subject', 'message', 'parent')

    subject = forms.CharField(label='موضوع تیکت', widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'مثال : دسترسی به دوره ها'}))
    message = forms.CharField(label='متن تیکت',
                              widget=forms.Textarea(
                                  attrs={'class': 'form-control', 'rows': '4', 'placeholder': 'توضیحات'}))
