def add_movie(movies):
    title = input("Введите название фильма: ").strip()
    if not title:
        print("Ошибка: название фильма не должно быть пустым.")
        return

    genre = input("Введите жанр фильма: ").strip()

    try:
        duration = int(input("Введите продолжительность (в минутах): "))
        if duration <= 0:
            print("Ошибка: продолжительность должна быть положительным числом.")
            return
    except ValueError:
        print("Ошибка: введите целое число для продолжительности.")
        return

    new_id = movies[-1]["id"] + 1 if movies else 1
    movie = {
        "id": new_id,
        "title": title,
        "genre": genre,
        "duration": duration
    }
    movies.append(movie)
    print(f"Фильм '{title}' успешно добавлен!")

def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return
    print("\n--- Список фильмов ---")
    for m in movies:
        print(f"ID: {m['id']} | Название: {m['title']} | Жанр: {m['genre']} | Длительность: {m['duration']} мин.")

def delete_movie(movies):
    show_movies(movies)
    if not movies:
        return
    try:
        movie_id = int(input("Введите ID фильма для удаления: "))
    except ValueError:
        print("Ошибка: ID должен быть числом.")
        return

    for m in movies:
        if m["id"] == movie_id:
            movies.remove(m)
            print(f"Фильм с ID {movie_id} удален.")
            return
    print("Ошибка: фильм с таким ID не найден.")
