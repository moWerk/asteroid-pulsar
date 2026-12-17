# Changelog

What each SailfishOS version of Pulsar brought, newest first. The
AsteroidOS watch app it was ported from is on the `main` branch; the
`sailfishos` branch is the port. Tags are `sfos-v<version>`; versions
without a tag were not released.

## Unreleased

- A Jolla Store build (`mb2 build -- --with store`) without the brightness
  control, which the store does not allow; it installs `store/Brightness.qml`,
  an empty item, in place of `qml/pages/Brightness.qml`. The GitHub build
  still raises the brightness while the app runs.

On screen:
- A double tap stops the running strobe. A single tap did, and so did
  holding or turning the phone in the hand.

Under the hood:
- The drag on the running strobe takes the rate limits from the slider,
  so 1 and 25 Hz are written once.
- The .desktop comment says the brightness is raised while the app runs,
  not only while it strobes; the .ts points at the page's current file.
- `tests/test_static.py`: qmllint, the Qt 5.6 syntax traps, the
  translation file, licence headers, packaging names and the README's
  install line against the spec (`python3 -m pytest -q tests/`).
- README Credits section, this changelog, and the review hints brought up
  to date.

## 1.2.0 (2026-10-17, not tagged)

- A SailfishOS page with Silica's own controls instead of the watch
  interface: the ambience shows through, a page header, the RPM readout in
  theme font and colour, a round start button in theme colours and a
  Silica slider for 1 to 25 Hz. Prompted by forum user nthn.
- The cover shows the flash glyph and the rate.
- The strobe stops when the app leaves the screen.
- The watch stand-ins and the `qt5-qtgraphicaleffects` dependency are
  gone. Lost from the watch version: the button growing into the strobe.

## 1.1.0 (2026-10-06, sfos-v1.1.0)

- Pure QML: the system's `sailfish-qml` launcher runs the app, so one
  `noarch` package serves aarch64, 32 bit ARM and x86, SailfishOS 3.4 to
  5.1. Suggested by app developer poetaster.
- xz payload, because rpm on SailfishOS 3.4 cannot unpack zstd.

## 1.0.1 (2026-10-05, sfos-v1.0.1)

- Round launcher icon, built like the stock Clock and Browser icons.

## 1.0.0 (2026-10-05, sfos-v1.0.0)

- First SailfishOS build: the watch QML with versioned imports for
  Qt 5.6, stand-ins for the AsteroidOS controls, a live cover, the
  brightness raised to maximum while the app runs.
