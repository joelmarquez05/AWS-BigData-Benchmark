from pyspark import SparkContext, SparkConf
import io, csv

def parse_line(linea):
    """
    Durante la ejecucion tuvimos un problema con "John 'JR', Ross" con un l.split(','), que
    no lo separaba bien por la coma que tenia. Con StringIO de Python lo pudimos arreglar.
    """
    fichero = csv.reader(io.StringIO(linea), delimiter=",", quotechar='"')
    p = next(fichero)

    # ((actorID, directorID), (actorName, directorName, 1, r, r, r))
    return ((p[1], p[3]) , (p[2], p[4], 1, float(p[5]), float(p[5]), float(p[5])))

if __name__ == "__main__":

    ruta_csv = "infoActors.csv"
    sc = SparkContext(conf=SparkConf().setAppName("ActorDirModificado"))
    rdd = sc.textFile(ruta_csv)
    cabecera = rdd.first()
    datos = rdd.filter(lambda fila: fila != cabecera) # quitar cabecera

    resultado = (
        datos
        .map(parse_line)
        .reduceByKey(lambda a, b: (
            a[0], a[1],
            a[2] + b[2],           
            a[3] + b[3],           
            min(a[4], b[4]),       # rating mínimo
            max(a[5], b[5])        # rating máximo
        ))
        .filter(lambda entrada: entrada[1][2] >= 2)  # parejas actor/director con +2 películas
        .map(lambda entrada: (
            entrada[1][0], # accedemos a p[2]
            entrada[1][1], # accedemos a p[4]
            entrada[1][2],
            entrada[1][3] / entrada[1][2], # rating promedio
            entrada[1][4],
            entrada[1][5]
        ))
    )

    top20 = resultado.takeOrdered(20, key=lambda t: -t[2])
    for reg in top20:
        print(reg)
    sc.stop()