import datetime, re, urllib.request

url = "https://github.com/users/noureddine1726/contributions"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(req).read().decode("utf-8")

days = []
for tag in re.findall(r'<td[^>]*data-date="[^"]+"[^>]*>', html):
    d = re.search(r'data-date="([^"]+)"', tag)
    lvl = re.search(r'data-level="(\d)"', tag)
    if d and lvl:
        days.append((d.group(1), int(lvl.group(1))))

days.sort(key=lambda x: x[0])

COLORS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]
weeks, current = [], []
for date_str, lvl in days:
    wd = (datetime.date.fromisoformat(date_str).weekday() + 1) % 7
    if wd == 0 and current:
        weeks.append(current)
        current = []
    current.append((wd, lvl))
if current:
    weeks.append(current)

real_rects = []
for w_idx, week in enumerate(weeks[-53:]):
    x = 15 + w_idx * 15
    for wd, lvl in week:
        if lvl > 0:
            y = 15 + wd * 15
            real_rects.append(f'    <rect x="{x}" y="{y}" width="12" height="12" rx="2.5" fill="{COLORS[lvl]}"/>')

real_layer = "\n".join(real_rects)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 825 135" width="100%">
  <defs>
    <pattern id="grid" width="15" height="15" patternUnits="userSpaceOnUse">
      <rect width="12" height="12" rx="2.5" fill="#161b22"/>
    </pattern>
    <rect id="c" width="12" height="12" rx="2.5"/>
    <g id="L-N">
      <use href="#c" x="0" y="0"/><use href="#c" x="0" y="15"/><use href="#c" x="0" y="30"/><use href="#c" x="0" y="45"/><use href="#c" x="0" y="60"/><use href="#c" x="0" y="75"/><use href="#c" x="0" y="90"/>
      <use href="#c" x="15" y="15"/><use href="#c" x="15" y="30"/>
      <use href="#c" x="30" y="45"/><use href="#c" x="30" y="60"/>
      <use href="#c" x="45" y="0"/><use href="#c" x="45" y="15"/><use href="#c" x="45" y="30"/><use href="#c" x="45" y="45"/><use href="#c" x="45" y="60"/><use href="#c" x="45" y="75"/><use href="#c" x="45" y="90"/>
    </g>
    <g id="L-O">
      <use href="#c" x="0" y="15"/><use href="#c" x="0" y="30"/><use href="#c" x="0" y="45"/><use href="#c" x="0" y="60"/><use href="#c" x="0" y="75"/>
      <use href="#c" x="15" y="0"/><use href="#c" x="15" y="90"/>
      <use href="#c" x="30" y="0"/><use href="#c" x="30" y="90"/>
      <use href="#c" x="45" y="15"/><use href="#c" x="45" y="30"/><use href="#c" x="45" y="45"/><use href="#c" x="45" y="60"/><use href="#c" x="45" y="75"/>
    </g>
    <g id="L-U">
      <use href="#c" x="0" y="0"/><use href="#c" x="0" y="15"/><use href="#c" x="0" y="30"/><use href="#c" x="0" y="45"/><use href="#c" x="0" y="60"/><use href="#c" x="0" y="75"/>
      <use href="#c" x="15" y="90"/><use href="#c" x="30" y="90"/>
      <use href="#c" x="45" y="0"/><use href="#c" x="45" y="15"/><use href="#c" x="45" y="30"/><use href="#c" x="45" y="45"/><use href="#c" x="45" y="60"/><use href="#c" x="45" y="75"/>
    </g>
    <g id="L-R">
      <use href="#c" x="0" y="0"/><use href="#c" x="0" y="15"/><use href="#c" x="0" y="30"/><use href="#c" x="0" y="45"/><use href="#c" x="0" y="60"/><use href="#c" x="0" y="75"/><use href="#c" x="0" y="90"/>
      <use href="#c" x="15" y="0"/><use href="#c" x="15" y="45"/>
      <use href="#c" x="30" y="0"/><use href="#c" x="30" y="45"/><use href="#c" x="30" y="60"/>
      <use href="#c" x="45" y="15"/><use href="#c" x="45" y="30"/><use href="#c" x="45" y="75"/><use href="#c" x="45" y="90"/>
    </g>
    <g id="L-E">
      <use href="#c" x="0" y="0"/><use href="#c" x="0" y="15"/><use href="#c" x="0" y="30"/><use href="#c" x="0" y="45"/><use href="#c" x="0" y="60"/><use href="#c" x="0" y="75"/><use href="#c" x="0" y="90"/>
      <use href="#c" x="15" y="0"/><use href="#c" x="15" y="45"/><use href="#c" x="15" y="90"/>
      <use href="#c" x="30" y="0"/><use href="#c" x="30" y="45"/><use href="#c" x="30" y="90"/>
      <use href="#c" x="45" y="0"/><use href="#c" x="45" y="90"/>
    </g>
    <g id="L-D">
      <use href="#c" x="0" y="0"/><use href="#c" x="0" y="15"/><use href="#c" x="0" y="30"/><use href="#c" x="0" y="45"/><use href="#c" x="0" y="60"/><use href="#c" x="0" y="75"/><use href="#c" x="0" y="90"/>
      <use href="#c" x="15" y="0"/><use href="#c" x="15" y="90"/>
      <use href="#c" x="30" y="0"/><use href="#c" x="30" y="90"/>
      <use href="#c" x="45" y="15"/><use href="#c" x="45" y="30"/><use href="#c" x="45" y="45"/><use href="#c" x="45" y="60"/><use href="#c" x="45" y="75"/>
    </g>
    <g id="L-I">
      <use href="#c" x="0" y="0"/><use href="#c" x="0" y="90"/>
      <use href="#c" x="15" y="0"/><use href="#c" x="15" y="15"/><use href="#c" x="15" y="30"/><use href="#c" x="15" y="45"/><use href="#c" x="15" y="60"/><use href="#c" x="15" y="75"/><use href="#c" x="15" y="90"/>
      <use href="#c" x="30" y="0"/><use href="#c" x="30" y="90"/>
    </g>
    <style>
      .layer-name {{ fill: #FF9900; animation: showName 8s ease-in-out infinite; }}
      .layer-real {{ animation: showReal 8s ease-in-out infinite; }}
      @keyframes showName {{
        0%, 38%   {{ opacity: 1; }}
        48%, 88%  {{ opacity: 0; }}
        98%, 100% {{ opacity: 1; }}
      }}
      @keyframes showReal {{
        0%, 38%   {{ opacity: 0; }}
        48%, 88%  {{ opacity: 1; }}
        98%, 100% {{ opacity: 0; }}
      }}
    </style>
  </defs>
  <rect width="825" height="135" rx="12" fill="#0d1117"/>
  <rect x="15" y="15" width="795" height="105" fill="url(#grid)"/>
  <g class="layer-real">
{real_layer}
  </g>
  <g class="layer-name" transform="translate(0, 15)">
    <use href="#L-N" x="45"/><use href="#L-O" x="120"/><use href="#L-U" x="195"/>
    <use href="#L-R" x="270"/><use href="#L-E" x="345"/><use href="#L-D" x="420"/>
    <use href="#L-D" x="495"/><use href="#L-I" x="570"/><use href="#L-N" x="630"/><use href="#L-E" x="705"/>
  </g>
</svg>'''

with open("assets/graph-name.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("Fixed! Days loaded:", len(days))
