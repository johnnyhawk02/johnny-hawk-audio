# Builds the plain (GOV.UK Design System style) pages in /gov/.
# Run from the repo root: python3 scripts/build-gov.py gov
import html, os, sys
OUT = sys.argv[1]
E = html.escape
V = "1"

ARROW = '<svg width="17.5" height="19" viewBox="0 0 33 40" aria-hidden="true" focusable="false"><path fill="currentColor" d="M0 0h13l20 20-20 20H0l20-20z"/></svg>'

def page(title, desc, body, crumbs=None, nav_current=None):
    cr = ""
    if crumbs:
        items = "".join(f'<li><a href="{h}">{E(t)}</a></li>' if h else f'<li aria-current="page">{E(t)}</li>' for t, h in crumbs)
        cr = f'<nav class="crumbs width" aria-label="Breadcrumb"><ol>{items}</ol></nav>\n'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0b0c0c">
<script>document.documentElement.className += " js";</script>
<link rel="stylesheet" href="/gov/gov.css?v={V}">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="header">
  <div class="width">
    <a class="name" href="/gov/">Johnny Hawk Audio</a>
    <nav aria-label="Menu"><ul>
      <li><a href="/gov/#products">Products</a></li>
      <li><a href="mailto:hello@johnnyhawk.org">Contact</a></li>
    </ul></nav>
  </div>
</header>
<div class="width banner">
  <p><strong class="tag">Plain</strong><span>This is the plain version of the site. You can <a href="/">go back to the pink one</a>.</span></p>
</div>
{cr}<main class="width" id="main">
{body}
</main>
<footer class="footer">
  <div class="width">
    <div class="meta">
      <h2>Support links</h2>
      <ul>
        <li><a href="/gov/#products">Products</a></li>
        <li><a href="mailto:hello@johnnyhawk.org">hello@johnnyhawk.org</a></li>
        <li><a href="/">Pink version</a></li>
      </ul>
      <p>An independent site by Johnny Hawk. Not a government service. Styled after the open-source GOV.UK Design System (MIT licence).</p>
    </div>
    <p class="copy">&copy; 2026 Johnny Hawk Audio</p>
  </div>
