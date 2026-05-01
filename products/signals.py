from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete
from django_redis import get_redis_connection

from .models import Product


def clear_catalog_cache():
    try:
        redis_client = get_redis_connection("default")

        # Получаем все ключи с префиксом (учитывая версию)
        # Версия Django cache по умолчанию = 1
        pattern = f"*:1:catalog:*"

        keys = redis_client.keys(pattern)

        if keys:
            redis_client.delete(*keys)
            print(f"🧹 Очищен кэш каталога: удалено {len(keys)} ключей")
        else:
            print("ℹ️ Кэш каталога пуст")

    except Exception as e:
        print(f"⚠️ Ошибка: {e}")


@receiver([post_save, post_delete], sender=Product)
def clear_product_cache(sender, **kwargs):
    print("🔥🔥🔥 СИГНАЛ СРАБОТАЛ! Изменен товар 🔥🔥🔥")
    clear_catalog_cache()