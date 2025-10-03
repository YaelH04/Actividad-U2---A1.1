from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo

class FormRegistro(FlaskForm):
    """Formulario de registro de usuario."""
    username = StringField('Nombre de usuario', 
                           validators=[DataRequired(), Length(min=4, max=25)])
    password = PasswordField('Contraseña',
                             validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirmar Contraseña', 
                                     validators=[DataRequired(), EqualTo('password', message='Las contraseñas deben coincidir.')])
    submit = SubmitField('Registrarse')

class FormLogin(FlaskForm):
    """Iniciar de sesión."""
    username = StringField('Nombre de usuario', validators=[DataRequired()])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Iniciar Sesión')