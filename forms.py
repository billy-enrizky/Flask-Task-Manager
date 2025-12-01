from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField
from wtforms.validators import DataRequired

class AddTaskForm(FlaskForm):
    title = StringField('Task Name', validators=[DataRequired()])
    desc = StringField('Task desc',validators=[DataRequired()])
    category = SelectField('Category', coerce=int, validators=[], choices=[])
    submit = SubmitField('Submit')

class DeleteTaskForm(FlaskForm):
    submit = SubmitField('Delete Task')

class CategoryForm(FlaskForm):
    name = StringField('Category Name', validators=[DataRequired()])
    submit = SubmitField('Submit')
