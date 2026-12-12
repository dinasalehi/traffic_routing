# Traffic Routing: Speed Forecasting and Shortest-Path Search on METR-LA

Predict short-term traffic speed on Los Angeles highways with machine learning, then feed the predictions into graph search algorithms (Dijkstra, A\*, Greedy) to find the fastest route between two sensors.

> **Status:** work in progress. Sections marked `TODO` are filled in as results become available.

## Overview

The project connects two areas that are usually taught separately:

1. **Regression:** forecast the speed at each sensor 15, 30 and 60 minutes ahead.
2. **Search:** build a road graph whose edge weights are *predicted travel times*, then compare Dijkstra, A\* and Greedy best-first search on it.

The output of the forecasting model is used directly as the cost function of the search, so better forecasts lead to better routes.

## Dataset

- **METR-LA:** speed readings from 207 loop detectors on Los Angeles County highways, recorded every 5 minutes (starting 2012-03-01).
- Source: the [DCRNN repository](https://github.com/liyaguang/DCRNN) (`data/` and `data/sensor_graph/`).
- In this data, a value of `0` means a **missing reading**, not a speed of zero. These values are replaced with `NaN` and interpolated.

The data files are not stored in this repository. See [Setup](#setup).

## Method

### 1. Data preparation
- Parse the time index, treat zeros as missing, interpolate gaps.
- Split **chronologically** (70% train / 10% validation / 20% test). No shuffling, to avoid leaking the future into training.

### 2. Forecasting (regression)
- Features: speed at several earlier time steps (lags), hour of day, day of week, sensor id.
- Target: speed 15, 30 and 60 minutes ahead.
- Models: historical-average baseline, Ridge regression, **Random Forest**, **XGBoost**.
- Metrics: MAE, RMSE, MAPE.

### 3. Graph construction
- Each sensor is a node. Edges come from the road distances between sensors.
- Edge weight = distance / predicted speed (estimated travel time).

### 4. Route search
- **Dijkstra:** reference solution (always optimal).
- **A\*:** heuristic = haversine distance / maximum speed (admissible, so A\* is also optimal).
- **Greedy best-first:** follows the heuristic only, fast but not guaranteed optimal.
- Compared on random origin/destination pairs by path cost, nodes expanded and runtime.

## Results

### Forecasting

| Model | Horizon | MAE | RMSE | MAPE |
|-------|---------|-----|------|------|
| Historical average | 15 min | TODO | TODO | TODO |
| Ridge | 15 min | TODO | TODO | TODO |
| Random Forest | 15 min | TODO | TODO | TODO |
| XGBoost | 15 min | TODO | TODO | TODO |

(Same table for 30 and 60 minutes: TODO)

### Route search

| Algorithm | Avg. path cost | Avg. nodes expanded | Avg. runtime | Optimal in |
|-----------|----------------|---------------------|--------------|------------|
| Dijkstra | TODO | TODO | TODO | TODO |
| A\* | TODO | TODO | TODO | TODO |
| Greedy | TODO | TODO | TODO | TODO |

### Map

TODO: add a screenshot of the routes drawn on the map (`results/map.png`).

## Project structure

```
traffic_routing/
├── data/              # raw data (not tracked by git)
├── notebooks/
│   ├── 01_eda.ipynb          # exploration, missing values, daily/weekly patterns
│   ├── 02_modeling.ipynb     # features, baselines, Random Forest, XGBoost
│   └── 03_routing_experiments.ipynb
├── src/
│   ├── data.py        # loading, cleaning, splitting
│   ├── forecast.py    # features, models, metrics
│   ├── graph.py       # haversine, graph construction
│   └── search.py      # Dijkstra, A*, Greedy
├── tests/             # pytest tests
├── requirements.txt
├── LICENSE
└── README.md
```

## Setup

```bash
git clone https://github.com/dinasalehi/traffic_routing.git
cd traffic_routing
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Download the data and place it in `data/`:

- the METR-LA speed file (`metr-la.h5` or a CSV version)
- `distances_la_2012.csv`, `graph_sensor_locations.csv`, `graph_sensor_ids.txt` from `data/sensor_graph/` in the DCRNN repository

## Usage

```bash
jupyter notebook          # open the notebooks in order: 01, 02, 03
pytest                    # run the tests
```

## Limitations

- Only the 207 METR-LA sensors, with data from 2012; real road networks have far more detail.
- Development and some experiments use a connected subset of sensors for speed. TODO: state exactly which models ran on which subset.
- Edge weights use predicted speed at a single time step; real travel times change along the trip.
- The heuristic uses straight-line distance and a fixed maximum speed.

## License

MIT, see [LICENSE](LICENSE).
