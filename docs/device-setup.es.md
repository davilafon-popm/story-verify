# Preparar el dispositivo

[English](device-setup.md)

story-verify maneja la app con [mobile-mcp](https://github.com/mobile-next/mobile-mcp), un servidor MCP de código abierto que corre en tu computadora.

## 1. Un dispositivo

- **Emulador Android:** instala Android Studio → More Actions → Virtual Device Manager → **+** → elige un teléfono (p. ej. Pixel 8) → una imagen **con Google Play** (en Mac con chip Apple, arm64) → Finish → **▶**. Las apps bancarias y otras con seguridad suelen necesitar Google Play; si la versión de prueba no acepta un Android muy nuevo, crea otro dispositivo con una versión estable anterior.
  - **Imagen recomendada: Android 15 o 16 (API 35/36).** Las imágenes preliminares (p. ej. Android 17) usan páginas de memoria de 16 KB y muchas versiones de prueba muestran un aviso de compatibilidad o se cierran; usa la versión que tienen la mayoría de tus usuarios.
- **Teléfono Android:** activa Opciones de desarrollador → Depuración USB, conéctalo y acepta el aviso.
- **Simulador iOS (macOS):** Xcode → Open Developer Tool → Simulator. iPhone real: USB y confiar en la computadora.

## 2. Node.js 20 o superior

`node -v` debe mostrar v20 o más. En macOS el instalador de nodejs.org deja `node` y `npx` en `/usr/local/bin`.

## 3. Agregar mobile-mcp a tu cliente MCP

Claude de escritorio no hereda el `PATH` de la Terminal: dale la ruta completa de `adb` y `npx`. En `claude_desktop_config.json` (Settings → Developer → Edit Config; en macOS `~/Library/Application Support/Claude/`) agrega dentro de `mcpServers`, sin borrar lo demás, el bloque de [la guía en inglés](device-setup.md#3-add-mobile-mcp-to-your-mcp-client). Ese archivo suele tener también ajustes de la app: agrega la clave, no reemplaces el archivo. La guía en inglés trae un comando que lo hace de forma segura y deja una copia de respaldo.

Claude Code: `claude mcp add mobile-mcp -- npx -y @mobilenext/mobile-mcp@1.0.21`.

La versión va fija para que una actualización de mobile-mcp no cambie las herramientas del dispositivo entre corridas; súbela a propósito después de revisar `reference/device-tools.md`.

## 4. Reiniciar y comprobar

Cierra la app por completo, enciende el dispositivo, abre la app y di "prepara la verificación de historias". `sv-setup` lista los dispositivos; debe aparecer el tuyo.

## 5. La versión a probar

Usa una versión de **prueba** (QA, UAT, staging). Instálala desde un archivo o acepta tú la invitación de Firebase App Distribution o TestFlight en el dispositivo: el inicio de sesión siempre lo haces tú.
