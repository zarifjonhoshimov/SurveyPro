from wtforms import Form, EmailField, StringField, TextAreaField
from wtforms.validators import DataRequired, Email, Length


class ContactForm(Form):
    name = StringField('Имя', validators=[DataRequired(), Length(min=2, max=80)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    message = TextAreaField('Сообщение', validators=[DataRequired(), Length(min=10, max=1200)])


class SubscribeForm(Form):
    email = EmailField('Введите email', validators=[DataRequired(), Email()])
