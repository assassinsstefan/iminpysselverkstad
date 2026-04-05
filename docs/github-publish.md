# Publicera till GitHub

Projektet är förberett lokalt. För att få det till GitHub behöver du bara koppla ett repo.

## Alternativ 1 – skapa repo på GitHub först

1. Skapa ett tomt repo på GitHub, t.ex. `iminpysselverkstad`
2. Kör sedan i projektmappen:

```powershell
git add .
git commit -m "Initial version"
git remote add origin https://github.com/DITT-NAMN/iminpysselverkstad.git
git push -u origin main
```

## Alternativ 2 – publicera via VS Code

- Öppna **Source Control**
- Välj **Publish to GitHub** om knappen visas
- Följ inloggningen

## Efter push

Om du vill visa sidan via GitHub Pages kan du sedan aktivera **Pages** i repots inställningar.
