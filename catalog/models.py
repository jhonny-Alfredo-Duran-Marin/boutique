from django.db import models
ESTADO_ACTIVO = (('activo', 'Activo'), ('inactivo', 'Inactivo'))
TALLAS = (('S', 'Small'), ('M', 'Medium'), ('L', 'Large'), ('XL', 'Extra Large'))
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    estado = models.CharField(max_length=10, choices=ESTADO_ACTIVO, default='activo')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'categoria'
    
    def __str__(self):
        return self.nombre
    
class Producto(models.Model):
    codigo = models.CharField(max_length=32, unique=True, null=True, blank=True)
    slug = models.SlugField(max_length=160, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')
    descripcion = models.TextField(blank=True, default='')
    estado = models.CharField(max_length=10, choices=ESTADO_ACTIVO, default='activo')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'producto'
    
    def __str__(self):
        return self.nombre
    
class ProductoImagen(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='imagenes')
    url = models.URLField()
    principal = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'producto_imagen'
    
    def __str__(self):
        return f"Imagen de {self.producto.nombre}"
    
class ProductoVariante(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='variantes')
    sku = models.CharField(max_length=50, unique=True)
    talla = models.CharField(max_length=2, choices=TALLAS)
    color = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    costo = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    estado = models.CharField(max_length=10, choices=ESTADO_ACTIVO, default='activo')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    barcode = models.CharField(max_length=100, blank=True, default='', unique=True)
    

    class Meta:
        db_table = 'producto_variante'

    def __str__(self):
        return f"{self.producto.nombre} - {self.sku} - {self.talla} - {self.color}"