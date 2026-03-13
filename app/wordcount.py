from pyspark.sql import SparkSession
import re
import unicodedata

spark = SparkSession.builder \
    .appName("WordCountSpark") \
    .getOrCreate()

sc = spark.sparkContext

# Lista simple de stopwords en español
stopwords = {
    "de", "la", "que", "el", "en", "y", "a", "los", "del", "se", "las",
    "por", "un", "para", "con", "no", "una", "su", "al", "lo", "como",
    "más", "mas", "pero", "sus", "le", "ya", "o", "este", "sí", "si",
    "porque", "esta", "entre", "cuando", "muy", "sin", "sobre", "también",
    "me", "hasta", "hay", "donde", "quien", "desde", "todo", "nos", "durante",
    "todos", "uno", "les", "ni", "contra", "otros", "ese", "eso", "ante",
    "ellos", "e", "esto", "mí", "mi", "antes", "algunos", "qué", "unos",
    "yo", "otro", "otras", "otra"
}

def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto

text_files = sc.textFile("/data/*.txt")

words = text_files \
    .flatMap(lambda line: re.split(r"[^a-zA-ZáéíóúÁÉÍÓÚñÑüÜ]+", normalizar(line))) \
    .filter(lambda w: w != "") \
    .filter(lambda w: len(w) > 1) \
    .filter(lambda w: w not in stopwords)

counts = words.map(lambda word: (word, 1)) \
              .reduceByKey(lambda a, b: a + b)

top20 = counts.sortBy(lambda x: x[1], ascending=False).take(20)

print("\nTOP 20 PALABRAS MÁS FRECUENTES (SIN STOPWORDS)\n")
for word, count in top20:
    print(f"{word} : {count}")

counts.saveAsTextFile("/output/wordcount_result_clean")

spark.stop()