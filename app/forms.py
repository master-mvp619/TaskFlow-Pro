from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Regexp

password_policy = Regexp(
    r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]).{8,}$",
    message="La contraseña debe tener mínimo 8 caracteres, mayúscula, minúscula, número y símbolo."
)

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Contraseña', validators=[DataRequired(), Length(min=8, max=128)])
    remember = BooleanField('Recordarme')
    submit = SubmitField('Ingresar')

class RegisterForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField('Contraseña', validators=[DataRequired(), password_policy])
    submit = SubmitField('Crear cuenta')

class TaskForm(FlaskForm):
    title = StringField('Título', validators=[DataRequired(), Length(max=80)])
    description = TextAreaField('Descripción', validators=[Length(max=500)])
    priority = SelectField('Prioridad', choices=[('alta','Alta'),('media','Media'),('baja','Baja')], default='media')
    submit = SubmitField('Guardar')
