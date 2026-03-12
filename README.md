# Opinion Analyzer

Opinion Analyzer, çeşitli sosyal medya platformlarındaki (Twitter, YouTube, Instagram, Twitch, Kick) yorumları çekerek bu yorumlar üzerinde duygu analizi (sentiment analysis) yapan bir masaüstü uygulamasıdır.

## Projenin Amacı

Bu proje, belirtilen bir sosyal medya içeriği (tweet, video, post vb.) altındaki yorumları toplayarak, bu yorumların arkasındaki duyguları (nefret, mutluluk, üzüntü, öfke vb.) analiz eder. Analiz sonuçlarını bir grafik üzerinde görselleştirerek içeriğe yönelik genel kullanıcı tepkisini özetler.

## Özellikler

- **Çoklu Platform Desteği:** Twitter(X), YouTube, Instagram, Twitch ve Kick platformlarından yorum çekme.
- **Duygu Analizi:** Yorumları 13 farklı duygu kategorisine göre sınıflandırma.
- **Görselleştirme:** Analiz sonuçlarını ve duygu dağılımını sütun grafiği ile gösterme.
- **Model Başarısı:** Kullanılan yapay zeka modelinin doğruluk oranını gösterme.
- **Kullanıcı Dostu Arayüz:** CustomTkinter ile oluşturulmuş modern ve basit bir arayüz.

## Kullanılan Teknolojiler

- **Programlama Dili:** Python
- **Arayüz (GUI):** CustomTkinter, PIL (Pillow)
- **Veri İşleme:** Pandas, NumPy
- **Yapay Zeka (AI):** Scikit-learn, NLTK
- **Veri Görselleştirme:** Matplotlib
- **Çeviri:** Deep-Translator

---

## Kurulum

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

### 1. Projeyi Klonlama

```bash
git clone https://github.com/kullanici-adiniz/opinion-analyzer.git
cd opinion-analyzer
```

### 2. Sanal Ortam (Virtual Environment) Oluşturma

Proje bağımlılıklarını sisteminizdeki diğer Python paketlerinden izole etmek için bir sanal ortam oluşturmanız önerilir.

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Bağımlılıkları Yükleme

Projenin ihtiyaç duyduğu kütüphaneleri `requirements.txt` dosyası aracılığıyla yükleyin.

```bash
pip install -r requirements.txt
```

### 4. NLTK Veri İndirme

Yapay zeka modelinin metinleri işleyebilmesi için NLTK kütüphanesinin `stopwords` verisini indirmeniz gerekmektedir. Python yorumlayıcısını açın ve aşağıdaki komutları çalıştırın:

```python
import nltk
nltk.download("stopwords")
```

## Kullanım

1.  Tüm kurulum adımları tamamlandıktan sonra, uygulamayı başlatmak için aşağıdaki komutu çalıştırın:

    ```bash
    python arayuz.py
    ```

2.  Uygulama açıldığında, üst menüden analiz yapmak istediğiniz sosyal medya platformunu seçin.
3.  İlgili platformun sayfasına geldiğinizde, yorumlarını çekmek istediğiniz içeriğin linkini girin.
4.  **"Yorum Çek"** butonuna basarak yorumların toplanmasını sağlayın.
5.  Yorumlar çekildikten sonra, **"Analizi Başlat"** butonuna basarak duygu analizi modelini çalıştırın. Bu işlem yorum sayısına bağlı olarak zaman alabilir.
6.  Analiz tamamlandığında, **"Grafik Oluştur"** butonuna basarak sonuçların görselleştirilmiş halini görebilirsiniz.

---

## ⚠️ ÖNEMLİ GÜVENLİK UYARISI ⚠️

Bu projenin mevcut sürümü, **Twitter ve Instagram** platformlarından veri çekebilmek için kullanıcıdan **doğrudan şifre talep etmektedir.**

**Bu son derece güvensiz bir yöntemdir ve kesinlikle önerilmez!**

- **Şifrenizi Asla Paylaşmayın:** Kendi güvenliğiniz için veya test amacıyla dahi olsa, bu alanlara gerçek sosyal medya şifrelerinizi girmeyin.
- **Geliştiriciler İçin:** Eğer bu projeyi geliştirmek veya çatallamak (fork) isterseniz, ilk yapmanız gereken bu kimlik doğrulama yöntemini platformların sağladığı **resmi API'ler ve OAuth 2.0 gibi güvenli standartlarla** değiştirmek olmalıdır.

Mevcut haliyle proje, bir "kavram kanıtlama" (proof-of-concept) çalışması olarak görülmelidir.

## Lisans

Bu proje, GNU General Public License v3.0 ile lisanslanmıştır. Daha fazla bilgi için `LICENSE` dosyasını inceleyebilirsiniz.