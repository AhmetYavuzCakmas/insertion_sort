def insertion_sort(dizi):
    for i in range(1,len(dizi)):
        key = dizi[i]
        j = i-1
        while j >= 0 and key < dizi[j]:
            dizi[j+1] = dizi[j]
            j -= 1
        dizi[j +1] = key

#siralanacak diziyi tanimlayalim
dizi = [5,2,4,3,1]

# insertion sort'u cagirarak diziyi siralayalim
insertion_sort(dizi)

#siralanmis diziyi ekrana yazdiralim
print("Siralanmis dizi: ",dizi)