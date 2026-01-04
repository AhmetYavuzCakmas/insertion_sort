# insertion_sort
data structure insertion sort code
Insertion Sort (Ekleme Sıralaması), diziyi kart dizer gibi sıralayan basit bir algoritmadır.

🔹 Mantığı:
Dizi iki parçaya ayrılır:

Sol taraf: sıralı

Sağ taraf: sıralanmamış

Sıralanmamış kısımdan bir eleman alınır ve soldaki uygun yerine eklenir.

🔹 Günlük hayattan örnek:
Elindeki iskambil kartlarını dizerken, yeni gelen kartı uygun yere koyman gibi.

🔹 Örnek:
Dizi: 8 3 5 2

8 → zaten sıralı

3 → 8’in önüne girer → 3 8 5 2

5 → 3 ile 8 arasına → 3 5 8 2

2 → en başa → 2 3 5 8

🔹 Özellikler:

Basit ve anlaşılır

Küçük veya kısmen sıralı dizilerde çok etkilidir

Yerinde sıralama yapar (ekstra bellek gerekmez)

🔹 Zaman karmaşıklığı:

En kötü / Ortalama: O(n²)

En iyi (zaten sıralıysa): O(n)

Kısaca: Küçük ve neredeyse sıralı diziler için ideal bir algoritmadır.
