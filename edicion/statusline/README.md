# Barra de uso en tiempo real (Claude Code en PowerShell)

Muestra abajo del todo, mientras trabajas en Claude Code (terminal):

```
Opus 5.5  |  Contexto 34%  |  5h [####------] 42% (renueva 18:30)  |  Semana [##--------] 17% (renueva 27/12 09:00)
```

- **5h** y **Semana**: el porcentaje usado de los límites de tu plan (campos `rate_limits.five_hour` y `rate_limits.seven_day`). Según la documentación, solo salen en planes Pro, Max y Ultra y **después de la primera respuesta**.
- **Contexto**: cuánto de la memoria de la conversación llevas usada.
- Solo funciona en **Claude Code en la terminal**. En la app de escritorio no sale; allí está el **anillo de uso** (debajo de la caja de texto o abajo en la barra lateral, junto a tu nombre).
- **No probado en Windows**: se ha escrito en la nube, sin PowerShell. Si da error, pásaselo al Claude de tu portátil.

## Instalación (en el portátil)
1. `git pull` en `Documents\proyecto-cax`.
2. Copia `edicion/statusline/statusline.ps1` a `C:/Users/davsa/.claude/statusline.ps1`.
3. Añade esto a `C:/Users/davsa/.claude/settings.json` (si ya existe, junta las claves, no borres nada):

```json
{
  "statusLine": {
    "type": "command",
    "command": "powershell -NoProfile -File C:/Users/davsa/.claude/statusline.ps1"
  }
}
```
4. Cierra y vuelve a abrir `claude`.

Rutas con barras `/`: la documentación avisa de que con `\` puede fallar sin mostrar error.

Fuente: https://code.claude.com/docs/en/statusline.md
