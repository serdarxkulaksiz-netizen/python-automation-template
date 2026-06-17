# CI/CD Yol Haritası

CI/CD bu fazın (Faz 1) merkezinde **değildir**. Proje şu anda GitHub'da duracağı için:

| Durum | Dosya | Açıklama |
|-------|-------|----------|
| **Bugün (aktif)** | [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) | Basit GitHub Actions: lint + web/api testleri |
| **Faz 2 (scaffold)** | [`ci/Jenkinsfile`](Jenkinsfile) | Mevcut Jenkins altyapısına geçiş örneği |
| **Faz 2 (scaffold)** | [`ci/gitlab-ci.yml`](gitlab-ci.yml) | Repo GitLab'e taşınınca köke `.gitlab-ci.yml` olarak alınır |

## Faz 2'ye geçerken

- **Jenkins:** `ci/Jenkinsfile`'ı repo köküne taşıyın (veya Jenkins job'ında bu yolu gösterin).
  Allure raporu için Jenkins'te *Allure* eklentisini kurun.
- **GitLab:** `ci/gitlab-ci.yml`'i repo köküne `.gitlab-ci.yml` olarak kopyalayın.
- Secret yönetimi (`vf:accessKey` vb.) bu fazda yapılmadı; Faz 2'de Jenkins credentials /
  GitLab CI variables / Vault entegrasyonu `framework/mobile/capabilities.py` içindeki
  `AccessKeyResolver` üzerinden eklenir (test kodu değişmeden).

> Bu dizindeki dosyalar **örnektir** ve hiçbir CI tarafından otomatik çalıştırılmaz.
