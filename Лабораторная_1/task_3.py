# TODO Найдите количество книг, которое можно разместить на дискете
disk_size_mb = 1.44
disk_size_bytes = disk_size_mb * 1024 * 1024
pages = 100
lines_per_page = 50
chars_per_line = 25
bytes_per_char = 4
bytes_per_book = pages * lines_per_page * chars_per_line * bytes_per_char
books_count = int(disk_size_bytes // bytes_per_book)

print("Количество книг, помещающихся на дискету:", books_count)

