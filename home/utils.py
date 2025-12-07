from rest_framework.pagination import PageNumberPagination

# 自定义分页器参数
class ThePager(PageNumberPagination):
    # 使用 ：当客户端发送请求如 GET /api/schools/?page=2 时，
    # Django REST Framework 会通过 'page' 参数识别用户想要获取第 2 页的数据
    # Django REST Framework 会自动解析这些参数，并据此进行数据分页处理
    page_query_param = 'page'
    page_size_query_param = 'size'