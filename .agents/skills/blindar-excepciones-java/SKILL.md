---
name: blindar-excepciones-java
description: Aplica manejo seguro de excepciones en Java usando try-catch-finally, excepciones específicas y try-with-resources.
---

# Blindar Excepciones en Java

Al editar o crear archivos `.java`, cumple estrictamente estas reglas:

1. **Excepciones específicas:** Captura siempre tipos concretos (`NumberFormatException`, `ArithmeticException`, `IllegalArgumentException`, `IOException`). Nunca captures `Throwable` ni `Error`.
2. **Prohibido silenciar errores:** Nunca dejes un bloque `catch (...) {}` vacío; registra el error o relanza una excepción descriptiva.
3. **Bloque `finally`:** Úsalo cuando debas garantizar limpieza o trazabilidad de ejecución.
4. **Cierre automático:** Usa siempre `try-with-resources` para clases que implementen `AutoCloseable` (como `RecursoReporte`).
