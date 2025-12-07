# 自定义组件开发
# 自定义适合中国人风格和操作习惯的日期选择组件
from django.forms import Widget, Media, widgets

# 自定义日期类
class LayDateWidget(widgets.TextInput):
  def __init__(self, mintime=None, attrs=None):
    super().__init__(attrs)
    # 定义原始日期属性，接收参数传递进来的日期值
    self.mintime = mintime
    # 定义日期选择框的外观属性，接收参数设置值
    self.attrs = attrs
  # @property 装饰器，将方法转换为属性，调用时不需要加括号
  @property
  def media(self):
    # js是日期选择框的js文件路径，laydate.js是laydate插件的js文件
    js = ["laydate/laydate.js"]
    # 返回的是Media对象，包含js文件路径
    return Media(js=["%s" % path for path in js])

  def render(self, name, value, attrs=None, renderer=None):
    # 渲染定义完的日期对象，并返回调用处
    out = super(LayDateWidget, self).render(name, value, attrs)
    # 
    out += """
<script>
var $ = django.jQuery
var v = $('#id_{name}').val();
$('#id_{name}').val(v.substr(0,10));
laydate({{
   elem: '#id_{name}',
   format: 'YYYY-MM-DD',
   {mintime} }});
</script>""".format(name=name, mintime="min: '" + self.mintime.strftime("%Y-%m-%d") + "'," if self.mintime else "")
    return out



