# Device setup

[Español](device-setup.es.md)

story-verify drives the app through [mobile-mcp](https://github.com/mobile-next/mobile-mcp), an open-source MCP server that runs on your computer.

## 1. A device

- **Android emulator:** install Android Studio → More Actions → Virtual Device Manager → **+** → pick a phone (e.g. Pixel 8) → a system image **with Google Play** (on Apple silicon, arm64) → Finish → **▶**. Banking and other secured apps often need Google Play services; if the test build refuses a very new Android version, create another device with an older stable one.
  - **Recommended image: Android 15 or 16 (API 35/36).** Preview images (for example Android 17) use 16 KB memory pages, and many test builds show a compatibility dialog or crash on them; match what most of your users run.
- **Android phone:** enable Developer options → USB debugging, plug it in and accept the prompt.
- **iOS simulator (macOS):** Xcode → Open Developer Tool → Simulator. Real iPhones: USB and trust the computer.

## 2. Node.js 20 or later

`node -v` must print v20 or later. On macOS the installer from nodejs.org puts `node` and `npx` in `/usr/local/bin`.

## 3. Add mobile-mcp to your MCP client

Claude desktop does not inherit your terminal's `PATH`, so give it the full path to `adb` and `npx`. In `claude_desktop_config.json` (Settings → Developer → Edit Config; on macOS `~/Library/Application Support/Claude/`), add under `mcpServers` — keeping everything else in the file:

```json
"mobile-mcp": {
  "command": "npx",
  "args": ["-y", "@mobilenext/mobile-mcp@1.0.21"],
  "env": {
    "ANDROID_HOME": "/Users/<you>/Library/Android/sdk",
    "PATH": "/Users/<you>/Library/Android/sdk/platform-tools:/Users/<you>/Library/Android/sdk/emulator:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
  }
}
```

The file often holds the app's own settings too: add the key, do not replace the file. A safe way on macOS, with the app closed:

```
node -e 'const fs=require("fs");const p=process.env.HOME+"/Library/Application Support/Claude/claude_desktop_config.json";const c=fs.existsSync(p)?JSON.parse(fs.readFileSync(p,"utf8")):{};c.mcpServers=c.mcpServers||{};c.mcpServers["mobile-mcp"]={command:"npx",args:["-y","@mobilenext/mobile-mcp@1.0.21"],env:{ANDROID_HOME:process.env.HOME+"/Library/Android/sdk",PATH:process.env.HOME+"/Library/Android/sdk/platform-tools:"+process.env.HOME+"/Library/Android/sdk/emulator:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"}};if(fs.existsSync(p))fs.copyFileSync(p,p+".backup");fs.writeFileSync(p,JSON.stringify(c,null,2));console.log(Object.keys(c.mcpServers))'
```

Claude Code: `claude mcp add mobile-mcp -- npx -y @mobilenext/mobile-mcp@1.0.21`.

The version is pinned so an update of mobile-mcp cannot change the device tools between runs; raise it deliberately after checking `reference/device-tools.md`.

## 4. Restart and check

Quit the app completely, start the device, open the app again and say "set up story verification". `sv-setup` lists the devices; you should see yours.

## 5. The build under test

Use a **test** build (QA, UAT, staging). Install it from a file, or accept your Firebase App Distribution / TestFlight invitation on the device yourself — sign-in is always yours.