</footer>
<script src="/gov/gov.js?v={V}"></script>
</body>
</html>
'''

def cmd(c, label="Paste it into the window and press Enter"):
    return f'<div class="cmd"><pre>{E(c)}</pre><div class="bar"><button type="button" class="btn secondary-btn">Copy command</button><span class="label">{label}</span></div></div>'

def summary(rows):
    return '<dl class="summary">' + "".join(f'<div class="row"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + '</dl>'

def details(q, a):
    return f'<details><summary><span>{q}</span></summary><div class="details-text">{a}</div></details>'

def warn(t):
    return f'<div class="warning"><span class="icon" aria-hidden="true">!</span><strong class="text"><span style="position:absolute;left:-9999px">Warning</span>{t}</strong></div>'

def steps(items):
    return '<ol class="list steps">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def dls(links):
    return '<ul class="list">' + "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in links) + "</ul>"

MAC_OPEN = 'Open Terminal. Press <kbd>Cmd</kbd> + <kbd>Space</kbd>, type <b>Terminal</b> and press <kbd>Return</kbd>.'
MAC_PASTE = 'Select <b>Copy command</b> below, click in the Terminal window and paste with <kbd>Cmd</kbd> + <kbd>V</kbd>.'
LIN_OPEN = 'Open your terminal app. On many systems <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>T</kbd> opens it.'
LIN_PASTE = 'Select <b>Copy command</b> below and paste into the terminal with <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>.'
WIN_PASTE = 'Select <b>Copy command</b> below, then right-click inside the PowerShell window to paste (or press <kbd>Ctrl</kbd> + <kbd>V</kbd>).'
WEBKIT = '<p>The plug-in&rsquo;s screen needs WebKitGTK 4.1. If it&rsquo;s missing, install it:</p>' + summary([
    ("Debian or Ubuntu", "<code>sudo apt install libwebkit2gtk-4.1-0</code>"),
    ("Fedora", "<code>sudo dnf install webkit2gtk4.1</code>"),
    ("Arch", "<code>sudo pacman -S webkit2gtk-4.1</code>")])

def daws(name, vendor):
    return summary([
        ("Ableton Live", "Settings &gt; Plug-ins, turn on &ldquo;Use VST3 Plug-in System Folders&rdquo;, then select Rescan."),
        ("Logic Pro or GarageBand", f"(Mac only) Look under Audio Units &gt; {vendor}. If it isn&rsquo;t there, restart Logic."),
        ("FL Studio", "Options &gt; Manage plugins &gt; Find plugins."),
        ("Reaper", "Options &gt; Preferences &gt; Plug-ins &gt; VST &gt; Re-scan."),
        ("Bitwig, Cubase, Studio One and others", "Rescan plug-ins, or restart the software."),
    ]) + f'<p>{name} is an <b>instrument</b>, so put it on an instrument or MIDI track.</p>'

FOLDERS_ROWS = [("Mac", "<code>~/Library/Audio/Plug-Ins/VST3</code> and <code>~/Library/Audio/Plug-Ins/Components</code>"),
                ("Windows", "<code>C:\\Program Files\\Common Files\\VST3</code>"),
                ("Linux", "<code>~/.vst3</code>")]

# ---------------------------------------------------------------- products
P = []

# 303
R303 = "https://github.com/johnnyhawk02/tb303-circuit-model/releases/latest/download"
P.append(dict(
    slug="303", name="Bass Guitar Emulator. Circuit Model", short="303 Circuit Model", kind="Bass synth",
    tag=("Early taster", "yellow"), play="https://303.johnnyhawk.org",
    blurb="A TB-303 rebuilt component by component from the original schematic, with drive, delay, four reverbs and a 64-step sequencer.",
    formats="VST3 and AU plug-in, or in your web browser", runs="Mac (macOS 11 or later), Windows 10 or 11, Linux",
    lead="303 Circuit Model is a free acid bass synth, modelled part by part from the original 1982 bass line circuit. This page shows you how to put it into your music software, one step at a time. You do not need any experience.",
    guide=("Read the 303 Circuit Model guide", "/303/guide/"),
    tabs=[
        ("mac", "Mac", steps([MAC_OPEN, MAC_PASTE + cmd(f"curl -fsSL {R303}/install.sh | bash"),
             "Press <kbd>Return</kbd>. You&rsquo;ll see &ldquo;Downloading 303 Circuit Model...&rdquo;. Nothing needs typing and no password is asked for.",
             "When it says &ldquo;Done.&rdquo;, close Terminal and rescan plug-ins in your music software."])
         + details("What this does", "<p>It downloads the plug-in and copies <code>303 Circuit Model.vst3</code> into <code>~/Library/Audio/Plug-Ins/VST3</code> and <code>303 Circuit Model.component</code> into <code>~/Library/Audio/Plug-Ins/Components</code>. Nothing else on your Mac is changed. Running it again is safe; it updates to the newest version.</p>")),
        ("windows", "Windows", steps(["Open PowerShell. Select <b>Start</b>, type <b>PowerShell</b> and press <kbd>Enter</kbd>. Do not choose &ldquo;Run as administrator&rdquo;; the installer asks for permission itself.",
             WIN_PASTE + cmd(f"irm {R303}/install.ps1 | iex"),
             "Press <kbd>Enter</kbd>.",
             "When Windows asks &ldquo;Do you want to allow this app to make changes to your device?&rdquo;, select <b>Yes</b>.",
             "When it says &ldquo;Done.&rdquo;, close PowerShell and rescan plug-ins in your music software."])
         + details("What this does", "<p>It downloads the plug-in and copies <code>303 Circuit Model.vst3</code> into <code>C:\\Program Files\\Common Files\\VST3</code>, the folder every DAW looks in. That folder is shared by the whole computer, which is why Windows asks for permission once.</p>")
         + '<div class="inset"><p>The plug-in&rsquo;s screen needs the Microsoft Edge WebView2 Runtime. Windows 11 and up-to-date Windows 10 already have it. If yours does not, the installer tells you, and you can <a href="https://developer.microsoft.com/microsoft-edge/webview2/">get WebView2 free from Microsoft</a> (choose the Evergreen Bootstrapper).</p></div>'),
        ("linux", "Linux", steps([LIN_OPEN, LIN_PASTE + cmd(f"curl -fsSL {R303}/install.sh | bash"),
             "Press <kbd>Enter</kbd>.",
             "If it says WebKitGTK is missing, run the command it prints. When it says &ldquo;Done.&rdquo;, rescan plug-ins in your music software."])
         + details("What this does", "<p>It downloads the plug-in and copies <code>303 Circuit Model.vst3</code> into <code>~/.vst3</code>. Running it again is safe; it updates to the newest version.</p>") + WEBKIT),
    ],
    daws=daws("303 Circuit Model", "303 Circuit"),
    extra='<h2>Why a command and not a normal download?</h2><p class="measure">The plug-in is free, and it is not notarised by Apple. A Mac blocks un-notarised plug-ins downloaded in a web browser and says they are &ldquo;damaged&rdquo;. Downloaded with the command, it is not blocked. The command only downloads the plug-in and copies it into the plug-in folder.</p>'
        + '<h2 class="section">Updating</h2><p>Run the same install command again. It replaces the plug-in with the newest version.</p>'
        + '<h2 class="section">Uninstalling</h2><h3>Mac and Linux</h3><p>Open Terminal, paste this and press Enter:</p>' + cmd(f"curl -fsSL {R303}/install.sh | bash -s -- --uninstall", "Removes the plug-in")
        + '<h3>Windows</h3><p>In File Explorer, delete this folder. Windows asks for permission; select <b>Continue</b>.</p>' + cmd("C:\\Program Files\\Common Files\\VST3\\303 Circuit Model.vst3", "Folder to delete")
        + '<h3>Your presets</h3><p>Your presets are kept in these folders. To remove them too, delete the folder.</p>'
        + summary([("Mac", "<code>~/Library/Application Support/303 Circuit Model</code>"), ("Windows", "<code>%APPDATA%\\303 Circuit Model</code>"), ("Linux", "<code>~/.config/303 Circuit Model</code>")]),
    trouble=[("Nothing shows up in my music software", "<p>Make sure your DAW is 64-bit and scans the standard VST3 folder, then rescan. If it still is not there, restart the DAW.</p>"),
             ("The plug-in window is blank", "<p>On Windows, install the WebView2 Runtime (Evergreen Bootstrapper). On Linux, install WebKitGTK 4.1 (the commands are in the Linux steps).</p>"),
             ("My Mac says it&rsquo;s damaged", "<p>You downloaded it in a web browser. Use the Terminal command instead; it is not blocked.</p>"),
             ("&ldquo;command not found: curl&rdquo; (Linux)", "<p>Install curl with your system&rsquo;s package manager, then run the install command again.</p>")],
    licence="303 Circuit Model is free software under the GNU AGPL v3, with no warranty. Email for the source code. Not affiliated with or endorsed by Roland, Behringer or the makers of any gear it is modelled on.",
))

# FM/DM
RFM = "https://github.com/johnnyhawk02/fm-drum-machine/releases/download/plugin-latest"
P.append(dict(
    slug="fm-dm", name="FM/DM", short="FM/DM", kind="Drum machine", tag=None, play="https://fm-dm.johnnyhawk.org",
    blurb="A six-voice FM drum machine. Free as a VST3 or AU plug-in and standalone app for Mac, Windows and Linux, or play it in your browser.",
    formats="VST3 and AU plug-in, standalone app, or in your web browser", runs="Mac (macOS 10.13 or later), Windows 10 or 11, Linux",
    lead="FM/DM is a free six-voice FM drum machine. It comes as a VST3 or AU plug-in and as a standalone app. This page shows you how to put it on your computer, one step at a time.",
    guide=("Read the FM/DM guide", "/fm-dm/guide/"),
    tabs=[
        ("mac", "Mac", steps([MAC_OPEN, MAC_PASTE + cmd(f"curl -fsSL {RFM}/install.sh | sh"),
             "Press <kbd>Return</kbd> and wait for it to finish.",
             "Restart your music software, or rescan plug-ins. It&rsquo;s listed as an instrument called <b>fm-dm</b>."])
         + details("What this does", "<p>It downloads FM/DM and copies the VST3 and AU plug-ins into <code>~/Library/Audio/Plug-Ins</code>, and the app into <code>~/Applications</code>. Running it again is safe; it updates to the newest version.</p>")),
        ("windows", "Windows", steps(["Open PowerShell. Select <b>Start</b>, type <b>PowerShell</b> and press <kbd>Enter</kbd>. You do not need &ldquo;Run as administrator&rdquo;.",
             WIN_PASTE + cmd(f"irm {RFM}/install.ps1 | iex"),
             "Press <kbd>Enter</kbd> and wait for it to finish.",
             "Close PowerShell and rescan plug-ins. The app is in your Start menu as <b>fm-dm</b>."])
         + details("What this does", "<p>It copies the VST3 into <code>%LOCALAPPDATA%\\Programs\\Common\\VST3</code> and the app into <code>%LOCALAPPDATA%\\Programs\\fm-dm</code>, and adds the app to the Start menu. These are your own folders, so no admin permission is needed.</p>")
         + '<div class="inset"><p>If your DAW does not find it, add <code>%LOCALAPPDATA%\\Programs\\Common\\VST3</code> to the DAW&rsquo;s VST3 folders and rescan.</p></div>'),
        ("linux", "Linux", steps([LIN_OPEN, LIN_PASTE + cmd(f"curl -fsSL {RFM}/install.sh | sh"),
             "Press <kbd>Enter</kbd> and wait for it to finish.",
             "Rescan plug-ins in your DAW, or run the app with <code>~/.local/bin/fm-dm</code>."])
         + details("What this does", "<p>It copies the VST3 into <code>~/.vst3</code> and the app to <code>~/.local/bin/fm-dm</code>.</p>")
         + '<p>The screen needs WebKitGTK 4.1. On Debian or Ubuntu, install it with <code>sudo apt install libwebkit2gtk-4.1-0</code>.</p>'),
    ],
    daws=daws("FM/DM", "fm-dm"),
    extra='<h2>If you would rather not use a terminal</h2><p>Download the zip for your computer and copy the plug-in into the plug-in folder yourself.</p>'
        + dls([("FM/DM for Mac (zip)", f"{RFM}/fm-dm-mac.zip"), ("FM/DM for Windows (zip)", f"{RFM}/fm-dm-windows.zip"), ("FM/DM for Linux (zip)", f"{RFM}/fm-dm-linux.zip")])
        + summary(FOLDERS_ROWS)
        + warn("On a Mac, a plug-in downloaded in a web browser is blocked. After copying it, run the command below in Terminal.")
        + cmd("xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/fm-dm.vst3 ~/Library/Audio/Plug-Ins/Components/fm-dm.component", "Mac only")
        + '<h2 class="section">Updating</h2><p>Run the same install command again. It replaces FM/DM with the newest version.</p>',
    trouble=[("Nothing shows up in my music software", "<p>Check the plug-in is in the folder for your computer, then rescan. If it still is not there, restart the DAW.</p>"),
             ("My Mac says it&rsquo;s damaged", "<p>You downloaded the zip in a web browser. Use the Terminal command, or run the <code>xattr</code> command above.</p>")],
    licence="FM/DM is free software under the MIT licence, with no warranty.",
))

# FILTH
RF = "https://github.com/johnnyhawk02/polivoks/releases/latest/download"
F_MAC = (f"curl -fsSL -o /tmp/FILTH-VST3.zip {RF}/FILTH-VST3-macOS.zip && curl -fsSL -o /tmp/FILTH-AU.zip {RF}/FILTH-AU-macOS.zip && mkdir -p ~/Library/Audio/Plug-Ins/VST3 ~/Library/Audio/Plug-Ins/Components && rm -rf ~/Library/Audio/Plug-Ins/VST3/FILTH.vst3 ~/Library/Audio/Plug-Ins/Components/FILTH.component && unzip -oq /tmp/FILTH-VST3.zip -d ~/Library/Audio/Plug-Ins/VST3 && unzip -oq /tmp/FILTH-AU.zip -d ~/Library/Audio/Plug-Ins/Components && xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/FILTH.vst3 ~/Library/Audio/Plug-Ins/Components/FILTH.component 2>/dev/null; killall -9 AudioComponentRegistrar 2>/dev/null; echo \"FILTH installed\"")
F_WIN = (f"curl.exe -fsSL -o \"$env:TEMP\\FILTH-VST3.zip\" {RF}/FILTH-VST3-Windows.zip; Remove-Item -Recurse -Force \"$env:CommonProgramFiles\\VST3\\FILTH.vst3\" -ErrorAction SilentlyContinue; Expand-Archive -Force \"$env:TEMP\\FILTH-VST3.zip\" \"$env:CommonProgramFiles\\VST3\"; \"FILTH installed\"")
F_LIN = f"curl -fsSL -o /tmp/FILTH-VST3.zip {RF}/FILTH-VST3-Linux.zip && mkdir -p ~/.vst3 && rm -rf ~/.vst3/FILTH.vst3 && unzip -oq /tmp/FILTH-VST3.zip -d ~/.vst3 && echo \"FILTH installed\""
P.append(dict(
    slug="filth", name="FILTH", short="FILTH", kind="Synth", tag=None, play="https://johnnyhawk02.github.io/polivoks/",
    blurb="A circuit model of the Formanta Polivoks synthesiser, with a 3D panel. Free as a VST3 or AU plug-in and standalone app for Mac, Windows and Linux, or play it in your browser.",
    formats="VST3 and AU plug-in, standalone app, or in your web browser", runs="Mac (Apple Silicon and Intel), Windows, Linux",
    lead="FILTH is a free plug-in: VST3 for Mac, Windows and Linux, AU for Mac, and a standalone app. It has the same sound and the same 3D panel as the browser version.",
    guide=None,
    tabs=[
        ("mac", "Mac", steps([MAC_OPEN, MAC_PASTE + cmd(F_MAC), "Press <kbd>Return</kbd>. It ends with &ldquo;FILTH installed&rdquo;.", "Rescan plug-ins in your music software."])
         + '<h3>Or download the zips</h3>' + dls([("VST3 for Mac (zip)", f"{RF}/FILTH-VST3-macOS.zip"), ("AU for Logic and GarageBand (zip)", f"{RF}/FILTH-AU-macOS.zip"), ("Standalone app for Mac (zip)", f"{RF}/FILTH-App-macOS.zip")])
         + warn("FILTH is not notarised by Apple. If you download a zip in a browser, see &lsquo;My Mac says it&rsquo;s damaged&rsquo; below. For the app, right-click it and choose Open the first time.")),
        ("windows", "Windows", steps(["Select <b>Start</b>, type <b>PowerShell</b>, right-click it and choose <b>Run as administrator</b> (the VST3 folder is in Program Files).",
             WIN_PASTE + cmd(F_WIN), "Press <kbd>Enter</kbd>. It ends with &ldquo;FILTH installed&rdquo;.", "Rescan plug-ins in your music software."])
         + '<h3>Or download the zips</h3>' + dls([("VST3 for Windows (zip)", f"{RF}/FILTH-VST3-Windows.zip"), ("Standalone app for Windows (zip)", f"{RF}/FILTH-App-Windows.zip")])
         + warn("The app is not code-signed, so Windows may show &ldquo;Windows protected your PC&rdquo;. Select More info, then Run anyway.")
         + '<p>It needs the Microsoft Edge WebView2 runtime, which comes with Windows 10 and 11.</p>'),
        ("linux", "Linux", steps([LIN_OPEN, LIN_PASTE + cmd(F_LIN), "Press <kbd>Enter</kbd>. It ends with &ldquo;FILTH installed&rdquo;.", "Rescan plug-ins in your music software."])
         + '<h3>Or download the zips</h3>' + dls([("VST3 for Linux (zip)", f"{RF}/FILTH-VST3-Linux.zip"), ("Standalone app for Linux (zip)", f"{RF}/FILTH-App-Linux.zip")])
         + '<p>It needs WebKitGTK 4.1 and GTK 3. On Ubuntu 22.04 or newer:</p>' + cmd("sudo apt install libwebkit2gtk-4.1-0 libgtk-3-0", "Installs what the screen needs")),
    ],
    daws=daws("FILTH", "Johnny Hawk") + '<h3>Plug-in folders</h3>' + summary(FOLDERS_ROWS),
    extra='<h2>In your DAW</h2>' + summary([("Automation", "All 55 panel controls can be automated from the DAW."), ("MIDI", "Pitch bend, mod wheel and sustain, as on the web version."), ("Tempo and transport", "The DAW&rsquo;s tempo and transport drive the sequencer and the synced echo."), ("Presets", "Shared between plug-in instances."), ("Latency", "128 samples, reported to the DAW so it is compensated.")])
        + '<h2 class="section">Updating</h2><p>Run the same install command again. It replaces FILTH with the newest version.</p>',
    trouble=[("Nothing shows up in my music software", "<p>Check the plug-in is in the folder listed above, then rescan. If it still is not there, restart the DAW.</p>"),
             ("My Mac says it&rsquo;s damaged", "<p>You downloaded the zip in a browser. Use the Terminal command, or run these in Terminal:</p>" + cmd("xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/FILTH.vst3", "VST3") + cmd("xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/Components/FILTH.component", "AU")),
             ("The plug-in window is blank (Linux)", "<p>Install WebKitGTK 4.1 and GTK 3: <code>sudo apt install libwebkit2gtk-4.1-0 libgtk-3-0</code>.</p>")],
    licence="FILTH is free, with no warranty.",
))

# Dipogon
RD = "https://github.com/johnnyhawk02/lxr-afx/releases/download/plugin-latest"
P.append(dict(
    slug="dipogon", name="Dipogon", short="Dipogon", kind="Percussion synth", tag=None, play="https://dipogon.johnnyhawk.org",
    blurb="Every key holds its own drum sound. Roll new sounds, glide and morph between keys, and shape it all with 8 macro knobs. Free and open source, built on the Sonic Potions LXR engine.",
    formats="VST3 and AU plug-in, standalone app, or in your web browser", runs="Mac (Apple Silicon and Intel), Windows 10 and 11, Linux",
    lead="A percussion synth where every key on the keyboard holds its own drum sound. Roll new sounds, glide and morph from key to key, and shape the whole kit with 8 macro knobs.",
    guide=("More about Dipogon", "/dipogon/"),
    tabs=[
        ("mac", "Mac", steps([MAC_OPEN, MAC_PASTE + cmd(f"curl -fsSL {RD}/install.sh | bash"),
             "Press <kbd>Return</kbd>. It installs the VST3, the AU and the app.", "Rescan plug-ins in your music software. Run the command again any time to update."])
         + details("Why Terminal and not a download?", f'<p>The plugin is not signed by Apple, so if you download it in a browser, macOS blocks it. Fetched from Terminal it installs without any fuss. The script is short, so <a href="{RD}/install.sh">read it first</a> if you like.</p>')),
        ("windows", "Windows", '<p><strong class="tag yellow">Beta</strong> The Windows build is brand new.</p>'
         + dls([("Dipogon VST3 for Windows (zip)", f"{RD}/Dipogon-windows-vst3.zip"), ("Dipogon app for Windows (zip)", f"{RD}/Dipogon-windows-app.zip")])
         + steps(["Download the VST3 zip and unzip it.", "Put the <code>Dipogon.vst3</code> folder in <code>C:\\Program Files\\Common Files\\VST3</code>.", "Rescan plug-ins in your music software."])
         + warn("Windows may warn that it&rsquo;s from an unknown publisher. Select More info, then Run anyway.")),
        ("linux", "Linux", '<p><strong class="tag yellow">Beta</strong> The Linux build is brand new.</p>'
         + dls([("Dipogon VST3 for Linux (zip)", f"{RD}/Dipogon-linux-vst3.zip"), ("Dipogon app for Linux (zip)", f"{RD}/Dipogon-linux-app.zip")])
         + steps(["Download the VST3 zip.", "Unzip it into <code>~/.vst3</code>.", "Rescan plug-ins in your music software."])
         + '<p>It needs WebKitGTK. On Debian or Ubuntu: <code>sudo apt install libwebkit2gtk-4.1-0</code></p>'),
    ],
    daws=daws("Dipogon", "Dipogon"),
    extra='<h2>Free and open source</h2><p class="measure">Dipogon is built on the Sonic Potions LXR drum synth engine and is released under the GPL.</p>'
        + dls([("Dipogon source code", "https://github.com/johnnyhawk02/lxr-afx"), ("Latest plugin release", "https://github.com/johnnyhawk02/lxr-afx/releases/tag/plugin-latest")]),
    trouble=[("Something went wrong on Windows or Linux", "<p>Those builds have not been tried in many DAWs yet. Email <a href=\"mailto:hello@johnnyhawk.org\">hello@johnnyhawk.org</a> and say which computer and DAW you have.</p>")],
    licence="Dipogon is free software under the GPL, with no warranty.",
))

# Shyoy
RS = "https://github.com/johnnyhawk02/Sh101/releases/download/plugin-latest"
S_MAC = "cd /tmp && curl -fsSL -o Shyoy-macOS.zip " + RS + "/Shyoy-macOS.zip && rm -rf Shyoy && unzip -q Shyoy-macOS.zip && mkdir -p ~/Library/Audio/Plug-Ins/VST3 ~/Library/Audio/Plug-Ins/Components && rm -rf ~/Library/Audio/Plug-Ins/VST3/Shyoy.vst3 ~/Library/Audio/Plug-Ins/Components/Shyoy.component && cp -R Shyoy/Shyoy.vst3 ~/Library/Audio/Plug-Ins/VST3/ && cp -R Shyoy/Shyoy.component ~/Library/Audio/Plug-Ins/Components/ && xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/Shyoy.vst3 ~/Library/Audio/Plug-Ins/Components/Shyoy.component && echo \"Shyoy installed\""
S_APP = "cp -R /tmp/Shyoy/Shyoy.app /Applications/ && xattr -dr com.apple.quarantine /Applications/Shyoy.app"
S_WIN = "curl.exe -fsSL -o \"$env:TEMP\\Shyoy-Windows.zip\" " + RS + "/Shyoy-Windows.zip; Expand-Archive -Force \"$env:TEMP\\Shyoy-Windows.zip\" \"$env:TEMP\\Shyoy\"; New-Item -ItemType Directory -Force \"C:\\Program Files\\Common Files\\VST3\" | Out-Null; Remove-Item -Recurse -Force \"C:\\Program Files\\Common Files\\VST3\\Shyoy.vst3\" -ErrorAction SilentlyContinue; Copy-Item -Recurse \"$env:TEMP\\Shyoy\\Shyoy\\Shyoy.vst3\" \"C:\\Program Files\\Common Files\\VST3\\\"; Write-Host \"Shyoy installed\""
S_LIN = "cd /tmp && curl -fsSL -o Shyoy-Linux.zip " + RS + "/Shyoy-Linux.zip && rm -rf Shyoy && unzip -q Shyoy-Linux.zip && mkdir -p ~/.vst3 && rm -rf ~/.vst3/Shyoy.vst3 && cp -R Shyoy/Shyoy.vst3 ~/.vst3/ && echo \"Shyoy installed\""
P.append(dict(
    slug="shyoy", name="Shyoy", short="Shyoy", kind="Monosynth", tag=("Beta", "yellow"), play="https://shyoy.pages.dev",
    blurb="A circuit model of a classic 1980s single-oscillator analogue monosynth, with a 16-step sequencer, circuit-bending and a one-click sound randomiser. Free as a VST3 or AU plug-in and standalone app for Mac, Windows and Linux, or play it in your browser.",
    formats="VST3 and AU plug-in, standalone app, or in your web browser", runs="Mac (macOS 11 or later), Windows 10 or 11 (64-bit), Linux (x86-64)",
    lead="Shyoy is a monosynth modelled on the circuit of a classic 1980s single-oscillator analogue synth. The plug-in is the same synth as the browser version: its output matches sample for sample.",
    guide=("Quick start guide (PDF)", "/shyoy/shyoy-quick-start.pdf"),
    tabs=[
        ("mac", "Mac", steps([MAC_OPEN, MAC_PASTE + cmd(S_MAC), "Press <kbd>Return</kbd>. It ends with &ldquo;Shyoy installed&rdquo;.", "Rescan plug-ins in your music software."])
         + details("Install the standalone app too", "<p>Run this after the install command:</p>" + cmd(S_APP, "Copies Shyoy.app into Applications"))
         + '<p><a href="' + RS + '/Shyoy-macOS.zip">Or download Shyoy for Mac (zip)</a></p>'),
        ("windows", "Windows", steps(["Select <b>Start</b>, type <b>PowerShell</b>, right-click it and choose <b>Run as administrator</b>.",
             WIN_PASTE + cmd(S_WIN), "Press <kbd>Enter</kbd>. It ends with &ldquo;Shyoy installed&rdquo;.", "Rescan plug-ins in your music software."])
         + '<p><a href="' + RS + '/Shyoy-Windows.zip">Or download Shyoy for Windows (zip)</a></p>'
         + warn("Shyoy is not code-signed, so Windows may warn you the first time. Select More info, then Run anyway.")),
        ("linux", "Linux", steps([LIN_OPEN, LIN_PASTE + cmd(S_LIN), "Press <kbd>Enter</kbd>. It ends with &ldquo;Shyoy installed&rdquo;.", "Rescan plug-ins in your music software."])
         + '<p><a href="' + RS + '/Shyoy-Linux.zip">Or download Shyoy for Linux (zip)</a></p>' + WEBKIT),
    ],
    daws=daws("Shyoy", "Johnny Hawk") + '<h3>Plug-in folders</h3>' + summary(FOLDERS_ROWS),
    extra='<h2>Updating</h2><p>Run the same install command again. It replaces Shyoy with the newest version.</p>',
    trouble=[("Nothing shows up in my music software", "<p>Check the plug-in is in the folder listed above, then rescan. If it still is not there, restart the DAW.</p>"),
             ("My Mac says it&rsquo;s damaged", "<p>You downloaded the zip in a browser. Run this in Terminal:</p>" + cmd("xattr -dr com.apple.quarantine ~/Library/Audio/Plug-Ins/VST3/Shyoy.vst3 ~/Library/Audio/Plug-Ins/Components/Shyoy.component", "Mac only"))],
    licence="Shyoy is free, with no warranty.",
))

# Index
I_SH = "curl -fsSL https://index.johnnyhawk.org/install.sh | sh"
I_PS = 'powershell -c "irm https://index.johnnyhawk.org/install.ps1 | iex"'
P.append(dict(
    slug="index", name="Index", short="Index", kind="Synth", tag=None, play=None,
    blurb="A synth with five kinds of oscillator: wavetable, granular, FM, modal (struck and bowed resonators) and a wavefolding complex oscillator. It ships with almost no presets on purpose. Press Random and it builds a new sound for you. Free as a VST3 or CLAP plug-in for Mac, Windows and Linux.",
    formats="VST3 and CLAP plug-in", runs="Mac, Windows, Linux",
    lead="Index is a free synth plug-in. It has five kinds of oscillator: wavetable, granular, FM, modal (struck and bowed resonators) and a wavefolding complex oscillator. On top of those sit filters, a full effects chain, eight macros and drag-and-drop modulation. Index ships with almost no presets on purpose. Press Random and it builds a new sound for you, as a bass, lead, pad, keys, pluck, rhythm or FX. Keep the ones you like.",
    guide=None,
    tabs=[
        ("mac", "Mac", steps([MAC_OPEN, MAC_PASTE + cmd(I_SH), "Press <kbd>Return</kbd> and wait for it to finish.", "Rescan plug-ins in your music software."])),
        ("windows", "Windows", steps(["Open PowerShell. Select <b>Start</b>, type <b>PowerShell</b> and press <kbd>Enter</kbd>.",
             WIN_PASTE + cmd(I_PS), "Press <kbd>Enter</kbd> and wait for it to finish.", "Rescan plug-ins in your music software."])),
        ("linux", "Linux", steps([LIN_OPEN, LIN_PASTE + cmd(I_SH), "Press <kbd>Enter</kbd> and wait for it to finish.", "Rescan plug-ins in your music software."]) + WEBKIT),
    ],
    daws=summary([
        ("Ableton Live", "Settings &gt; Plug-ins, turn on &ldquo;Use VST3 Plug-in System Folders&rdquo;, then select Rescan."),
        ("FL Studio", "Options &gt; Manage plugins &gt; Find plugins."),
        ("Reaper", "Options &gt; Preferences &gt; Plug-ins &gt; VST &gt; Re-scan (CLAP plug-ins are listed too)."),
        ("Bitwig", "Index shows up as a CLAP or VST3 plug-in. If not, restart Bitwig."),
        ("Cubase, Studio One and others", "Rescan plug-ins, or restart the software."),
    ]) + '<p>Index is an <b>instrument</b>, so put it on an instrument or MIDI track. It is VST3 and CLAP only, so Logic and GarageBand (which need AU) do not load it.</p>',
    extra='<h2>Updating</h2><p>Run the same install command again to get the newest version.</p>',
    trouble=[("Nothing shows up in my music software", "<p>Rescan plug-ins. If it still is not there, restart the music software.</p>"),
             ("The plug-in window is blank (Linux)", "<p>Install WebKitGTK 4.1 (the commands are in the Linux steps).</p>")],
    licence="Index is free, with no warranty.",
))

# ---------------------------------------------------------------- front page
cards = []
for p in P:
    tag = f' <strong class="tag {p["tag"][1]}">{p["tag"][0]}</strong>' if p["tag"] else ""
    guide = f'<a href="{p["guide"][1]}">{p["guide"][0]}</a>' if p["guide"] else ""
    play = f'<a class="btn" href="{p["play"]}" target="_blank" rel="noopener">Play in your browser</a>\n      ' if p["play"] else ""
    cards.append(f'''<div class="card" id="{p["slug"]}">
  <div class="card-title-wrap">
    <h3 class="card-title">{E(p["name"])}{tag}</h3>
    <ul class="card-actions"><li><a href="/gov/{p["slug"]}/">Install<span style="position:absolute;left:-9999px"> {E(p["short"])}</span></a></li></ul>
  </div>
  <div class="card-body">
    {summary([("Type", p["kind"]), ("Formats", p["formats"]), ("Runs on", p["runs"]), ("Cost", "Free")])}
    <p>{p["blurb"]}</p>
    <div class="btn-group">
      {play}<a class="btn{" secondary-btn" if p["play"] else ""}" href="/gov/{p["slug"]}/">How to install</a>
      {guide}
    </div>
  </div>
