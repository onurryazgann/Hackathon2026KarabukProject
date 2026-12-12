# Hackathon 2026 Karabük

Gençlik 2053 Hackathonu için takım çalışma alanı.

**KentNefes Atlası** projesinin çalışan CP1 haritası, doğrulanmış CP0 ön verisi, işleme kodu ve yöntem belgeleri [climate-atlas/](climate-atlas/README.md) klasöründedir. YZ modeli ve diğer pilot şehirlerin ölçümleri sonraki checkpointlerde hazırlanacaktır.

## İlk kurulum (Windows / PowerShell)

1. Git, VS Code ve Node.js LTS kurulu olduğundan emin olun.
2. Depoyu klonlayın: `git clone https://github.com/onurryazgann/Hackathon2026KarabukProject.git`
3. Klasöre girin: `cd Hackathon2026KarabukProject`
4. VS Code ve Codex eklentilerini yüklemek için: `powershell -ExecutionPolicy Bypass -File .\scripts\install-vscode-extensions.ps1`
5. VS Code'da `code .` çalıştırıp Codex'e ChatGPT hesabınızla giriş yapın.
6. Takımınızdan herkes eklenti önerisini kabul edebilir; VS Code `.vscode/extensions.json` üzerinden eklentileri önerir.

## AI çalışma prensibi

`AGENTS.md` içindeki kuralları izleyin: kısa yanıt, hedeflenen dosyaları okuma, gereksiz tarama ve bağımlılıklardan kaçınma; zor problemleri yeterince düşünme ve test etme. **Bu kurallar sabit bir token tasarrufu garantilemez.** Model kalitesini düşük moda sabitlemeyin.

## Güvenlik

`.env` ve gerçek API anahtarlarını commit etmeyin. Örnek değişkenler için `.env.example` kullanın.

## Dal düzeni

`main` çalışır durumda kalsın. Özellikler `feature/kisa-aciklama` dallarında geliştirilip pull request ile birleştirilsin.
