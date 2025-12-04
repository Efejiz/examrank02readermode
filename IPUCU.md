# 42 Exam Rank 02 - HIZLI EZBER & İPUCU KAĞIDI

Bu sınavda başarılı olmak için yüzlerce satır kod ezberlemene gerek yok. Sadece **5 Temel Kalıbı** bilmen soruların %80'ini çözmeni sağlar.

## 1. KALIP: "Lookup Table" (Tablo) Taktigi (EN ÖNEMLİSİ)
**Hangi Sorular:** `inter`, `union`, `wdmatch`
**Mantık:** İki string karşılaştırırken iç içe döngü kurmak zordur ve hata yaptırır. Bunun yerine ASCII karakterleri için 256'lık bir dizi oluştururuz.

*   **Taktik:** `int tab[256] = {0};
*   **Örnek (inter):**
    1.  Birinci stringi gez: `tab[(int)str1[i]] = 1;` (Gördüm diye işaretle)
    2.  İkinci stringi gez: `if (tab[(int)str2[i]] == 1)` { Yazdır; `tab[(int)str2[i]] = 2;` (Tekrar yazdırmamak için 2 yap) }

## 2. KALIP: String Gezme & Yazdırma (Basit)
**Hangi Sorular:** `ft_strlen`, `first_word`, `last_word`, `ulstr`, `rot_13`
**Mantık:** String üzerinde `while(str[i])` ile gezersin.
*   **first_word:** Boşlukları geç (`while(str[i] == ' ' || str[i] == '\t') i++;`). Sonra boşluk olmayanı yazdır.
*   **ulstr:** Harf büyükse (`>= 'A' && <= 'Z'`) 32 ekle, küçükse 32 çıkar. (`c += 32;`)
*   **rot_13:** Harf sınırını aşarsa başa dön. Basit hali:
    *   Harf küçükse: `if ((c >= 'a' && c <= 'm')) c += 13; else if ((c >= 'n' && c <= 'z')) c -= 13;`
    *   Aynısını büyük harf için de yap.

## 3. KALIP: Sayı Çevirme (Matematik)
**Hangi Sorular:** `ft_atoi`, `fizzbuzz`
**Mantık:** String'den sayıya geçerken o meşhur formülü kullan.
*   **ft_atoi Formülü:** `res = res * 10 + (str[i] - '0');`
*   **Püf Nokta:** Önce boşlukları geç (`while(*str == ' ')`), sonra işareti (`-` veya `+`) kontrol et (`sign = -1`), sonra rakamları döngüye al.

## 4. KALIP: Bit İşlemleri (Korkutucu ama Çok Kısa)
**Hangi Sorular:** `print_bits`, `reverse_bits`, `swap_bits`
**Mantık:** 8 bitlik bir `unsigned char` ile oynuyoruz.
*   **print_bits (Recursive):** En basiti recursive (kendini çağıran) fonksiyondur. Sayıyı her adımda 2'ye bölüp yazdırır. Ama sınavda genellikle döngü istenir:
    *   `for (int i = 7; i >= 0; i--) write(1, (octet >> i) & 1 ? "1" : "0", 1);`
    *   Mantık: Sayıyı `i` kadar sağa kaydır (`>>`), son biti `1` mi diye bak (`& 1`).

## 5. KALIP: Linked List (Bağlı Liste)
**Hangi Sorular:** `ft_list_size`, `ft_list_foreach`
**Mantık:** Pointer kaybetmemeye dikkat et.
*   **ft_list_size:**
    ```c
    int count = 0;
    while (begin_list) {
        begin_list = begin_list->next;
        count++;
    }
    return count;
    ```
*   **Unutma:** Listelerde `head = head->next` yapmadan önce işlem yap.

---
**SINAV TAKTİĞİ:**
1.  Klasöre girince önce `subject.en.txt` oku.
2.  **Dosya ismini ve Fonksiyon ismini** 3 kere kontrol et. Yanlış isim = 0 Puan.
3.  `main` fonksiyonu isteniyor mu? (`Program` yazıyorsa evet, `Function` yazıyorsa hayır).
4.  Sadece `write`, `malloc`, `free` kullanabilirsin (soruya göre değişir). `printf` yasak!
