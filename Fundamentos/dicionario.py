filmInception = {
    "title": "Inception",
    "year": 2010,
    "director": "Christopher Nolan",
    "imdbRating": 8.8,
    "genre": ["Action", "Adventure", "Sci-Fi"]
}

print(filmInception["title"])
print(filmInception.get("year"))

#chaves
print(filmInception.keys())

#valores
print(filmInception.values())

#chaves e valores
print(filmInception.items())

#adicionar chave e valor
filmInception["duration"] = 148

#atualizar valor
filmInception.update({"imdbRating": 9.0})
print(filmInception)

#remover item
filmInception.pop("duration")
print(filmInception)

#dicionarios aninhados
filmsLista = [
    {
        "title": "Inception",
        "year": 2010,
        "director": "Christopher Nolan",
        "imdbRating": 8.8,
        "genre": ["Action", "Adventure", "Sci-Fi"]
    },
    {
        "title": "The Dark Knight",
        "year": 2008,
        "director": "Christopher Nolan",
        "imdbRating": 9.0,
        "genre": ["Action", "Crime", "Drama"]
    },
    {
        "title": "Interstellar",
        "year": 2014,
        "director": "Christopher Nolan",
        "imdbRating": 8.6,
        "genre": ["Adventure", "Drama", "Sci-Fi"]
    }
]
print(filmsLista[1]["title"])

#deletar filme do dicionario
del filmsLista[2]
print(filmsLista)