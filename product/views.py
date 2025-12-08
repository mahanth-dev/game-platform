from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Product
from .serializer import ProductListSerializer, ProductDetailSerializer


class ProductListView(APIView):
    def get(self, request):
        qs = Product.objects.list()      # تمام منطق دیتابیس داخل Manager
        ser = ProductListSerializer(qs, many=True)
        return Response(ser.data)


class ProductDetailView(APIView):
    def get(self, request, id):
        product = Product.objects.detail(id)
        if not product:
            return Response({'error': 'not found'}, status=404)

        ser = ProductDetailSerializer(product)
        return Response(ser.data)



