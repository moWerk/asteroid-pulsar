# Jolla Store listing: Pulsar

In the order of the Harbour form. Text fields are plain text.

## Title (6/30)

Pulsar

## Description (DRAFT, the author edits)

A screen strobe, ported from the AsteroidOS smartwatch app.

Tap the round button and the whole screen flashes at the rate you set, from 1 to 25 flashes per second; the readout shows it in RPM. Drag along the running strobe to change the rate, double tap to stop it.

Use it to check the speed of a turntable, a fan or a wheel, as a beacon, or for a bit of fun. The screen stays on while the strobe runs.

Warning: flashing light can trigger seizures in people with photosensitive epilepsy.

Open source (GPL-3.0): github.com/moWerk/asteroid-pulsar
The SailfishOS port was written with an AI assistant, directed and tested by the author. Details in the repository.

## Summary (DRAFT)

A full screen strobe from 1 to 25 Hz, set with a slider or a drag.

## Recent changes (DRAFT)

First release in the Jolla Store.

## Category

Utilities

## Binaries

The store build, not the GitHub release asset (that one also sets the brightness, which the
store refuses): /srv/build/sailfish-sdk/out/keep/pulsar-store-1.3.0/harbour-asteroid-pulsar-1.3.0-1.noarch.rpm
(built with `mb2 -t SailfishOS-5.1.0.11-aarch64 build -- --with store` from d1512a7; passed rpmvalidation on
the SailfishOS-5.1.0.11-aarch64 target, 2026-12-17)

## Device type

Phone (tested on the Jolla Phone 2026)

## Icon (172x172 png)

https://raw.githubusercontent.com/moWerk/asteroid-pulsar/sailfishos/store/icon-172x172.png

## Screenshots (1 to 3, at least 1080 px wide)

1. https://raw.githubusercontent.com/moWerk/asteroid-pulsar/sailfishos/store/screenshot-strobe-1080x2378.jpg

Taken by the author on the Jolla Phone 2026 (1032 x 2272, 2026-12-17): the strobe page at
10 Hz (600 RPM). Scaled by 1.047 to the 1080 px width the form asks for.

## Cover image (1080x540)

https://raw.githubusercontent.com/moWerk/asteroid-pulsar/sailfishos/store/cover-1080x540.jpg

The author's image (made with Grok, 1408 x 1408): a phone with a bright screen on a dark
table, bokeh lights behind. Cropped to a 1408 x 704 band from y = 470, scaled to 1080 x 540.
