import pyspark
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, desc, avg, min, max, count

sesionSpark = SparkSession.builder.appName("ActorDirector").getOrCreate()

datos = sesionSpark.read.load("infoActors.csv", format="csv", sep=",",
inferSchema="true", header="true")

# datos por actor y director
estadisticas = datos.groupBy("actorName", "actor", "directorName", "director") \
.agg(count(col("tconst")).alias("totalPeliculas"),
     avg("averageRating").alias("promedioCalificacion"),
     min("averageRating").alias("calificacionMinima"),
     max("averageRating").alias("calificacionMaxima"))

# quitamos columnas que no usaremos
columnas = ("actor", "director")
estadisticas = estadisticas.drop(*columnas)

estadisticas = estadisticas.orderBy(col("totalPeliculas").desc())
filas = estadisticas.take(20)
for fila in filas:
    actor_name = fila.actorName
    director_name = fila.directorName
    total_peliculas = fila.totalPeliculas
    promedio_calificacion = fila.promedioCalificacion
    calificacion_minima = fila.calificacionMinima
    calificacion_maxima = fila.calificacionMaxima

    print(f"('{actor_name}', '{director_name}', {total_peliculas}, {promedio_calificacion}, {calificacion_minima:.1f}, {calificacion_maxima:.1f})")