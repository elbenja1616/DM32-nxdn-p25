#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the normal DM-32 firmware with the optional APX-inspired UI label.

This wrapper adds only integration/current/apx-ui.patch to the existing
pinned, clean build pipeline. The selected Factory Classic renderer already
contains the APX-like status, channel, digital metadata, RSSI and battery
presentation. No radio behavior or protocol code is changed by this patch.

Usage: python3 tools/build_apx.py [the same options as tools/build_current.py]
Output: build/current/build/dm32/rfoundry_dm32.bin (or the selected --tree).
"""
import build_current

build_current.PATCHES = (*build_current.PATCHES, "apx-ui.patch")
build_current.main()
