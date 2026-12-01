# FerroStock_ADSO — Sistema de Control de Inventario y Ferretería

Stack contenedorizado con **Django + Django REST Framework + MySQL 8.4 + phpMyAdmin**.

## Servicios (`docker-compose.yml`)

| Servicio | Contenedor | Puerto Host | Descripción |
| :--- | :--- | :--- | :--- |
| `db` | `mysql_ferrostock_db` | `3309` | MySQL 8.4 con volumen persistente `datos_mysql_ferrostock` |
| `web` | `web_ferrostock_django` | `8000` | Backend Django + DRF + Gunicorn |
| `phpmyadmin` | `phpmyadmin_ferrostock` | `8081` | Gestor visual phpMyAdmin |

## Modelo Principal: `ProductoFerreteria` (10 campos)

Tabla en MySQL: `producto_ferreteria`

- `sku` (`CharField`, único, ej. `FER-8842`)
- `nombre_producto` (`CharField`, max 180)
- `categoria` (`CharField`: `Herramientas Eléctricas`, `Plomería`, `Pinturas`, `Tornillería`)
- `marca` (`CharField`, max 80)
- `precio_compra` (`DecimalField`, `max_digits=12`, `decimal_places=2`)
- `precio_venta` (`DecimalField`, `max_digits=12`, `decimal_places=2`)
- `stock_actual` (`PositiveIntegerField`)
- `stock_minimo` (`PositiveIntegerField`)
- `pasillo_ubicacion` (`CharField`, max 20)
- `activo` (`BooleanField`, `default=True`)

## Prueba de Sustentación

### 1. Recompilar y levantar el entorno
```bash
docker compose down
docker compose up -d --build
```

### 2. Crear superusuario para agregar productos desde `/admin/`
```bash
docker compose exec web python manage.py createsuperuser
```

Ingresa a `http://localhost:8000/admin/`, inicia sesión y entra a **Inventario de Ferretería -> Productos de Ferretería** para agregar o editar productos.

### 3. Crear 4 productos mediante POST (API REST)
```powershell
$productos = @(
  '{"sku":"FER-8842","nombre_producto":"Taladro Percutor 20V","categoria":"Herramientas Eléctricas","marca":"DeWalt","precio_compra":"320000.00","precio_venta":"459900.00","stock_actual":15,"stock_minimo":4,"pasillo_ubicacion":"P01-A2","activo":true}',
  '{"sku":"FER-2104","nombre_producto":"Tubo PVC Presión 1/2 x 6m","categoria":"Plomería","marca":"Pavco","precio_compra":"14500.00","precio_venta":"22000.00","stock_actual":40,"stock_minimo":10,"pasillo_ubicacion":"P03-B1","activo":true}',
  '{"sku":"FER-3310","nombre_producto":"Vinilo Tipo 1 Blanco Galón","categoria":"Pinturas","marca":"Pintuco","precio_compra":"62000.00","precio_venta":"89900.00","stock_actual":18,"stock_minimo":5,"pasillo_ubicacion":"P04-C3","activo":true}',
  '{"sku":"FER-5099","nombre_producto":"Tornillo Drywall 6x1 x500","categoria":"Tornillería","marca":"Celo","precio_compra":"11000.00","precio_venta":"18500.00","stock_actual":60,"stock_minimo":12,"pasillo_ubicacion":"P02-D4","activo":true}'
)

foreach ($body in $productos) {
  Invoke-RestMethod -Uri "http://localhost:8000/api/productos/" -Method Post -ContentType "application/json; charset=utf-8" -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
}
```

### 4. Filtrar por categoría
- `http://localhost:8000/api/productos/?categoria=Herramientas+El%C3%A9ctricas`
- `http://localhost:8000/api/productos/?categoria=Plomer%C3%ADa`
- `http://localhost:8000/api/productos/?categoria=Pinturas`
- `http://localhost:8000/api/productos/?categoria=Torniller%C3%ADa`

### 5. Probar persistencia (bajar y reanimar)
```bash
docker compose down
docker compose up -d
```
*(No usar `-v`, para conservar el volumen persistente `datos_mysql_ferrostock`).*

### 6. Verificar en phpMyAdmin
1. Abrir `http://localhost:8081`
2. Iniciar sesión con:
   - **Usuario**: `root`
   - **Contraseña**: `RootSuperSecret2026*`
3. Abrir la base de datos **`db_ferrostock_adso`** y seleccionar la tabla **`producto_ferreteria`** para verificar que los precios, cantidades y registros creados desde `/admin/` o `/api/productos/` persisten.
