# Arazi Ustası

Tarayıcıda çalışan, Three.js tabanlı Türkçe arazi sürüş oyunu.

## Oyna ve telefona yükle

Oyunu `https://smert92.github.io/Offroadgame/` adresinden açın. GitHub Pages dağıtımının tamamlanması için değişikliklerin `main` dalına alınmış olması gerekir.

- **Android:** Chrome menüsünden **Uygulamayı yükle** veya **Ana ekrana ekle** seçeneğine dokunun.
- **iPhone:** Safari'de Paylaş düğmesine, ardından **Ana Ekrana Ekle** seçeneğine dokunun.

Yükleme için HTTPS gerekir. Oyun ve CDN kütüphaneleri ilk çevrimiçi açılışta önbelleğe alınır; çevrimdışı oynama bu ilk yüklemeden sonra kullanılabilir. Çok oyunculu mod internet bağlantısı gerektirir. Bu, mağazadan yüklenen bir APK değildir.

## Kontroller

Telefonda ekrandaki düğmeleri kullanın. Bilgisayarda WASD veya ok tuşlarıyla sürün; boşluk el frenidir, `C` kamerayı değiştirir. Diğer ayarlar oyun içindeki **Ayarlar** bölümündedir.

## Teknik notlar

Oyun Three.js r128 ile WebGL kullanır. Karlı, kumlu ve ormanlık haritaların ışık, zemin dokusu ve parçacık efektleri farklıdır. **Yüksek** grafik ayarı gerçek zamanlı araç gölgelerini açar; mobil performans için **Orta** ayarı tercih edilebilir. Otomatik render çözünürlüğü ölçekleme de kullanılabilir. HDR ekran çıktısı garanti edilmez; görsel ton eşleme, tek başına gerçek HDR desteği anlamına gelmez. Araç fiziği oynanış odaklı bir yaklaşımdır; tam fizik simülasyonu değildir.
