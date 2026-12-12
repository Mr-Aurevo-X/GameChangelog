/**
 * Copyright (C) 2026 Mr-Aurevo-X
 * SPDX-License-Identifier: GPL-3.0-or-later
 *
 * Optional support link (Discord). Donations are voluntary, not a license fee.
 */
(function (global) {
  "use strict";

  const SUPPORT_LINKS = {
    discord: "https://discord.com/users/406891052516114442",
  };

  global.MrAurevoXSupport = {
    SUPPORT_LINKS: SUPPORT_LINKS,
    url: function (kind) {
      const key = String(kind || "").toLowerCase();
      return SUPPORT_LINKS[key] || "";
    },
  };
})(typeof window !== "undefined" ? window : globalThis);
