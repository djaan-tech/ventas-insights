# Del modelo dimensional a los experimentos

[Volver a los resultados](README.md)

## Ventas

![Modelo de ventas de Power BI con tablas de ventas, oportunidades, retención y dimensiones asociadas](https://res.cloudinary.com/gljko2zb/image/upload/v1798113524/tech/ventas-insights/modelo-ventas.png)

El modelo distingue las operaciones cerradas, las oportunidades comerciales y las observaciones periódicas de clientes. Así se puede estudiar la probabilidad de cierre de una oportunidad sin sumar su importe al de las ventas realizadas.

| Tabla de hechos | Qué representa | Pregunta |
| --- | --- | --- |
| `FactVentas` | Importe, coste, descuento y unidades de la operación. | ¿Qué parte del importe bruto procede de las bicicletas? |
| `FactOportunidad` | Oportunidad y probabilidad de éxito. | ¿Qué volumen de negocio se espera si se pondera cada oportunidad? |
| `FactRetencion` | Situación del cliente en un periodo. | ¿Cuánto tiempo ha pasado desde la última compra? |

Para obtener el [agregado de ventas](ventas.csv) se relacionaron las 10.000 filas de `FactVentas` con los 3.000 productos de `DimProducto` mediante `ProductoKey`. Los importes se agruparon por `CategoriaProducto`. Las dos medidas siguientes resumen el cálculo del informe en DAX.

```dax
Ventas Totales = SUM(FactVentas[ImporteVentaBruta])
```

```dax
Margen % =
    DIVIDE(
        [Ventas Totales] - SUM(FactVentas[CosteTotalProducto]),
        [Ventas Totales],
        0
    )
```

Calcular primero los totales evita dar el mismo peso a una categoría que factura 257.451 € y a otra que factura más de 1,9 millones.

## Logística

![Relaciones de envíos, costes e inventario con las dimensiones de logística en Power BI](https://res.cloudinary.com/gljko2zb/image/upload/v1798113529/tech/ventas-insights/modelo-logistica.png)

| Tabla de hechos | Medidas | Precaución al agregar |
| --- | --- | --- |
| `Fact_Envios` | Envíos, días de entrega y daños. | Verificar que cada fila represente un envío. |
| `Fact_Costos` | Coste de transporte y kilómetros. | Dividir el coste total entre la distancia total para calcular el coste por kilómetro. |
| `Fact_Inventario` | Existencias disponibles y nivel de servicio. | Comparar cortes temporales equivalentes. |

El [recuento de envíos](envios.csv) agrupa las filas de `Fact_Envios` por `Estado_Pedido`. En el panel general, sin filtro de estado, el cálculo de la proporción de entregas equivale a esta medida.

```dax
Proporción entregada =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Envios), Fact_Envios[Estado_Pedido] = "Entregado"),
        COUNTROWS(Fact_Envios),
        0
    )
```

## Minería de datos para marketing

En la recuperación individual de Adventure Works utilicé el complemento **SQL Server Data Mining para Excel**. El departamento de marketing quería personalizar las campañas y decidir cuándo ofrecer un regalo. Preparé cuatro conjuntos de datos, uno por técnica.

| Técnica | Unidad de análisis | Preparación |
| --- | --- | --- |
| Árboles de decisión | Respuesta a una campaña | Crucé las respuestas con la ficha del cliente y la oferta de cada campaña. |
| Segmentación | Cliente | Resumí el número de compras, el gasto total y el importe medio por compra. |
| Reglas de asociación | Cesta | Agrupé los códigos de producto por identificador de transacción. |
| Series temporales | Día | Separé los ingresos diarios del número de transacciones. |

### ¿Cuándo conviene ofrecer un regalo?

En seis iteraciones del árbol estudié el perfil del cliente, el canal, la ciudad, los incentivos y el tiempo de respuesta. En una de ellas invertí la pregunta y usé la compra y la oferta para identificar ciudades con compradores.

En la hoja «Arbol», la variable TieneRegalo marca las ofertas que incluyen un kit de mantenimiento, un accesorio gratuito o el envío gratis.

Al contar las 1.000 respuestas de la hoja, hubo 75 compras entre las 300 ofertas con regalo (25 %) y 195 entre las 700 sin regalo (27,86 %). El informe de la recuperación recoge otros porcentajes en el análisis del árbol. La diferencia queda pendiente de aclarar.

#### Resultados recogidos en el informe del árbol

| Grupo analizado | Porcentaje de compra observado |
| --- | ---: |
| Ofertas con regalo | 25,34 % |
| Ofertas sin regalo | 42,85 % |
| Con regalo y sin descuento, para clientes de ingresos medios o altos fuera del segmento High-Value | 78–84 % |

El último intervalo corresponde a ramas concretas del árbol. Para saber si el regalo mejora la conversión habría que comparar ofertas con y sin regalo dentro del mismo perfil. En las campañas de eventos, las respuestas de los primeros siete días concentraron una mayor probabilidad de compra.

### ¿A quién dirigir la oferta?

La primera segmentación distinguió a los clientes de mayor gasto de los que compraban a menudo por importes pequeños. Al incorporar edad e ingresos, destacó un grupo de clientes de **25 a 35 años con ingresos medios** y gasto elevado. La propuesta fue adaptar las recompensas al comportamiento de compra.

### ¿Qué productos ofrecer juntos?

BK-005 fue el artículo más frecuente. El análisis de cestas exploró la combinación de BK-010, ACC-015 y BK-005. A partir de las asociaciones entre bicicletas y complementos propuse probar un «Pack Aventura» y sugerir accesorios en el carrito. Su impacto en las ventas quedó pendiente de validación.

### ¿Cuánto se facturará y cuántos pedidos habrá que preparar?

La previsión de ingresos apuntaba a una subida durante la semana siguiente al cierre de los datos. Para el almacén, la serie de transacciones anticipaba un pico de cuatro operaciones diarias entre viernes y sábado. La propuesta fue reforzar el turno del viernes por la tarde.

Fuente del análisis de marketing · *Recuperación de minería de datos*, 29 de enero de 2026, páginas 3–26.