</div>''')

front = f'''<span class="caption">Synths, drum machines and plug-ins</span>
<h1>Johnny Hawk Audio</h1>
<p class="lead measure">Free instruments you can play in your web browser, or install as plug-ins in your music software on Mac, Windows and Linux.</p>
<div class="inset measure"><p>You do not need an account. Nothing costs money. If you get stuck, email <a href="mailto:hello@johnnyhawk.org">hello@johnnyhawk.org</a>.</p></div>
<h2 class="section" id="products">Products</h2>
{"".join(cards)}
'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w").write(page("Johnny Hawk Audio (plain version)", "Free synths and plug-ins by Johnny Hawk: play them in your web browser or install them as VST3 and AU plug-ins.", front))

# ---------------------------------------------------------------- product pages
for p in P:
    tabs_list = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t, _ in p["tabs"])
    panels = "".join(f'<section class="tabs-panel" id="{i}"><h3 class="l">{t}</h3>{c}</section>' for i, t, c in p["tabs"])
    guide = f'<p>{p["short"]} has its own guide: <a href="{p["guide"][1]}">{p["guide"][0]}</a>.</p>' if p["guide"] else ""
    trouble = '<div class="details-group">' + "".join(details(q, a) for q, a in p["trouble"]) + details("Still stuck?", '<p>Email <a href="mailto:hello@johnnyhawk.org">hello@johnnyhawk.org</a> and say which computer you have, which music software, and what happened.</p>') + "</div>"
    tag = f' <strong class="tag {p["tag"][1]}">{p["tag"][0]}</strong>' if p["tag"] else ""
    tryit = f'''<div class="inset measure"><p>Want to hear it first? It runs in your web browser, with nothing to install.</p>
<a class="btn start" href="{p["play"]}" target="_blank" rel="noopener" style="margin-bottom:0">Play {E(p["short"])} in your browser {ARROW}</a></div>
''' if p["play"] else ""
    body = f'''<span class="caption">{E(p["kind"])}{tag}</span>
<h1>Install {E(p["short"])}</h1>
<p class="lead measure">{p["lead"]}</p>
{tryit}{guide}
<h2 class="section" id="install">Install it on your computer</h2>
<div class="note-banner" id="detected" role="region" aria-labelledby="detected-title" hidden><h3 class="head" id="detected-title">Your computer</h3><div class="body"><p></p></div></div>
<div class="tabs" data-tabs>
  <h3 class="tabs-title">Contents</h3>
  <ul class="tabs-list">{tabs_list}</ul>
  {panels}
</div>
<h2 class="section">Find it in your music software</h2>
<p>After installing, your music software has to rescan its plug-ins before it shows {E(p["short"])}.</p>
{p["daws"]}
<div class="section">{p["extra"]}</div>
<h2 class="section">If something goes wrong</h2>
{trouble}
<hr>
<p class="small secondary measure">{p["licence"]}</p>
'''
    d = os.path.join(OUT, p["slug"])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page(f"Install {p['short']} · Johnny Hawk Audio (plain version)", f"How to install {p['short']}, a free plug-in by Johnny Hawk, on Mac, Windows and Linux.", body,
        crumbs=[("Home", "/gov/"), ("Products", "/gov/#products"), (p["short"], None)]))
print("ok")
