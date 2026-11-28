# 🍌 Banana Boiz: a Mumble theme

A dark theme for the [Mumble](https://www.mumble.info) voice chat app, with warm brown backgrounds, banana-yellow accents, and bananas for the talking icons.

![Theme colors and talking icons](preview.png)

*Preview of the colors and icons, not a screenshot of Mumble itself.*

The theme is built on Mumble's own Dark theme, so every window and control works as usual; only the colors and the talking icons change. The icon next to each person's name is a banana whose color shows what they're doing:

| Banana | Meaning |
|---|---|
| Green | quiet |
| Yellow | talking |
| Purple | whispering to a person or group |
| Orange with spots | shouting to several channels |
| Green with a red slash | muted |

Tested with Mumble 1.5 on Windows.

## Install

1. Download [`BananaBoiz.zip`](BananaBoiz.zip) (click it, then use the download button) and unzip it. You should get a folder named `BananaBoiz`.
2. Move that folder into Mumble's `Themes` folder, so you end up with `Themes/BananaBoiz/theme.ini`. Create `Themes` if it doesn't exist:
   - **Windows:** `%APPDATA%\Mumble\Mumble\Themes` (paste that into File Explorer's address bar)
   - **Linux:** `~/.local/share/Mumble/Mumble/Themes`
   - **Linux, Flatpak install:** `~/.var/app/info.mumble.Mumble/data/Mumble/Mumble/Themes`
   - **macOS:** `~/Library/Application Support/Mumble/Mumble/Themes`
3. In Mumble, open **Configure → Settings → User Interface**, set **Theme** to **Banana Boiz - Banana**, and click **OK**.
4. Restart Mumble so the banana icons load.

To switch back, pick **Mumble - Dark** or **Mumble - Lite** in the same place.

The Windows path is confirmed. The Linux and macOS paths come from where Mumble stores its data on those systems; if Mumble doesn't list the theme, look for the folder that holds `mumble.sqlite` and put `Themes` there.

## Customize

Everything is generated from two small Python scripts (Python 3, no extra packages).

**Colors:** edit `source/Imports/Banana Definitions.scss`. The main accents are at the top (`$banana`, `$banana-deep`, `$banana-soft`, `$peel`). Spacing and corner rounding are `$base-padding` and `$base-border-radius`. Then rebuild:

```
python build.py
```

**Icons:** edit the colors or details in `make_icons.py`, then:

```
python make_icons.py
```

Copy the updated `BananaBoiz` folder into your Themes folder and restart Mumble.

You can replace other Mumble icons the same way, by dropping an SVG with the matching name into `BananaBoiz/` (e.g. `channel.svg`). Mumble checks the theme folder first and uses its built-in icon for anything missing.

### Why a Python script and not Sass?

Mumble's theme sources are written in Sass, but they only use plain variables and a little arithmetic on `$base-padding`. `build.py` does just that, so you don't need to install Sass. Run with Mumble's own Dark colors, it produces output identical, rule for rule, to Mumble's official `Dark.qss`. It also handles one quirk: `Base Theme.scss` contains a dangling comma (`QTabBar::tab:selected,`) that Sass ignores but Qt rejects. Qt stops applying a stylesheet at the first invalid rule, so a stray error breaks every window after it.

## Files

| Path | What it is |
|---|---|
| `BananaBoiz/` | The installable theme: `theme.ini`, `BananaBoiz.qss`, and the five banana icons |
| `BananaBoiz.zip` | The same folder, zipped for download |
| `source/Imports/Banana Definitions.scss` | The colors and sizes to edit |
| `source/Imports/Base Theme.scss` | Mumble's stylesheet, unchanged (from Mumble v1.5.939) |
| `build.py` | Builds `BananaBoiz/BananaBoiz.qss` from the sources |
| `make_icons.py` | Generates the banana icons |

## License

[WTFPL](LICENSE), the same license as the Mumble theme this is built on: do whatever you want with it.

## Credits

Based on Mumble's default theme ([mumble-voip/mumble](https://github.com/mumble-voip/mumble/tree/v1.5.939/themes/Default)), itself derived from MetroMumble by xPoke and Flat Mumble by xPaw, released under the WTFPL.
