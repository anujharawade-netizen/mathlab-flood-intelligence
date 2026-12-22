# FLOOD INTELLIGENCE — Academic Project Notes

**Course:** SYBSc Computer Science  
**Project type:** Mathematical modelling and interactive simulation  
**Default demonstration:** Pune, Maharashtra

## Abstract
FLOOD INTELLIGENCE is an educational browser-based flood-scenario laboratory. It demonstrates weighted normalized risk scoring, spatial matrices, terrain adjustment, numerical time integration, graph routing, sensitivity analysis and a synthetic machine-learning experiment.

## Problem statement
Mathematical methods are easier to understand when learners can manipulate variables and observe how equations and algorithms change outputs. The project links core numerical and computational methods to a simplified urban flood-risk scenario.

## Objectives
- Implement a transparent weighted normalized risk index.
- Represent a study region as a matrix of cells.
- Visualize a synthetic terrain surface and risk overlay.
- Apply Euler integration to an ODE-inspired response.
- Compare Dijkstra paths using distance and risk-penalized costs.
- Demonstrate regression evaluation using synthetic examples.

## Mathematical background
Risk index: `R = 0.40N(P) + 0.30N(Q) + 0.20N(D) + 0.10T(z)`.
Time response: `dH/dt = I − kH`, integrated using Euler's method.
Route edge cost: `C(i,j) = distance(i,j) × [1 + λ × risk(i,j)/100]`.
Sensitivity is evaluated by independently perturbing an input by 10%.

## System architecture
A responsive browser dashboard communicates with a Flask JSON API. The backend validates inputs and calls a NumPy mathematical engine. Leaflet displays the grid on an OpenStreetMap basemap; Plotly renders the synthetic 3D surface and progression chart. scikit-learn is used only for an optional synthetic-data Random Forest demonstration.

## Modules
1. Scenario input and geocoding.
2. Weighted risk-index computation.
3. Spatial matrix and synthetic terrain.
4. Numerical time-response simulation.
5. Dijkstra candidate grid paths.
6. Sensitivity and scenario comparison.
7. Optional regression demonstration.
8. Forecast adapter using Open-Meteo.

## Experimental demonstration
Run the default Pune scenario, record the composite index, then increase rainfall from 65 mm to 150 mm and river-flow scenario input from 650 m³/s to 1,500 m³/s. Compare the score, map colours, progression curve and route exposure. These values are hypothetical demonstration inputs, not present-day Pune measurements.

## Advantages and limitations
The application makes calculations visible and supports repeatable experiments. Its weights, normalization maxima and terrain are illustrative. It has no calibrated hydrological model, measured DEM, real river/dam telemetry, authoritative flood boundaries or verified road network. The ML dataset is synthetic and cannot establish real-world predictive performance.

## Conclusion
The project combines mathematical modelling and software engineering in a practical interactive exhibition. It should be presented as an educational prototype only.

## Safety statement
Never use the displayed score, map or candidate grid routes for real-world emergency decisions. Operational use requires verified hydrological and geographic data, validated hydraulic modelling, road-network information and expert review.


## Road route comparison extension

- OpenStreetMap road data is used by OSRM to return drivable road route geometry, distance, and estimated duration.
- The shortest route is the returned route with minimum road distance.
- For each returned route, the application samples the synthetic flood-risk grid and calculates mean risk.
- Weighted route cost: `C = d × (1 + λR/100)`, where `d` is distance in kilometres, `R` is mean simulated risk (0–100), and `λ = 2` is the risk-importance factor.
- The lowest-cost route is selected from the alternatives supplied by OSRM. It is not guaranteed to be globally optimal for this custom cost because OSRM generates the road alternatives independently of the flood-risk model.
- The road route is not proof of a safe or open road. Live flood sensors, verified road closures, and official emergency information would be required for real-world use.
