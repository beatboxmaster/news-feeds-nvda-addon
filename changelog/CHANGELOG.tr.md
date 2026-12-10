# Değişiklik günlüğü

## 2.1.0

### Yenilikler

- Eklenti, kapsadığı ülkelerdeki insanlar kendi dillerinde kullanabilsin diye 56 dile daha çevrildi: Afrikaanca, Almanca, Amharca, Arapça, Arnavutça, Bengalce, Birman dili, Bulgarca, Çekçe, Çince (Basitleştirilmiş), Çince (Geleneksel, Hong Kong), Çince (Geleneksel, Tayvan), Danca, Estonca, Farsça, Felemenkçe, Fince, Fransızca, Gürcüce, Hırvatça, Hintçe, İbranice, İrlandaca, İspanyolca, İsveççe, İtalyanca, İzlandaca, Japonca, Katalanca, Kazakça, Kırgızca, Korece, Lehçe, Letonca, Litvanca, Macarca, Makedonca, Malayca, Moğolca, Nepalce, Norveççe Bokmål, Portekizce (Brezilya), Portekizce (Portekiz), Rumence, Rusça, Sırpça, Slovakça, Slovence, Somalice, Tamilce, Tayca, Türkçe, Ukraynaca, Urduca, Vietnamca, Yunanca. Endonezce kullanılmaya devam ediyor.
- Ülke ayarındaki ve her ülkenin Google News kaynağındaki ülke adları sizin dilinizde gösterilir ve o dile göre alfabetik sıralanır. Adlar, Windows'taki Unicode CLDR verilerinden gelir.
- Ülke listesi, Windows'a yerleşik sıralama düzenini kullanarak NVDA dilinizin alfabe kurallarına uyar; böylece aksanlı ve diğer özel harfler beklediğiniz yerde bulunur.
- Eklentinin belgeleri 57 dilin tamamına çevrildi.

### Çevirmenler için

- Ülke adları artık arayüz metinleriyle birlikte çeviri şablonunun (`locale-src/nvda.pot`) bir parçasıdır.
- `tools/locales.py init` yukarıdaki tüm dillerin çoğul kurallarını bilir.

## 2.0.0

- Adı Indonesian Newspapers'tan Haber Akışları olarak değiştirildi; her ülke için yerleşik haber kaynakları eklendi. Ülkenizi NVDA ayarlarından seçin.
- Indonesian Newspapers'ı kullandıysanız, Haber Akışları'nı kurduktan sonra kaldırın; çünkü ikisi aynı kısayolu kullanır. Özel kaynaklarınız aktarılır.
