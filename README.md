# FLOOD INTELLIGENCE

An intermediate-level SYBSc Computer Science educational project demonstrating mathematical flood-risk simulation and Dijkstra route comparison on a synthetic 25 × 25 grid.

## Features
- Flask backend and responsive dark interface.
- User-controlled rainfall, river flow, dam release and simulation duration.
- Weighted normalized flood-risk model and cell-wise synthetic terrain susceptibility.
- ODE-inspired water accumulation model with an exact solution for constant inflow.
- Interactive Leaflet map with a city selector and keyboard location search across India; Pune is the default.
- Selecting a city or searching a place recentres the synthetic 25 × 25 study grid.
- Dijkstra distance-priority and flood-risk-penalized candidate paths.
- Hover/click grid cells for risk values and four risk classes.

## Requirements
Windows 10/11, Python 3.10+, and an internet connection for Leaflet and OpenStreetMap map tiles.

The project includes `gunicorn` for the Render deployment and `requests` for the optional Open-Meteo forecast adapter. The forecast adapter is separate from the manual-input simulation unless it is explicitly connected to the interface.

## Run in VS Code (PowerShell)
Open this folder in VS Code, choose Terminal → New Terminal, then run:

```powershell
python --version
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Open **http://127.0.0.1:5000**. Keep the terminal open while using the app. Alternatively double-click `run_windows.bat`.

## How to use
1. Select a city from the list, or type a city/place in the location search box and press Enter (or click the search icon). Location search is limited to India.
2. Adjust rainfall, river flow, dam release and duration. The overlay refreshes automatically.
3. Click a grid cell on the map to select the start, then click a different cell for the destination.
4. Press **Calculate candidate routes**.
5. Compare the solid blue distance-priority path with the dashed amber risk-penalized path.
6. Use **Clear selection** to begin again.

## Mathematical explanation

### Normalization
Demonstration caps convert different units into dimensionless values in [0,1]:
- `P = min(rainfall / 200, 1)`
- `Q = min(river_flow / 2000, 1)`
- `D = min(dam_release / 1000, 1)`

Inputs above the caps are accepted within API validation limits but saturate at 1 for this index. These caps are illustrative assumptions, not official flood thresholds.

### Weighted flood-risk model
For each grid cell:

`B = 0.40P + 0.30Q + 0.20D + 0.10T`

where `T` is synthetic terrain susceptibility in [0,1]. The duration-dependent water loading is included as:

`R = 100 × min(1, B + 0.10 × A × T)`

where `A` is the normalized accumulation index. The result is clamped to [0,100]. Categories: Low 0–24, Moderate 25–49, High 50–74, Severe 75–100.

### Water accumulation ODE

`dH/dt = I - kH`, with `H(0)=0`, `I=0.40P+0.30Q+0.20D`, and `k=0.18 h⁻¹`.

For constant inflow, the exact solution is:

`H(t) = (I/k)(1 - e^(-kt))`.

### Dijkstra route optimization
Both candidate paths use four-neighbour movement. Distance-priority edge cost is 1. Risk-penalized edge cost is:

`edge cost = 1 + risk(destination cell)/25`.

All edge costs are non-negative, so Dijkstra's algorithm is appropriate. Approximate path distance assumes each abstract grid cell represents 0.5 km.

## Sample Pune demonstration scenarios
These values are illustrative test inputs, not live observations or forecasts.

| Scenario | Rainfall (mm) | River flow (m³/s) | Dam release (m³/s) | Duration (h) |
|---|---:|---:|---:|---:|
| Low-load demo | 10 | 100 | 20 | 3 |
| Heavy-rain demo | 180 | 700 | 100 | 12 |
| High-flow demo | 60 | 1900 | 150 | 8 |
| High-release demo | 40 | 500 | 950 | 6 |

## Testing checklist
- Low rainfall / low river flow: set 10, 100, 20.
- Heavy rainfall: set rainfall to 180.
- High river flow: set river flow to 1900.
- High dam release: set dam release to 950.
- Different start and destination: select two separate map cells and calculate.
- Same start and destination: UI prevents it; API also rejects it.
- Changed inputs: adjust a slider; overlay refreshes and previous paths clear.
- Mobile layout: open the local server on an Android browser; ensure phone and computer are on the same Wi-Fi and use the computer's local IP with port 5000. Allow Python through Windows Firewall on private networks only if prompted.

## API endpoints
- `GET /api/health`
- `POST /api/simulate` JSON: `rainfall`, `river_flow`, `dam_release`, `duration`
- `POST /api/routes` same inputs plus `start` and `destination` objects with `row` and `col`.

## College exhibition presentation
1. Introduce the problem: rainfall, river flow, dam release and local terrain all affect flood exposure.
2. Explain normalization: different units become comparable values between zero and one.
3. Explain the weighted risk equation and why each cell has its own terrain factor.
4. Explain the ODE: inflow adds water while drainage removes a fraction of stored water.
5. Demonstrate map selection and two route calculations.
6. Compare shortest distance with a path that penalizes higher-risk cells.
7. Explain the assumptions and scientific limitations.

## Scientific and emergency-safety limitations
- The 25 × 25 terrain field is synthetic; it is **not** measured Pune elevation or a digital elevation model.
- Rainfall, river flow and dam release are manually controlled demonstration values, not live sensor data or dam telemetry.
- Location search uses OpenStreetMap's Nominatim geocoding service; OpenStreetMap is also the visual basemap. Its roads are not validated as safe rescue roads.
- The simulation grid is an abstract mathematical space. Candidate paths are not real road-network routes or emergency evacuation instructions.
- Cell size (0.5 km), normalization caps and drainage coefficient are illustrative assumptions and require calibration and validation before scientific or operational use.
- **Educational use only. Never use this application for real flood warnings, evacuation, rescue dispatch or emergency decisions. Follow official authorities and emergency services.**


## Road routing extension

The map now requests driving routes from the public OSRM routing demo server using the selected start and destination coordinates. It displays the shortest returned road route and the returned alternative with the lowest weighted cost. The weighted score is:

`weighted_cost = distance_km * (1 + 2 * mean_simulated_risk / 100)`

Mean simulated risk is sampled from the project's synthetic 25 × 25 risk grid along each returned route. This is an educational comparison only. It is not a verified road-flood forecast, live road-closure check, or emergency evacuation recommendation. OSRM alternatives are limited to routes returned by its routing service; the lowest weighted-cost route is only the best among those alternatives. An internet connection is required for road routing.
