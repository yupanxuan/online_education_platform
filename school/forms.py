from django import forms
from home.widgets import LayDateWidget
import datetime

# 自定义日期表单字段
# 带自定义日期字段模型的表单类
class CourseForm(forms.ModelForm):
    start_date = forms.DateField(label='开课日期', required=False,
                                 widget=LayDateWidget(attrs={'style': 'width:120px', 'readonly': 'true'}),
                                 # 初始化日期表单字段的值为当前日期
                                 initial=datetime.date.today())