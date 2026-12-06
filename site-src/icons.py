# Duotone service icons (24x24). 'f' = soft filled shape, 's' = strokes on top.
F = 'fill="currentColor" fill-opacity=".22" stroke="none"'
SVC = {
 'gst-registration': f'<path {F} d="M4 10h16v10H4z"/><path d="M3 10 5 4h14l2 6"/><path d="M3 10h18"/><path d="M5 10v10h14V10"/><path d="M9 20v-5h6v5"/><path d="M3 10c0 1.7 1.3 2.5 3 2.5S9 11.7 9 10c0 1.7 1.3 2.5 3 2.5s3-.8 3-2.5c0 1.7 1.3 2.5 3 2.5s3-.8 3-2.5"/>',
 'gst-return': f'<path {F} d="M6 3h12v18l-2-1.4-2 1.4-2-1.4-2 1.4-2-1.4L6 21z"/><path d="M6 3h12v18l-2-1.4-2 1.4-2-1.4-2 1.4-2-1.4L6 21z"/><path d="M9.5 8h5M9.5 10.5h5M12.5 8c1.5 0 1.5 5-2.5 5l3.5 3.5"/>',
 'gst-annual-return': f'<rect {F} x="3" y="5" width="18" height="16" rx="2"/><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="m8.5 15 2.5 2.5 4.5-4.5"/>',
 'gst-changes-and-notices': f'<path {F} d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="M12 8v5M12 16h.01"/>',
 'e-way-bill': f'<path {F} d="M2 6h12v10H2z"/><path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/>',
 'itr-filing': f'<path {F} d="M6 3h8l4 4v14H6z"/><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="M9.5 11h5M9.5 13.5h5M12.5 11c1.5 0 1.5 5-2.5 5l3 3"/>',
 'tds-return': f'<path {F} d="M6 3h8l4 4v14H6z"/><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><path d="m9 17 6-6"/><circle cx="9.5" cy="11.5" r="1"/><circle cx="14.5" cy="16.5" r="1"/>',
 'bookkeeping': f'<path {F} d="M5 4h12a2 2 0 0 1 2 2v14H7a2 2 0 0 1-2-2z"/><path d="M5 18V6a2 2 0 0 1 2-2h12v14H7a2 2 0 0 0-2 2 2 2 0 0 0 2 2h12"/><path d="M9 8h6M9 11h6M9 14h3"/>',
 'udyam-registration': f'<path {F} d="M3 21V11l5 3V11l5 3V7l8-3v17z"/><path d="M3 21V11l5 3V11l5 3V7l8-3v17z"/><path d="M2 21h20M15 12h2M15 16h2"/>',
 'project-report': f'<rect {F} x="3" y="3" width="18" height="18" rx="2"/><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 17v-4M11 17V9M15 17v-6"/><path d="m7 10 4-3 3 2 4-3"/>',
 'loan-assistance': f'<path {F} d="M3 9h18v3H3z"/><path d="m3 9 9-5 9 5M3 9h18"/><path d="M5 12v6M9.5 12v6M14.5 12v6M19 12v6M3 21h18"/>',
 'pan-card': f'<rect {F} x="2.5" y="5" width="19" height="14" rx="2"/><rect x="2.5" y="5" width="19" height="14" rx="2"/><circle cx="8.5" cy="11" r="2"/><path d="M5.5 16c.6-1.4 1.7-2.2 3-2.2s2.4.8 3 2.2M14 10h4.5M14 13h3.5"/>',
 'passport': f'<rect {F} x="5" y="2.5" width="14" height="19" rx="2"/><rect x="5" y="2.5" width="14" height="19" rx="2"/><circle cx="12" cy="10" r="3.5"/><path d="M8.5 10h7M12 6.5c1 1 1.4 2.2 1.4 3.5s-.4 2.5-1.4 3.5c-1-1-1.4-2.2-1.4-3.5s.4-2.5 1.4-3.5M9 17.5h6"/>',
 'driving-licence': f'<path {F} d="M4 12.5 6.5 7h11l2.5 5.5V17H4z"/><path d="M4 12.5 6.5 7h11l2.5 5.5V17H4zM4 12.5h16"/><path d="M6 17v2M18 17v2"/><circle cx="7.5" cy="14.5" r=".9"/><circle cx="16.5" cy="14.5" r=".9"/>',
 'voter-id': f'<path {F} d="M4 11h16v9H4z"/><path d="M4 11h16v9H4z"/><path d="M8 11V5h8v6"/><path d="m10 8 1.5 1.5L14 7"/><path d="M8 15h8"/>',
 'ration-card': f'<path {F} d="M5 8h14l-1.5 12h-11z"/><path d="M5 8h14l-1.5 12h-11z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/><path d="M12 11v6M9.5 14h5"/>',
 'ayushman-and-e-shram': f'<path {F} d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M12 9.5v5M9.5 12h5"/>',
 'traffic-challan': f'<rect {F} x="8" y="2.5" width="8" height="19" rx="3"/><rect x="8" y="2.5" width="8" height="19" rx="3"/><circle cx="12" cy="7" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="12" cy="17" r="1.6"/><path d="M8 7H5M8 12H5M19 7h-3M19 12h-3"/>',
 'govt-job-form': f'<rect {F} x="3" y="7" width="18" height="13" rx="2"/><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 12.5h18M12 11v3"/>',
 'admission-exam-form': f'<path {F} d="m2 9 10-5 10 5-10 5z"/><path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5M22 9v6"/>',
 'scholarship': f'<circle {F} cx="12" cy="9" r="6"/><circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/><path d="m12 6 1 2 2.2.3-1.6 1.5.4 2.2-2-1-2 1 .4-2.2L8.8 8.3 11 8z"/>',
 'resume-and-biodata': f'<path {F} d="M6 3h8l4 4v14H6z"/><path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/><circle cx="12" cy="11" r="2"/><path d="M9 17c.5-1.5 1.6-2.3 3-2.3s2.5.8 3 2.3"/>',
 'complaints-and-certificates': f'<path {F} d="M4 10v4h3l6 4V6l-6 4z"/><path d="M4 10v4h3l6 4V6l-6 4z"/><path d="M16.5 9a4 4 0 0 1 0 6M19 7a7 7 0 0 1 0 10"/>',
}
# tile colours per category: (background, icon colour)
TINT = {'gst': ('#E8F0FF', '#0657D9'), 'itax': ('#E6F6EC', '#11793B'), 'loan': ('#FFF3DC', '#A45A00'),
        'docs': ('#E4F5F7', '#0B7285'), 'forms': ('#FFEDEA', '#C2410C'), 'other': ('#EEF0F4', '#334155')}
def svc_icon(slug, cat):
    bg, fg = TINT.get(cat, TINT['other'])
    return (f'<span class="ic" style="background:{bg};color:{fg}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SVC[slug]}</svg></span>')
