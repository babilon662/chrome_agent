# 🚀 JAK WRZUCIĆ PROJEKT NA GITHUB

## Krok 1: Inicjalizacja Git

```powershell
# Upewnij się, że jesteś w katalogu projektu
cd D:\PROJEKTY_WTYCZEK\GOPIGO\coding_agent

# Inicjalizuj repozytorium git
git init

# Dodaj wszystkie pliki
git add .

# Pierwszy commit
git commit -m "Initial commit: Chrome Agent - AI assistant for Chrome extension development"
```

## Krok 2: Utwórz Repozytorium na GitHub

1. Przejdź na https://github.com
2. Kliknij **"New repository"** (zielony przycisk)
3. Wypełnij dane:
   - **Repository name:** `chrome-agent`
   - **Description:** `AI Assistant for Chrome Extension Development - Expert agent for designing and creating Chrome extensions`
   - **Public** lub **Private** (wybierz według potrzeb)
   - **NIE zaznaczaj** "Initialize with README" (już masz README)
   - **NIE zaznaczaj** "Add .gitignore" (już masz .gitignore)
   - **NIE zaznaczaj** "Add a license" (już masz LICENSE)
4. Kliknij **"Create repository"**

## Krok 3: Połącz Lokalne Repo z GitHub

```powershell
# Dodaj remote (zmień 'twoj-username' na swoją nazwę użytkownika GitHub)
git remote add origin https://github.com/twoj-username/chrome-agent.git

# Sprawdź czy remote jest dodany
git remote -v

# Wypchnij kod na GitHub
git branch -M main
git push -u origin main
```

## Krok 4: Opcjonalnie - Użyj GitHub CLI (Szybsza Metoda)

Jeśli masz zainstalowane GitHub CLI:

```powershell
# Zaloguj się do GitHub (jednorazowo)
gh auth login

# Utwórz repo i wypchnij w jednej komendzie
gh repo create chrome-agent --public --source=. --remote=origin --push

# Lub dla prywatnego repo:
gh repo create chrome-agent --private --source=. --remote=origin --push
```

## Krok 5: Weryfikacja

Sprawdź czy wszystko jest na GitHub:

```powershell
# Otwórz repo w przeglądarce
gh repo view --web

# Lub ręcznie:
# https://github.com/twoj-username/chrome-agent
```

## 🎨 Dodatkowe Opcje

### Dodaj Topics (Tagi)

Na stronie repozytorium na GitHub:
1. Kliknij ikonę ⚙️ obok "About"
2. Dodaj topics: `chrome-extension`, `ai-assistant`, `python`, `chrome-api`, `manifest-v3`, `developer-tools`, `code-generator`

### Ustaw README jako Główny

GitHub automatycznie wyświetli `README.md` na stronie głównej.

### Dodaj Screenshots/Demo

Możesz dodać folder `screenshots/` z obrazkami i GIF-ami pokazującymi działanie:

```powershell
# Utwórz folder
mkdir screenshots

# Dodaj obrazki, potem:
git add screenshots/
git commit -m "Add screenshots and demo"
git push
```

### Dodaj GitHub Actions (CI/CD)

Utwórz `.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.7, 3.8, 3.9, '3.10', '3.11']
    
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    - name: Test imports
      run: |
        python -c "from agent_manager import AgentManager"
        python -c "from agents import ChromeAgent"
    - name: Run demo
      run: python quick_demo.py
```

## 📝 Przydatne Komendy Git

```powershell
# Status - sprawdź zmiany
git status

# Dodaj nowe pliki
git add .

# Commit zmian
git commit -m "Opis zmian"

# Wypchnij na GitHub
git push

# Pobierz zmiany z GitHub
git pull

# Zobacz historię
git log --oneline

# Zobacz branche
git branch

# Utwórz nowy branch
git checkout -b feature/nowa-funkcja

# Wróć do main
git checkout main

# Merge branch
git merge feature/nowa-funkcja
```

## 🔧 Rozwiązywanie Problemów

### Problem: Konflikt remote już istnieje

```powershell
# Usuń istniejący remote
git remote remove origin

# Dodaj ponownie
git remote add origin https://github.com/twoj-username/chrome-agent.git
```

### Problem: Odmowa dostępu (Permission denied)

Użyj Personal Access Token zamiast hasła:

1. GitHub → Settings → Developer settings → Personal access tokens → Generate new token
2. Wybierz scopes: `repo`
3. Skopiuj token
4. Użyj tokena jako hasła przy git push

### Problem: Duże pliki (>100MB)

```powershell
# Dodaj do .gitignore
echo "output/" >> .gitignore
echo "*.zip" >> .gitignore

git add .gitignore
git commit -m "Update .gitignore"
```

## ✅ Checklist Przed Wrzuceniem

- [x] Wszystkie pliki są commitnięte
- [x] `.gitignore` jest poprawny
- [x] `README.md` jest aktualny i kompletny
- [x] `LICENSE` jest dodany
- [x] Usunięte zbędne pliki (cache, output, etc.)
- [x] Sprawdzone czy kod działa (`python quick_demo.py`)
- [x] Dodane topics/tagi na GitHub
- [x] Opisane Issues (opcjonalnie)

## 🎉 Gotowe!

Twoje repozytorium jest teraz publicznie dostępne na:
```
https://github.com/twoj-username/chrome-agent
```

### Co Dalej?

1. **Udostępnij projekt:** Podziel się linkiem w social media
2. **Dokumentuj zmiany:** Używaj semantic versioning i CHANGELOG
3. **Odpowiadaj na Issues:** Wspieraj społeczność
4. **Rozwijaj:** Dodawaj nowe funkcje
5. **Zbieraj ⭐:** Promuj projekt!

## 📚 Dodatkowe Zasoby

- [GitHub Docs](https://docs.github.com)
- [Git Book](https://git-scm.com/book/en/v2)
- [GitHub CLI Docs](https://cli.github.com/manual/)
