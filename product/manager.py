from django.db import models
from django.db.models import OuterRef, Subquery, Min


class ProductQuerySet(models.QuerySet):
    def with_min_price(self):
        from .models import Package

        min_price_sub = Package.objects.filter(
            product=OuterRef('pk')
        ).order_by().values('product').annotate(
            mp=Min('price')
        ).values('mp')
        return self.annotate(min_price=Subquery(min_price_sub))

    def with_all_packages(self):
        from .models import Package

        return self.prefetch_related(
            models.Prefetch(
                'packages',
                queryset=Package.objects.only('id', 'name', 'price', 'duration')
            )
        )


class ProductManager(models.Manager):
    def get_queryset(self):
        return ProductQuerySet(self.model, using=self._db)

    def list(self):
        return self.get_queryset().with_min_price()

    def detail(self, product_id):
        return self.get_queryset().filter(id=product_id).with_all_packages().first()
