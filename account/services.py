from django.core.cache import cache

def set_user_token_in_redis(user_id, refresh_token):

    key = f"user_jwt_{user_id}"
    
    timeout = 24 * 60 * 60 
    cache.set(key, str(refresh_token), timeout=timeout)


def get_user_token_from_redis(user_id):
    key = f"user_jwt_{user_id}"
    return cache.get(key)


def delete_user_token_from_redis(user_id):
    key = f"user_jwt_{user_id}"
    
    cache.delete(key)
