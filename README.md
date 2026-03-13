# Practica WordCount con Apache Spark

Práctica del **Máster Universitario en Análisis de Datos Masivos (Big Data)**  
Universidad Europea de Madrid  
Curso 2025–2026  

Autor: **Gianfranco Tomaino**  
Profesor: **Rafael Valenzuela Moraleda**

---

# Descripción

Este repositorio contiene la implementación del algoritmo **WordCount** utilizando **Apache Spark** y **PySpark**.

El objetivo de la práctica es ilustrar el funcionamiento del procesamiento distribuido mediante Spark, incluyendo:

- lectura de múltiples archivos de texto
- preprocesamiento del contenido textual
- conteo distribuido de palabras
- identificación de las palabras más frecuentes
- almacenamiento de resultados en un sistema de archivos distribuido

El programa procesa simultáneamente dos archivos de texto:

- `books.txt`
- `quijote-1.txt`

Ambos se integran en un único flujo de procesamiento mediante Apache Spark.

---

# Estructura del proyecto


spark_wordcount
│
├─ docker-compose.yml
│
├─ app
│ └─ wordcount.py
│
├─ data
│ ├─ books.txt
│ └─ quijote-1.txt
│
└─ output
    └─ resultados generados por Spark


Descripción de los directorios:

- **app/**  
  Contiene el script `wordcount.py` que implementa el algoritmo WordCount.

- **data/**  
  Archivos de texto utilizados como entrada.

- **output/**  
  Directorio donde Spark almacena los resultados del procesamiento.

---

# Tecnologías utilizadas

- Apache Spark **3.5.7**
- Python **3.10**
- OpenJDK **11**
- Docker
- Docker Compose
- PySpark

---

# Ejecución del proyecto

## 1. Clonar el repositorio

```bash
git clone https://github.com/usuario/spark-wordcount.git
cd spark-wordcount

## 2. Iniciar el entorno Docker

docker compose up -d

Verificar que el contenedor está en ejecución:
docker ps

Debe aparecer:
spark_wordcount

## 3. Acceder al contenedor

docker exec -it spark_wordcount bash

## 4. Ejecutar el programa

spark-submit /app/wordcount.py

Durante la ejecución Spark:

lee los archivos de /data
divide los datos en particiones
ejecuta transformaciones distribuidas
calcula las frecuencias de palabras

# Resultados

El programa muestra en consola las 20 palabras más frecuentes del corpus.

Ejemplo de salida:

TOP 20 PALABRAS MÁS FRECUENTES (SIN STOPWORDS)

don : 2652
quijote : 2180
sancho : 2148
es : 2142
dijo : 1808
tan : 1243
...

Archivos de salida

Los resultados completos se almacenan en:
/output/wordcount_result_clean

Spark genera múltiples archivos:

part-00000
part-00001
part-00002
_SUCCESS

Cada archivo part-* contiene una parte del resultado final.

# Pipeline del algoritmo

El pipeline de procesamiento implementado es el siguiente:
textFile → flatMap → filter → map → reduceByKey → sortBy → Top-20
                                     ↓
                                saveAsTextFile
                                
# Conceptos de Spark utilizados

La práctica permite observar varios elementos clave del modelo de ejecución de Apache Spark:

RDD (Resilient Distributed Datasets)
Transformaciones vs acciones
Particiones
Stages
Shuffle
DAG (Directed Acyclic Graph)

# Referencias

Apache Spark Documentation
https://spark.apache.org/docs/latest/

Dean, J., & Ghemawat, S. (2008).
MapReduce: Simplified data processing on large clusters.

Karau, H. et al.
Learning Spark.

## Licencia

Repositorio creado con fines académicos como parte del Máster en Big Data de la Universidad Europea de Madrid.