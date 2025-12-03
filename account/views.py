
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.conf import settings



def get_cookie_options(lifetime_seconds):
    return {
        'httponly': True,     
        'secure': True,      
        'samesite': 'Lax',    
        'max_age': lifetime_seconds
    }


class CustomTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            access_token = response.data.get('access')
            refresh_token = response.data.get('refresh')

            response.set_cookie(
                'access_token',
                access_token,
                **get_cookie_options(15 * 60) 
            )

            response.set_cookie(
                'refresh_token',
                refresh_token,
                **get_cookie_options(7 * 24 * 60 * 60)
            )

            
            del response.data['access']
            del response.data['refresh']
            
            response.data['message'] = 'Login successful, tokens set in cookies'

        return response

class CustomTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        # چون رفرش توکن در کوکی است، باید آن را به دیتای ریکوئست تزریق کنیم
        # تا SimpleJWT بتواند آن را پردازش کند
        refresh_token = request.COOKIES.get('refresh_token')
        
        if not refresh_token:
            return Response({"detail": "Refresh token not found in cookies"}, status=status.HTTP_401_UNAUTHORIZED)

        # قرار دادن توکن در دیتا برای پردازش توسط کلاس پدر
        request.data['refresh'] = refresh_token

        try:
            response = super().post(request, *args, **kwargs)
        except Exception as e:
             return Response({"detail": "Invalid refresh token"}, status=status.HTTP_401_UNAUTHORIZED)

        if response.status_code == 200:
            access_token = response.data.get('access')
            
            # آپدیت کردن کوکی اکسس توکن
            response.set_cookie(
                'access_token',
                access_token,
                **get_cookie_options(15 * 60)
            )
            
            # حذف اکسس از بادی ریسپانس
            del response.data['access']
            
            # اگر تنظیمات Rotate Refresh Token دارید، اینجا باید رفرش توکن جدید را هم ست کنید
            if 'refresh' in response.data:
                 refresh_token_new = response.data.get('refresh')
                 response.set_cookie(
                    'refresh_token',
                    refresh_token_new,
                    **get_cookie_options(7 * 24 * 60 * 60)
                )
                 del response.data['refresh']

        return response

class LogoutView(APIView):
    def post(self, request):
        response = Response({"message": "Logged out successfully"})
        # حذف کوکی‌ها با ست کردن مقدار خالی و انقضای فوری
        response.delete_cookie('access_token')
        response.delete_cookie('refresh_token')
        return response



