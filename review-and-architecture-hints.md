# Review and architecture hints: Pulsar for SailfishOS

For anyone reviewing the `sailfishos` branch: where the code comes from, how it is laid out, what is worth reading and what is boilerplate.

## Where the code comes from

The app is the AsteroidOS watch app on `main`. This branch forks from it at `a7b9339`, and its commits are the SailfishOS port. The reliable view of what the port changed:

    git diff a7b9339 sailfishos -- qml src rpm '*.pro' '*.desktop'

Since the 1.2.0 rewrite the QML carries no `SailfishOS:` markers; the whole branch is the port. Each commit message says what changed, why, and what was not checked, and ends with an LLMGD line grading it.

Up to 1.1.0 the watch QML ran inside a Silica page through small stand-ins for the AsteroidOS controls; 1.2.0 replaced them with Silica's own components.

The port was written by an LLM (Claude), directed and tested by the author, who has not read the code. Everything here is a prototype until a reviewer owns it. That is the point of this file.

## Architecture

- `qml/harbour-asteroid-pulsar.qml`: the Silica `ApplicationWindow`. It holds the rate and the on/off state, stops the strobe when the app leaves the screen, and draws the cover (flash glyph and rate).
- `qml/pages/StrobePage.qml` (about 210 lines): a Silica `Page`. Header, RPM readout, start button, rate `Slider` (1 to 25 Hz); the full-screen strobe with tap to stop and drag to adjust. It keeps the display on while the strobe runs.
- `qml/pages/Brightness.qml`: full brightness while the app runs, restored in `Component.onDestruction` (`org.nemomobile.systemsettings`); replaced by `store/Brightness.qml`, an empty item, in the Jolla Store build.
- `qml/images/`: the flash glyph (ionicons, MIT), tinted by `HighlightImage`.
- Packaging: pure QML, no binary. `Exec=sailfish-qml harbour-asteroid-pulsar` (package `libsailfishapp-launcher`), the `.pro` is `TEMPLATE = aux` with plain `INSTALLS`, and the spec is `BuildArch: noarch` with an xz payload (rpm 4.14 on SailfishOS 3.4 can not unpack the zstd of newer SDKs).

## Read these first

1. `StrobePage.qml`: how the flash timing is driven. A QML `Timer` and the frame rate limit how precise the strobe can be. The readout does claim more than the display gives: at 25 Hz the half period is 20 ms, 1.2 frames at 60 Hz, so the flash phases alternate between one and two frames, while the label shows `hz * 60` RPM as an exact integer.
2. The brightness handling in `Brightness.qml`.

## Skim

Icons, translations, packaging.

- `translations/harbour-asteroid-pulsar.ts` is the id based source of the English texts (one id); the build makes the English `.qm` from it.
- `i18n/*.ts` (de, en_GB, es, fr, it) are the watch app's Weblate files. They are not in `TRANSLATIONS` and are not installed; nobody has read them against the SailfishOS texts.

## Worth questioning

- The brightness is restored only on a clean exit (`Component.onDestruction`). If the app is killed, the display stays at maximum. Restoring it whenever the app leaves the screen would cover a kill in the background, but changes what the user sees (the home screen is no longer at full brightness while Pulsar is open in the background), so it waits for the author's decision.
- `org.nemomobile.systemsettings` is refused by the Jolla Store, so the store build (`mb2 build -- --with store`) installs `store/Brightness.qml`, an empty item, in place of `qml/pages/Brightness.qml` and drops the systemsettings requirement. The GitHub build keeps the brightness.

## How it was tested

The author used the strobe on a Jolla C2 (SailfishOS 5.1) and set the spacing of 1.2.0 there; that version was not checked on the Jolla Tablet (4.6) or the Jolla 1 (3.4), where `HighlightImage.color` and `Theme.startDragDistance` still need a look. 1.1.0, the same app with the watch interface, was installed and started without QML warnings on all three. The checks of each version are in its commit message and README section.

`tests/test_static.py` reads the sources without building: qmllint, the Qt 5.6 syntax traps, the `.ts` against the `qsTrId` calls, licence headers, the packaging names and the README's install line against the spec. Run it with `python3 -m pytest -q tests/`.
