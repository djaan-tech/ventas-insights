# Ventas Insights

**[Ver la presentación de Ventas Insights con los paneles de Power BI y las tablas ↗](https://djaan-ventas-insights.vercel.app/)**

**Inteligencia de negocio y minería de datos · Excel · VBA · SQL Server Analysis Services · Power BI · DAX · SQL Server Data Mining para Excel**

El proyecto combina el análisis en equipo de ventas y logística con un estudio individual de marketing para Adventure Works. Dos modelos permiten estudiar los ingresos por categoría de producto y la distribución de los envíos por estado. Las cifras proceden de datos sintéticos preparados para la práctica.

## Problema

Las ventas, las oportunidades y el inventario se registran a distinta escala. Una venta es una operación, mientras que las existencias describen un momento concreto. Sumar las existencias de varios días como si fueran ventas inflaría el total. La primera decisión fue separar cada proceso y especificar qué mide cada indicador.

## Solución

| Fase | Trabajo realizado | Ejemplo |
| --- | --- | --- |
| Requisitos | Separar las preguntas de negocio de los criterios de comparación. | Importe vendido por temporada, categoría y tipo de cliente. |
| Modelado | Diseñar hechos, dimensiones y cubos OLAP para las dos áreas. | Separar movimientos de envío de observaciones de inventario. |
| Preparación | Generar datos sintéticos para Power BI con VBA en ventas y Google Colab en logística. | Seleccionar claves de producto existentes para cada línea de venta. |
| Visualización | Crear medidas DAX y diez páginas de informe por área. | Comparar el margen bruto con el peso de cada categoría. |
| Minería | Preparar datos de campañas, clientes, cestas y series diarias en Excel. | Comparar la conversión de ofertas con y sin regalo por perfil de cliente. |

El [detalle del modelo y los experimentos](modelo.md) recoge los esquemas de relaciones, las medidas y las limitaciones de cada análisis.

## Resultados

### Ventas

![Panel de ventas de Power BI con margen, importe bruto, distribución por categoría y filtros de temporada](https://res.cloudinary.com/gljko2zb/image/upload/v1798116738/tech/ventas-insights/panel-ventas.png)

Las 10.000 filas de ventas suman **5.339.040,17 €** de importe bruto. Las bicicletas y los componentes concentran el **65,91 %** de ese importe.

| Categoría | Ventas brutas | Peso en el total |
| --- | ---: | ---: |
| Bicicleta | 1.929.081,94 € | 36,13 % |
| Componente | 1.589.854,69 € | 29,78 % |
| Accesorio | 1.041.876,28 € | 19,51 % |
| Ropa | 520.775,87 € | 9,75 % |
| Herramienta | 257.451,39 € | 4,82 % |

El margen del panel es del **41,80 %**. La medida descuenta el coste de producto de la venta bruta. Deja fuera 163.536,96 € de descuentos registrados por separado. Esta diferencia importa cuando se compara la rentabilidad de una campaña con la del resto del catálogo.

### Logística

![Panel de logística de Power BI con entregas mensuales y reparto por estado del pedido](https://res.cloudinary.com/gljko2zb/image/upload/v1798116738/tech/ventas-insights/panel-logistica.png)

| Estado | Envíos | Porcentaje |
| --- | ---: | ---: |
| Entregado | 8.513 | 85,13 % |
| Retrasado | 982 | 9,82 % |
| Devuelto | 505 | 5,05 % |
| **Total** | **10.000** | **100 %** |

La tarjeta «Entregas a tiempo» cuenta registros con estado `Entregado`. Para medir puntualidad de forma independiente habría que comparar las fechas prometidas con las reales. El porcentaje de la tabla describe el estado registrado.

### Marketing y minería de datos

La recuperación individual estudia cómo personalizar campañas, combinar productos y prever la demanda. En la hoja «Arbol», la variable TieneRegalo marca las ofertas que incluyen un kit de mantenimiento, un accesorio gratuito o el envío gratis. Al contar las 1.000 respuestas de la hoja, hubo 75 compras entre las 300 ofertas con regalo (25 %) y 195 entre las 700 sin regalo (27,86 %). El informe de la recuperación recoge otros porcentajes en el análisis del árbol. La diferencia queda pendiente de aclarar.

[Consultar los cuatro análisis de marketing](modelo.md#minería-de-datos-para-marketing)

## Reproducir los indicadores

Los dos CSV contienen los agregados de las hojas del ejercicio. Se pueden consultar en [ventas por categoría](ventas.csv) y [envíos por estado](envios.csv). El resumen de envíos agrupa los 10.000 registros originales de Fact_Envios en tres filas, una por estado. Permite comprobar el reparto global. Para estudiar rutas o tiempos de entrega se necesitan los registros individuales.

El script `indicadores.py` se añadió al preparar el portfolio, después del trabajo académico. Utiliza la biblioteca estándar de Python 3 y calcula los porcentajes a partir de los importes y recuentos, antes de redondear.

```sh
python indicadores.py
```

La salida debe reproducir el margen del 41,80 % y la proporción de envíos entregados del 85,13 %. Las capturas son estáticas. El repositorio permite comprobar las cifras agregadas sin descargar libros con macros, archivos PBIX ni datos por cliente.
