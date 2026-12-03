# SmartCV

SmartCV, bir özgeçmişteki terimleri iş ilanındaki terimlerle karşılaştırır. Başvuru öncesinde özgeçmişte hangi becerilerin açıkça geçtiğini ve hangi ilan terimlerinin karşılıksız kaldığını görmeyi kolaylaştırır.

## Neler yapabilirsin?

- Özgeçmiş metnini yapıştırabilir veya metin içeren bir PDF yükleyebilirsin.
- Bir iş ilanını girerek eşleşme puanını ve eşleşen ya da eksik kalan terimleri görebilirsin.
- Sonuçtaki önerileri kullanarak özgeçmişinde gözden geçireceğin noktaları belirleyebilirsin.

## Nasıl çalışır?

FastAPI metni alır ve PDF yüklemelerinde pypdf ile metin çıkarır. Puan, TF-IDF ve kosinüs benzerliğiyle hesaplanır. İngilizce ve Türkçe metinler desteklenir. Taranmış PDF’ler için ayrı OCR gerekir. Puan, metinlerin sözcük düzeyindeki örtüşmesini gösterir.

Kurulum ve test adımları için [README](README.md) dosyasına bak.
