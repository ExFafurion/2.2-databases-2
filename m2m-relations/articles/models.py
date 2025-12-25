from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название')
    
    class Meta:
        verbose_name = 'Раздел'
        verbose_name_plural = 'Разделы'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=256, verbose_name='Название')
    text = models.TextField(verbose_name='Текст')
    published_at = models.DateTimeField(verbose_name='Дата публикации')
    image = models.ImageField(null=True, blank=True, verbose_name='Изображение')
    
    # Добавить связь многие-ко-многим через промежуточную модель Scope
    tags = models.ManyToManyField(
        Tag,
        through='Scope',
        through_fields=('article', 'tag'),
        related_name='articles'
    )

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-published_at']  # Для упорядочивания в шаблоне

    def __str__(self):
        return self.title


class Scope(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='scopes')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='scopes')
    is_main = models.BooleanField(default=False, verbose_name='Основной')
    
    class Meta:
        # Уникальность сочетания статьи и тега
        unique_together = ['article', 'tag']