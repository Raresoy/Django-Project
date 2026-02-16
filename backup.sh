#!/bin/bash

# sterge fisierul daca exista
if [ -f fisier.sql ]; then
    rm fisier.sql
fi

export PGPASSWORD="traistar12"

echo "Realizam procesarea tabelelor"

for t in lab1_editura lab1_carte lab1_autor lab1_categorie lab1_oferta; do
    echo "Tabelul $t"

    pg_dump \
        --column-inserts \
        --data-only \
        --inserts \
        -h localhost \
        -U rares \
        -p 5432 \
        -d lab_django_db \
        -t "$t" >> fisier.sql
done

unset PGPASSWORD

