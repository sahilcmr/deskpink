"""Desk Pink line icons. 24 x 24 grid, square caps, mitred corners, no fills, no rounded corners.
Draw with icon(name, size, color, stroke). The stroke stays at `stroke` px at any size."""

ICONS = {
 "desk":      '<path d="M3 7.5h18v3H3z"/><path d="M5.5 10.5V19M18.5 10.5V19"/>',
 "plan":      '<path d="M3.5 3.5h17v17h-17z"/><path d="M3.5 11.5h7v9M14.5 3.5v5h6"/>',
 "door":      '<path d="M3 20.5h18"/><path d="M6 20.5V3.5h12v17"/><path d="M14.5 11.5v2"/>',
 "document":  '<path d="M5.5 3.5h9l4 4v13h-13z"/><path d="M14.5 3.5v4h4"/><path d="M8.5 12h7M8.5 15.5h7"/>',
 "contract":  '<path d="M5.5 3.5h9l4 4v13h-13z"/><path d="M14.5 3.5v4h4"/><path d="M8.5 10h4"/><path d="M8.5 16.5l2-2 2 2 2-2 1 1"/>',
 "key":       '<path d="M4 13.5h7v7H4z"/><path d="M11 13.5l9-9M16.5 8l2.5 2.5M14 10.5l1.8 1.8"/>',
 "calendar":  '<path d="M4 5.5h16v15H4z"/><path d="M4 9.5h16M8 3v4.5M16 3v4.5"/><path d="M8 13h2v2H8zM14 13h2v2h-2z"/>',
 "renew":     '<path d="M19.5 10.5A7.5 7.5 0 0 0 6 7"/><path d="M5 3.5V8h4.5"/><path d="M4.5 13.5A7.5 7.5 0 0 0 18 17"/><path d="M19 20.5V16h-4.5"/>',
 "cash":      '<path d="M3 6.5h18v11H3z"/><path d="M9.5 9.5h5v5h-5z"/><path d="M6 9.5v5M18 9.5v5"/>',
 "person":    '<path d="M8.5 4h7v7h-7z"/><path d="M4.5 20.5l1.5-6h12l1.5 6"/>',
 "chat":      '<path d="M3.5 4.5h17v11h-9l-5 4v-4h-3z"/><path d="M8 10h.5M12 10h.5M16 10h.5"/>',
 "mail":      '<path d="M3 5.5h18v13H3z"/><path d="M3 6l9 7 9-7"/>',
 "globe":     '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17"/><path d="M12 3.5c2.3 2.4 3.5 5.2 3.5 8.5s-1.2 6.1-3.5 8.5c-2.3-2.4-3.5-5.2-3.5-8.5s1.2-6.1 3.5-8.5z"/>',
 "shield":    '<path d="M12 3l7.5 3v6c0 4.2-3 7.4-7.5 9-4.5-1.6-7.5-4.8-7.5-9V6z"/><path d="M8.8 12l2.2 2.2 4.2-4.4"/>',
 "id":        '<path d="M3 5.5h18v13H3z"/><path d="M6.5 8.5h4v4h-4z"/><path d="M5.5 15.5h6M14 9.5h4.5M14 13h3"/>',
 "stamp":     '<path d="M9.5 3.5h5v4l-1 3.5h-3l-1-3.5z"/><path d="M4.5 11h15v4.5h-15z"/><path d="M6 19.5h12"/>',
 "pin":       '<path d="M12 21L6.4 13.2a6.6 6.6 0 1 1 11.2 0z"/><path d="M10.5 8h3v3h-3z"/>',
 "clock":     '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5h4"/>',
 "out":       '<path d="M4 4h16v16H4z"/><path d="M7.5 12h9"/>',
 "check":     '<path d="M4 4h16v16H4z"/><path d="M8 12.2l2.8 2.8 5.2-5.6"/>',
 "receipt":   '<path d="M6 3.5h12v17l-2-1.5-2 1.5-2-1.5-2 1.5-2-1.5-2 1.5z"/><path d="M9 8h6M9 11.5h6M9 15h3.5"/>',
 "briefcase": '<path d="M3.5 7.5h17v12h-17z"/><path d="M9 7.5v-3h6v3"/><path d="M3.5 12.5h17"/>',
 "bell":      '<path d="M6 17V10.5a6 6 0 0 1 12 0V17l1.5 1.5h-15z"/><path d="M10 21h4"/>',
 "building":  '<path d="M5 20.5v-17h10v17"/><path d="M15 9h4v11.5"/><path d="M3 20.5h18"/><path d="M8 7.5h4M8 11h4M8 14.5h4"/>',
 "users":     '<path d="M6.5 5h5v5h-5z"/><path d="M3 20l1-5.5h10l1 5.5"/><path d="M15 5h3.5v5H15M17 14.5h2.5l1 5.5"/>',
 "box":       '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
 "sign":      '<path d="M4 4h16v8.5H4z"/><path d="M8 12.5v8M16 12.5v8M7.5 8.2h9"/>',
 "link":      '<path d="M10 7.5l2.5-2.5h0a3.6 3.6 0 0 1 5 5L15 12.5"/><path d="M14 16.5L11.5 19a3.6 3.6 0 0 1-5-5L9 11.5"/><path d="M9.5 14.5l5-5"/>',
 "alert":     '<path d="M12 3.5l9 16.5H3z"/><path d="M12 10v5M12 17v.6"/>',
 "exit":      '<path d="M13.5 4h-9v16h9"/><path d="M9.5 12h11M17 8.5l3.5 3.5-3.5 3.5"/>',
 "pen":       '<path d="M4 20l1.2-4.4L16 4.8l3.2 3.2L8.4 18.8z"/><path d="M13.8 7l3.2 3.2"/><path d="M4 20h16"/>',
 "send":      '<path d="M20.5 3.5L10.5 13.5"/><path d="M20.5 3.5l-6.5 17-3.5-7-7-3.5z"/>',
 "layers":    '<path d="M12 4l8.5 4.5L12 13 3.5 8.5z"/><path d="M3.5 12.5L12 17l8.5-4.5M3.5 16.5L12 21l8.5-4.5"/>',
 "arrow":     '<path d="M4 12h16M14 6l6 6-6 6"/>',
 "plus":      '<path d="M12 5v14M5 12h14"/>',
}

