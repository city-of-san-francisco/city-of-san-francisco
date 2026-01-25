# San Francisco Public Safety Data Skill

This skill enables querying San Francisco public safety data including crime incidents, 911 dispatch calls, and fire/EMS responses through the DataSF open data portal.

## Overview

San Francisco provides comprehensive public safety data through DataSF, including police incident reports, real-time 911 dispatch logs, and fire department responses. All data is anonymized for privacy (locations are block-level, not exact addresses).

## Authentication

No API key required. Data is accessed via the Socrata Open Data API (SODA).

## Key Datasets

| Dataset | ID | Description | Update Frequency |
|---------|-----|-------------|------------------|
| SFPD Incident Reports (2018+) | wg3w-h783 | Crime incidents with type, location, resolution | Daily |
| Police Calls for Service (Real-time) | gnap-fj3t | 911 dispatch logs | Every 10 minutes |
| Fire/EMS Calls | nuek-vuh3 | Fire department responses | Daily |
| Historical Crime (2003-2017) | tmnf-yvry | Legacy crime data | Static |

## SFPD Incident Reports

### Endpoint

```
https://data.sfgov.org/resource/wg3w-h783.json
```

### Key Fields

| Field | Description |
|-------|-------------|
| `incident_id` | Unique identifier |
| `incident_datetime` | Date and time of incident |
| `incident_date` | Date only |
| `incident_time` | Time only |
| `incident_year` | Year |
| `incident_category` | Primary crime category |
| `incident_subcategory` | Detailed crime type |
| `incident_description` | Full description |
| `resolution` | Case resolution status |
| `police_district` | SFPD district |
| `analysis_neighborhood` | Neighborhood name |
| `supervisor_district` | Supervisor district number |
| `latitude` | Latitude (block-level) |
| `longitude` | Longitude (block-level) |
| `point` | GeoJSON point |

### Incident Categories

Common categories include:
- Larceny Theft
- Motor Vehicle Theft
- Assault
- Burglary
- Robbery
- Drug Offense
- Vandalism
- Fraud
- Weapons Offense
- Homicide

### Example Queries

```bash
# Recent incidents (last 100)
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$limit=100&\$order=incident_datetime DESC"

# Incidents by category
curl "https://data.sfgov.org/resource/wg3w-h783.json?incident_category=Larceny%20Theft"

# Incidents in a specific neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?analysis_neighborhood=Mission"

# Incidents by police district
curl "https://data.sfgov.org/resource/wg3w-h783.json?police_district=MISSION"

# Incidents in date range
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$where=incident_date between '2026-01-01' and '2026-01-15'"

# Incidents near a location (within 500m)
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$where=within_circle(point, 37.7599, -122.4148, 500)"

# Count by neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=analysis_neighborhood,count(*)&\$group=analysis_neighborhood&\$order=count(*) DESC"

# Count by category for a neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=incident_category,count(*)&\$where=analysis_neighborhood='Mission'&\$group=incident_category&\$order=count(*) DESC"

# Resolved vs unresolved cases
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=resolution,count(*)&\$group=resolution"

# Incidents by hour of day
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=date_extract_hh(incident_datetime) as hour,count(*)&\$group=hour&\$order=hour"
```

### Response Example

```json
[
  {
    "incident_id": "123456789",
    "incident_datetime": "2026-01-25T14:30:00.000",
    "incident_date": "2026-01-25",
    "incident_time": "14:30",
    "incident_year": "2026",
    "incident_category": "Larceny Theft",
    "incident_subcategory": "Larceny - From Vehicle",
    "incident_description": "Theft from Locked Vehicle",
    "resolution": "Open or Active",
    "police_district": "MISSION",
    "analysis_neighborhood": "Mission",
    "supervisor_district": "9",
    "latitude": "37.7599",
    "longitude": "-122.4148",
    "point": {
      "type": "Point",
      "coordinates": [-122.4148, 37.7599]
    }
  }
]
```

## Police Calls for Service (Real-Time)

### Endpoint

```
https://data.sfgov.org/resource/gnap-fj3t.json
```

This dataset provides a rolling 24-48 hour window of 911 dispatch calls with updates every 10 minutes.

### Key Fields

| Field | Description |
|-------|-------------|
| `cad_number` | CAD incident number |
| `call_type` | Type of call |
| `call_type_description` | Detailed description |
| `received_datetime` | When call was received |
| `dispatch_datetime` | When unit was dispatched |
| `onscene_datetime` | When unit arrived |
| `close_datetime` | When call was closed |
| `disposition` | Call outcome |
| `analysis_neighborhood` | Neighborhood |
| `supervisor_district` | District number |
| `point` | Location (GeoJSON) |

### Example Queries

