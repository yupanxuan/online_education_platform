from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import JSONParser
from django.http.response import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import School, Course, Teacher
from .serializer import CourseSerializer, SchoolSerializer, TeacherSerializer, EnrollSerializer
from home.utils import ThePager
# Create your views here.

# 学校
class SchoolView(APIView):
    def get(self, request, *args, **kwargs):
        # 根据 URL 传递的 id 参数，查询指定的学校
        # 如果参数中没有 id，则返回所有学校
        # query_params 是一个字典，用于存储查询参数
        if 'id' in request.query_params:
            schools = School.objects.filter(id=request.query_params['id'])
        else:
            schools = School.objects.order_by('id')  # 添加排序以避免分页警告
        pg = ThePager()
        # ThePager 继承了 rest_framework.pagination 的 PageNumberPagination
        # paginate_queryset 方法是ThePager 父类的方法
        # 三个参数分别是：
        # 1. 需要分页的查询集（QuerySet），即前面代码中从数据库获取的学校数据
        # 2. HTTP请求对象，包含用户的查询参数（如page和size）
        # 3. 视图实例本身，用于访问视图相关的属性和方法
        # items 是分页后的学校数据，只包含当前页的数据
        items = pg.paginate_queryset(schools, request, self)
        # 创建序列化器实例并执行数据序列化操作。
        # items ：要序列化的数据集合，通常是 QuerySet 类型（此处是分页后的学校数据）
        # many=True ：表示 items 包含多个对象，序列化器需要处理一个集合而不是单个对象
        # 为什么使用 many=True
        # 当序列化单个对象时（例如单个学校），不需要设置 many=True
        # 当序列化多个对象时（如分页后的多个学校记录），必须设置 many=True
        # 这告诉序列化器要处理一个列表/集合而不是单个对象，序列化器会循环处理集合中的每个元素
        serializer = SchoolSerializer(items, many=True)
        # 返回浏览器
        # .data ：序列化器处理后的数据，通常是一个字典或列表，包含序列化后的字段值
        # pg.get_paginated_response(serializer.data) ：
        # 调用分页器的 get_paginated_response 方法，将序列化后的数据封装为分页响应格式
        # 包含当前页数据、分页信息（如总页数、当前页号等）
        return pg.get_paginated_response(serializer.data)

# 课程
class CourseView(APIView):
    def get(self, request, *args, **kwargs):
        # 如果参数中有id，则返回一条记录
        # 否则返回全部记录
        if 'id' in request.query_params:
            courses = Course.objects.filter(id=request.query_params['id'])
        else:
            courses = Course.objects.order_by('id')  # 添加排序以避免分页警告
        if 'school' in request.query_params:
            # 双下划线语法（ school__exact ）
            # 这是 Django ORM 特有的字段查询语法
            # school 指的是 Course 模型中的外键字段名
            # __exact 是一个查询谓词（lookup），表示精确匹配
            # 整个 school__exact 表示："匹配 course 的 school 外键字段值与给定值完全相等的记录"
            # 注：在 Django 中， __exact 是默认的查询谓词，可以简写为 school=值 ，但显式写出更清晰
            courses = courses.filter(school__exact=request.query_params['school'])
        # 分页功能
        pg = ThePager()
        items = pg.paginate_queryset(courses, request, self)
        serializer = CourseSerializer(items, many=True)
        return pg.get_paginated_response(serializer.data)

    def post(self, request):
      # is_authenticated 属性
      # 一个布尔值属性，用于检查用户是否已认证（已登录）
      # 对于已登录用户，返回 True
      # 对于未登录用户（AnonymousUser），返回 False
      # 注意：这是一个属性，不是方法，不需要加括号调用
        print(request.user.username, ' is logined: ', request.user.is_authenticated)
        # 判断用户是否登录,仅登录用户允许提交
        if request.user.is_authenticated:
            data = request.data
            course = Course.objects.get(id=data['id'])
            if course:
                # 更新课程状态
                course.status = data['status']
                course.save()
                return JsonResponse({"success": 1})
        else:
            return JsonResponse({"success": 0})


# 教师
class TeacherView(APIView):
    def get(self, request, *args, **kwargs):
        if 'id' in request.query_params:
            teachers = Teacher.objects.filter(id=request.query_params['id'])
        else:
            teachers = Teacher.objects.order_by('id')  # 添加排序以避免分页警告
        if 'school' in request.query_params:
            teachers = teachers.filter(school__exact=request.query_params['school'])  # 修正变量名错误
        pg = ThePager()
        items = pg.paginate_queryset(teachers, request, self)
        serializer = TeacherSerializer(items, many=True)
        return pg.get_paginated_response(serializer.data)


class EnrollView(APIView):
    def post(self, request):
        enroll = EnrollSerializer(data=request.data)
        if enroll.is_valid():
            enroll.save()
            return JsonResponse({'success': 1})
        else:
            return JsonResponse({'success': 0})