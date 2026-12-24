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

## Minería de datos

El análisis posterior en KNIME exploró cuatro preguntas. El objetivo fue comparar métodos sobre el caso académico.

| Método | Variables del ejercicio | Lectura |
| --- | --- | --- |
| Árbol de decisión | Condición meteorológica, modalidad y tipo de ruta. | Se probaron tres conjuntos de variables, añadiendo primero la modalidad y después la ruta para clasificar retrasos. |
| Series temporales | Costes, existencias y pedidos por periodo. | Las previsiones a corto plazo presentaron poca variación en las series simuladas. |
| K-means | Tiempo y coste de transporte. | La visualización distinguió tres grupos de rutas con perfiles de coste y duración distintos. |
| Reglas de asociación | Modalidad, embalaje y daños. | Se exploró la coincidencia entre transporte marítimo, palés y daños en los envíos. |

Una asociación entre embalaje y daños podría depender de la ruta o del tipo de producto. Antes de proponer un cambio operativo habría que comparar envíos equivalentes y validar los patrones con datos independientes.
