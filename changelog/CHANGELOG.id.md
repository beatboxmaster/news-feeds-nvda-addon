# Log perubahan

## 2.1.0

### Baru

- Add-on ini diterjemahkan ke 56 bahasa lagi, sehingga orang-orang di negara yang dicakupnya dapat menggunakannya dalam bahasa mereka sendiri: Afrikaans, Albania, Amharik, Arab, Belanda, Bengali, Bokmål Norwegia, Bulgaria, Burma, Cheska, Dansk, Esti, Georgia, Hindi, Hungaria, Ibrani, Irlandia, Islandia, Italia, Jepang, Jerman, Katalan, Kazakh, Kirgiz, Korea, Kroasia, Latvi, Lituavi, Makedonia, Melayu, Mongolia, Nepali, Persia, Polski, Portugis (Brasil), Portugis (Portugal), Prancis, Rumania, Rusia, Serbia, Slovak, Sloven, Somalia, Spanyol, Suomi, Swedia, Tamil, Thai, Tionghoa (Sederhana), Tionghoa (Tradisional, Hong Kong), Tionghoa (Tradisional, Taiwan), Turki, Ukraina, Urdu, Vietnam, Yunani. Bahasa Indonesia tetap tersedia.
- Nama negara di pengaturan Negara, dan di sumber Google News setiap negara, ditampilkan dalam bahasa Anda dan diurutkan menurut abjad bahasa tersebut. Nama-nama ini berasal dari data Unicode CLDR di Windows.
- Daftar negara mengikuti aturan abjad bahasa NVDA Anda, menggunakan urutan pengurutan bawaan Windows, sehingga huruf beraksen dan huruf khusus lainnya berada di tempat yang Anda harapkan.
- Dokumentasi add-on diterjemahkan ke semua 57 bahasa.

### Untuk penerjemah

- Nama negara kini menjadi bagian dari templat terjemahan (`locale-src/nvda.pot`), bersama string antarmuka.
- `tools/locales.py init` mengetahui aturan bentuk jamak semua bahasa di atas.

## 2.0.0

- Berganti nama dari Indonesian Newspapers menjadi Umpan Berita, dengan sumber berita bawaan untuk setiap negara. Pilih negara Anda di pengaturan NVDA.
- Jika Anda menggunakan Indonesian Newspapers, hapus add-on itu setelah memasang Umpan Berita, karena keduanya menggunakan pintasan yang sama. Sumber pilihan sendiri Anda dipindahkan.