# Small accent for each icon (a dot or a short mark), drawn filled in the accent colour when icon(..., accent=PINK).
ACCENTS = {
 "calendar": '<rect x="13.6" y="12.6" width="2.8" height="2.8"/>',
 "clock":    '<circle cx="12" cy="12" r="1.7"/>',
 "stamp":    '<circle cx="12" cy="13.25" r="1.35"/>',
 "pin":      '<rect x="10.4" y="7.9" width="3.2" height="3.2"/>',
 "contract": '<circle cx="16.6" cy="15.4" r="1.3"/>',
 "document": '<circle cx="16" cy="18" r="1.25"/>',
 "renew":    '<circle cx="12" cy="12" r="1.6"/>',
 "shield":   '<circle cx="12" cy="7.2" r="1.2"/>',
 "receipt":  '<circle cx="14.6" cy="15" r="1.2"/>',
 "exit":     '<circle cx="8" cy="12" r="1.5"/>',
 "chat":     '<circle cx="12.25" cy="10" r="1.45"/>',
 "person":   '<rect x="10.7" y="6.2" width="2.6" height="2.6"/>',
 "mail":     '<circle cx="12" cy="13" r="1.45"/>',
 "globe":    '<circle cx="12" cy="12" r="1.6"/>',
 "send":     '<circle cx="10.5" cy="13.5" r="1.4"/>',
 "check":    '<circle cx="17" cy="7" r="1.3"/>',
 "building": '<rect x="16" y="12.3" width="2" height="2"/>',
 "id":       '<rect x="7.4" y="9.4" width="2.2" height="2.2"/>',
 "pen":      '<circle cx="5.6" cy="18.4" r="1.2"/>',
 "box":      '<circle cx="12" cy="12" r="1.5"/>',
 "briefcase":'<rect x="11" y="11.5" width="2" height="2"/>',
 "users":    '<rect x="7.9" y="6.4" width="2.2" height="2.2"/>',
 "door":     '<rect x="13.9" y="11.3" width="1.4" height="2.4"/>',
}

def icon(name, size=24, color="currentColor", stroke=1.0, cls="ic", style="", accent=None):
    sw = stroke * 24 / size
    acc = f'<g fill="{accent}" stroke="none">{ACCENTS[name]}</g>' if accent and name in ACCENTS else ""
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw:.2f}" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="8" style="{style}">{ICONS[name]}{acc}</svg>')
