from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Regexp

class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=100)])
    phone = StringField("Phone", validators=[
        DataRequired(),
        Regexp(r'^\+?[0-9\s\-]{7,20}$', message="Invalid phone number.")
    ])
    email = StringField("Email", validators=[
        DataRequired(), Email(message="Invalid email address.")
    ])
    address = StringField("Address", validators=[Length(max=200)])
    submit = SubmitField("Save")
