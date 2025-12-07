from rest_framework import serializers
from .models import Teacher, Course, School, Enroll

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    # 定义一个自定义字段 teachers ，使用 SerializerMethodField 类型
    # 对于 teachers 字段，由于它是 SerializerMethodField 类型，
    # 系统会自动调用对应的 get_teachers 方法
    # 第17行重写了默认的序列化行为，将教师的字段作为一个列表返回
    teachers = serializers.SerializerMethodField()

    # get_teachers 方法接收当前正在序列化的 Course 对象作为 obj 参数
    def get_teachers(self, obj):
        # 调用 .values() 方法将这些教师对象转换为字典列表
        # teacher_set 是 Django ORM 自动为模型之间的关系创建的 反向查询管理器 。
        # 自动生成规则：
        # 1.命名规则 ：Django 默认使用 [模型名小写]_set 的格式创建反向关系管理器
        # 2.生成时机 ：当在模型之间定义了关系字段（如 ForeignKey、ManyToManyField）时自动生成
        # 3.作用 ：允许从关系的「一」端访问「多」端的数据
        return obj.teacher_set.values()

    class Meta:
        model = Course
        fields = '__all__'


class TeacherSerializer(serializers.ModelSerializer):
    courses = serializers.SerializerMethodField()

    def get_courses(self, obj):
        return obj.course_set.values()

    class Meta:
        model = Teacher
        fields = '__all__'


# 报名表
class EnrollSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enroll
        fields = '__all__'
