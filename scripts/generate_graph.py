import json
import os
import urllib.request

USERNAME = "noureddine1726"
TOKEN = os.environ["GITHUB_TOKEN"]

query = """
query($user: String!) {
  user(login: $user) {
    contributionsCollection {
      contributionCalendar {
        weeks {
          contributionDays {
            contributionLevel
            weekday
          }
        }
      }
    }
  }
}
"""

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": query, "variables": {"user": USERNAME}}).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "User-Agent": "github-profile-graph-generator",
    },
)

with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))

weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]

COLORS = {
    "NONE": "#161b22",
    "FIRST_QUARTILE": "#0e4429",
    "SECOND_QUARTILE": "#006d32",
    "THIRD_QUARTILE": "#26a641",
    "FOURTH_QUARTILE": "#39d353",
}

real_rects = []
for w_idx, week in enumerate(weeks[-53:]):
    x = 15 + w_idx * 15
    for day in week["contributionDays"]:
        y = 15 + day["weekday"] * 15
        color = COLORS.get(day["contributionLevel"], "#161b22")
        real_rects.append(f'    <rect x="{x}" y="{y}" width="12" height="12" rx="2.5" fill="{color}"/>')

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
      .layer-name {{
        fill: #FF9900;
        animation: showName 8s ease-in-out infinite;
      }}
      .layer-real {{
        animation: showReal 8s ease-in-out infinite;
      }}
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

  <!-- Layer 1: Real GitHub Contributions -->
  <g class="layer-real">
{real_layer}
  </g>

  <!-- Layer 2: NOUREDDINE -->
  <g class="layer-name" transform="translate(0, 15)">
    <use href="#L-N" x="60"/>
    <use href="#L-O" x="135"/>
    <use href="#L-U" x="210"/>
    <use href="#L-R" x="285"/>
    <use href="#L-E" x="360"/>
    <use href="#L-D" x="435"/>
    <use href="#L-D" x="510"/>
    <use href="#L-I" x="585"/>
    <use href="#L-N" x="645"/>
    <use href="#L-E" x="720"/>
  </g>
</svg>
'''

with open("assets/graph-name.svg", "w", encoding="utf-8") as f:
    f.write(svg)
