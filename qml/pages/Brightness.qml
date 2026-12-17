/*
 * Copyright (C) 2026 - Timo Könnecke <github.com/moWerk>
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program. If not, see <http://www.gnu.org/licenses/>.
 */

import QtQuick 2.6
import org.nemomobile.systemsettings 1.0

// Full brightness while the app runs, the user's brightness back when it closes. Not in the
// Jolla Store build: the store refuses org.nemomobile.systemsettings, so that build installs
// store/Brightness.qml, an empty item, in this file's place.
Item {
    id: keeper

    property int startBrightness: -1

    Component.onDestruction: {
        if (startBrightness !== -1)
            displaySettings.brightness = startBrightness
    }

    DisplaySettings {
        id: displaySettings
        onBrightnessChanged: {
            if (keeper.startBrightness !== -1) return
            keeper.startBrightness = brightness
            brightness = maximumBrightness
        }
    }
}