```bash
# All current calls
curl "https://data.sfgov.org/resource/gnap-fj3t.json"

# Open/active calls only
curl "https://data.sfgov.org/resource/gnap-fj3t.json?\$where=close_datetime IS NULL"

# Calls by type
curl "https://data.sfgov.org/resource/gnap-fj3t.json?call_type=BURGLARY"

# Calls in a neighborhood
curl "https://data.sfgov.org/resource/gnap-fj3t.json?analysis_neighborhood=Mission"

# Recent calls ordered by time
curl "https://data.sfgov.org/resource/gnap-fj3t.json?\$order=received_datetime DESC&\$limit=50"
```

## Fire/EMS Calls for Service

### Endpoint

```
https://data.sfgov.org/resource/nuek-vuh3.json
```

### Key Fields

| Field | Description |
|-------|-------------|
| `call_number` | Unique call identifier |
| `call_type` | Type of emergency |
| `call_date` | Date of call |
| `received_dttm` | When call was received |
| `dispatch_dttm` | When unit was dispatched |
| `response_dttm` | When unit responded |
| `on_scene_dttm` | When unit arrived |
| `transport_dttm` | When transport began |
| `hospital_dttm` | When arrived at hospital |
| `final_priority` | Call priority (1-3) |
| `neighborhood_district` | Neighborhood |
| `zipcode_of_incident` | ZIP code |
| `point` | Location (GeoJSON) |

### Example Queries

```bash
# Recent fire/EMS calls
curl "https://data.sfgov.org/resource/nuek-vuh3.json?\$order=received_dttm DESC&\$limit=100"

# Medical emergencies
curl "https://data.sfgov.org/resource/nuek-vuh3.json?call_type=Medical%20Incident"

# Structure fires
curl "https://data.sfgov.org/resource/nuek-vuh3.json?call_type=Structure%20Fire"

# Calls by neighborhood
curl "https://data.sfgov.org/resource/nuek-vuh3.json?neighborhood_district=Mission"

# High priority calls (Priority 1)
curl "https://data.sfgov.org/resource/nuek-vuh3.json?final_priority=1"

# Response time analysis (select relevant time fields)
curl "https://data.sfgov.org/resource/nuek-vuh3.json?\$select=call_type,received_dttm,on_scene_dttm,neighborhood_district&\$limit=100"
```

## Police Districts

| District | Areas Covered |
|----------|---------------|
| CENTRAL | Chinatown, Financial District, North Beach |
| SOUTHERN | South of Market, Mission Bay |
| BAYVIEW | Bayview, Hunters Point |
| MISSION | Mission, Bernal Heights |
| NORTHERN | Marina, Pacific Heights, Western Addition |
| PARK | Haight, Golden Gate Park |
| RICHMOND | Richmond District |
| INGLESIDE | Ingleside, Excelsior |
| TARAVAL | Sunset, Parkside |
| TENDERLOIN | Tenderloin |

## Common Analysis Patterns

### Crime Trends Over Time

```bash
# Monthly crime counts
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=date_trunc_ym(incident_datetime) as month,count(*)&\$group=month&\$order=month"

# Year-over-year comparison
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=incident_year,incident_category,count(*)&\$group=incident_year,incident_category&\$order=incident_year,count(*) DESC"
```

### Geographic Analysis

```bash
# Hotspots by neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=analysis_neighborhood,count(*) as incidents&\$group=analysis_neighborhood&\$order=incidents DESC&\$limit=10"

# Incidents within polygon (GeoJSON)
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$where=within_polygon(point, 'MULTIPOLYGON(((-122.42 37.76, -122.41 37.76, -122.41 37.77, -122.42 37.77, -122.42 37.76)))')"
```

### Time-of-Day Analysis

```bash
# Incidents by hour
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=date_extract_hh(incident_datetime) as hour,count(*)&\$group=hour&\$order=hour"

# Incidents by day of week
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=date_extract_dow(incident_datetime) as day_of_week,count(*)&\$group=day_of_week&\$order=day_of_week"
```

## Data Considerations

1. **Privacy**: Locations are anonymized to block level, not exact addresses
2. **Completeness**: Not all crimes are reported; this is incident data, not official crime statistics
3. **Timeliness**: Daily updates may have a slight lag
4. **Categories**: Crime categories follow SFPD classification, not FBI UCR
5. **Real-time data**: 911 calls have a safety delay before publication

## Best Practices

1. Use date filters to limit data volume
2. Aggregate data for trend analysis rather than individual incidents
3. Consider seasonal and temporal patterns
4. Cross-reference with neighborhood boundaries for mapping
5. Note that "Open or Active" resolution doesn't mean unsolved

## Related Resources

- SFPD Crime Dashboard: https://www.sanfranciscopolice.org/stay-safe/crime-data/crime-dashboard
- Dataset Explainer: https://sfdigitalservices.gitbook.io/dataset-explainers/sfpd-incident-report-2018-to-present
- DataSF Public Safety: https://data.sfgov.org/browse?category=Public+Safety
