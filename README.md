<p align="center" width="100%">
  <img height="250" src="https://github.com/san-francisco-data/.github/blob/main/assets/logo.svg" />
</p>

<p align="center" width="100%">
   <a href="https://github.com/san-francisco-data/license"><img height="20" src="https://img.shields.io/badge/license-SF-blue.svg"/></a>
</p>

# San Francisco Civic Data & APIs for Developers

A comprehensive guide to publicly available APIs and open datasets for building applications on San Francisco civic data. All resources are free to use and cover city services, transportation, public safety, health, housing, business, and more.

> San Francisco Data is an independent community project and is not affiliated with or endorsed by the City and County of San Francisco.

## DataSF in 3D

Explore how [Vim3D San Francisco Starter](https://github.com/san-francisco-data/vim3d-sf-starter) turns DataSF and other public data into 3D views of housing, transportation, public services, and the coastal landscape.

In the [Vim3D scene coordinate system](https://github.com/pyramation/vim3d/blob/master/docs/SPEC.md#coordinate-system-and-units), 1 scene unit = 1 meter. The maps use +X east, +Y up, and −Z north.

<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter/blob/main/.agents/skills/sf-zoning-envelope/SKILL.md"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/downtown-zoning.jpg" alt="Downtown zoning districts and translucent height envelopes" width="280" /></a><br />
      <sub>Downtown Zoning</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/downtown-zoning-closeup.jpg"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/downtown-zoning-closeup.jpg" alt="Close-up of height envelopes and color-coded buildings" width="280" /></a><br />
      <sub>Height Envelope Close-Up</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/downtown-zoning-live-before-after.jpg"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/downtown-zoning-live-before-after.jpg" alt="Live zoning layers before and during a camera pan" width="280" /></a><br />
      <sub>Live Layers While Panning</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter#civic-pulse-development-and-311-in-soma"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/civic-pulse-overview-and-zoom.jpg" alt="Overview and low-angle views of SoMa showing development projects and 311 cases" width="280" /></a><br />
      <sub>Civic Pulse</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter/blob/main/.agents/skills/embarcadero-flood-sim/SKILL.md"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/embarcadero-flood-storm-surge.jpg" alt="Modeled storm-surge inundation along the Embarcadero and at the Ferry Building" width="280" /></a><br />
      <sub>Embarcadero Flood Simulation</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter#housing-permits-and-the-affordable-housing-pipeline"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/sf-permits-housing-hero.png" alt="Housing permit and affordable housing pipeline markers across the skyline from SoMa" width="280" /></a><br />
      <sub>Housing Permits and Affordable Housing</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter#bay-wheels-bikeshare-pulse"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/bay-wheels.jpg" alt="Bay Wheels bike and dock availability across downtown San Francisco" width="280" /></a><br />
      <sub>Bay Wheels Bikeshare Pulse</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter#street-tree-canopy-alamo-square-and-the-lower-haight"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/street-tree-canopy.jpg" alt="Street tree canopies around Alamo Square and the Lower Haight" width="280" /></a><br />
      <sub>Street Tree Canopy</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter#valencia-street-food-inspections-and-business-activity"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/corridor-health-aerial.jpg" alt="Aerial view of Valencia Street with historical food inspections and registered business activity" width="280" /></a><br />
      <sub>Valencia Street Corridor</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="https://github.com/san-francisco-data/vim3d-sf-starter#sf-public-safety-pulse"><img src="https://raw.githubusercontent.com/san-francisco-data/assets/main/renders/sf-public-safety-pulse.jpg" alt="Fire and EMS calls and SFPD incident counts over SoMa intersections" width="280" /></a><br />
      <sub>SF Public Safety Pulse</sub>
    </td>
    <td align="center" width="33%">&nbsp;</td>
    <td align="center" width="33%">&nbsp;</td>
  </tr>
</table>

## Quick Start

The fastest way to access San Francisco data is through **DataSF** (data.sfgov.org), the city's official open data portal powered by the Socrata Open Data API (SODA). Every dataset has an API endpoint following this pattern:

```
https://data.sfgov.org/resource/{dataset-id}.{format}
```

For example, to fetch registered businesses as JSON:
```bash
curl "https://data.sfgov.org/resource/g8m3-pdis.json"
```

No API key is required for most queries, though registering for a free app token is recommended for high-volume use.

## Core APIs & Data Sources

### DataSF Open Data Portal

The primary source for San Francisco civic data with 1,100+ datasets across all domains.

| Resource | Description |
|----------|-------------|
| Portal | https://data.sfgov.org |
| API Docs | https://data.sfgov.org/developers |
| Format | JSON, CSV, GeoJSON via SODA API |
| Auth | None required (app token recommended for heavy use) |

**Query Examples:**
```bash
# Get 311 cases from the last 7 days
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$where=requested_datetime > '2026-01-18'"

# Get building permits by address
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?street_name=MARKET"

# Get crime incidents in a specific neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?analysis_neighborhood=Mission"
```

**SoQL Query Parameters:**
- `$select` - Choose specific columns
- `$where` - Filter with SQL-like conditions
- `$limit` - Number of results (default 1000)
- `$offset` - Pagination offset
- `$order` - Sort results

### Transit APIs

#### 511 SF Bay Transit API

Unified API for all Bay Area transit including Muni, BART, Caltrain, and ferries.

| Resource | Description |
|----------|-------------|
| Portal | https://511.org/open-data/transit |
| Auth | Free API token required |
| Rate Limit | 60 requests/hour (can request increase) |
| Formats | GTFS, GTFS-Realtime, SIRI |

**Get a Token:** Register at https://511.org/open-data/transit

**Endpoints:**
```bash
# List all transit operators
curl "http://api.511.org/transit/gtfsoperators?api_key=YOUR_KEY"

# Get Muni real-time updates
curl "http://api.511.org/transit/TripUpdates?api_key=YOUR_KEY&agency=SF"

# Get vehicle positions
curl "http://api.511.org/transit/VehiclePositions?api_key=YOUR_KEY&agency=SF"

# Download GTFS schedule data
curl "http://api.511.org/transit/datafeeds?api_key=YOUR_KEY&operator_id=SF" -o muni.zip
```

#### BART API

Real-time train arrivals, station info, and service advisories.

| Resource | Description |
|----------|-------------|
| Docs | https://api.bart.gov/docs/overview/index.aspx |
| Auth | Public key available: `MW9S-E7SL-26DU-VV8V` |
| Format | XML (JSON available with `&json=y`) |

**Endpoints:**
```bash
# Real-time departures from Embarcadero
curl "http://api.bart.gov/api/etd.aspx?cmd=etd&orig=EMBR&key=MW9S-E7SL-26DU-VV8V&json=y"

# All station info
curl "http://api.bart.gov/api/stn.aspx?cmd=stns&key=MW9S-E7SL-26DU-VV8V&json=y"

# Service advisories
curl "http://api.bart.gov/api/bsa.aspx?cmd=bsa&key=MW9S-E7SL-26DU-VV8V&json=y"

# Trip planning
curl "http://api.bart.gov/api/sched.aspx?cmd=depart&orig=EMBR&dest=COLM&date=now&key=MW9S-E7SL-26DU-VV8V&json=y"
```

BART also offers GTFS and GTFS-RT feeds: https://www.bart.gov/schedules/developers/gtfs-realtime

#### Bay Wheels Bikeshare (GBFS)

Real-time bike availability data. No authentication required.

```bash
# Station information
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json"

# Real-time station status (bike availability)
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json"

# System information
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/system_information.json"
```

Historical trip data: https://lyft.com/bikes/bay-wheels/system-data

### SF311 Service Requests

The Open311 API was discontinued in July 2025, but all 311 case data remains available through DataSF.

| Dataset | ID | Description |
|---------|-----|-------------|
| 311 Cases | vw6y-z8j6 | All service requests since 2008 |

```bash
# Recent 311 cases
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$limit=100&\$order=requested_datetime DESC"

# Filter by request type
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?service_name=Graffiti"

# Filter by neighborhood
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?neighborhoods_sffind_boundaries=Mission"
```

### Public Safety Data

| Dataset | ID | Description |
|---------|-----|-------------|
| SFPD Incident Reports (2018+) | wg3w-h783 | Crime incidents with location, type, resolution |
| Police Calls for Service (Real-time) | gnap-fj3t | 911 dispatch logs, 24-48 hour rolling window |
| Fire/EMS Calls | nuek-vuh3 | Fire department responses |

```bash
# Recent crime incidents
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$limit=100&\$order=incident_datetime DESC"

# Incidents by category
curl "https://data.sfgov.org/resource/wg3w-h783.json?incident_category=Larceny%20Theft"

# Real-time police calls
curl "https://data.sfgov.org/resource/gnap-fj3t.json"
```

### Housing & Buildings

| Dataset | ID | Description |
|---------|-----|-------------|
| Building Permits | p4e4-a5a7 | All permits since 2013 |
| Development Pipeline | k55i-dnjd | Major projects in planning/construction |
| Affordable Housing Pipeline | aaxw-2cb8 | Affordable housing projects |

```bash
# Recent building permits
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$order=filed_date DESC&\$limit=50"

# Permits by type
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?permit_type_definition=new%20construction"

# Development pipeline
curl "https://data.sfgov.org/resource/k55i-dnjd.json"
```

### Business & Economic Data

| Dataset | ID | Description |
|---------|-----|-------------|
| Registered Business Locations | g8m3-pdis | All registered businesses |
| Restaurant Health Scores | pyih-qa8i | Health inspection results |

```bash
# Search businesses by name
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=dba_name like '%COFFEE%'"

# Businesses by neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?neighborhoods_analysis_boundaries=Mission"

# Restaurant health scores
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$order=inspection_date DESC"
```

### Geographic & Mapping Data

| Dataset | ID | Description |
|---------|-----|-------------|
| SF Neighborhoods | pty2-tcw4 | 41 neighborhood boundaries |
| Supervisor Districts | 8nkz-x4ny | 11 district boundaries |
| Street Tree List | tkzw-k3nq | All public street trees |

```bash
# Get neighborhood boundaries as GeoJSON
curl "https://data.sfgov.org/resource/pty2-tcw4.geojson"

# Query points within a radius (1000m from City Hall)
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$where=within_circle(point, 37.7793, -122.419, 1000)"
```

**SF Planning GIS:** ArcGIS REST services at https://sfplanninggis.org/arcgiswa/rest/services/

### Events & Meetings

| Dataset | ID | Description |
|---------|-----|-------------|
| Our415 Events | 9xqb-guwy | Family-friendly events, updated daily |

```bash
# Upcoming events
curl "https://data.sfgov.org/resource/9xqb-guwy.json?\$where=start_date > '2026-01-25'"
```

**Board of Supervisors:** Calendar and legislation via Legistar at https://sfgov.legistar.com (ICS feeds available)

## Authentication Summary

| API | Auth Required | How to Get |
|-----|---------------|------------|
| DataSF (SODA) | No (token recommended) | https://data.sfgov.org/profile/edit/developer_settings |
| 511 Transit | Yes (free token) | https://511.org/open-data/transit |
| BART | No (public key provided) | Key: `MW9S-E7SL-26DU-VV8V` |
| Bay Wheels GBFS | No | N/A |
| SF Planning GIS | No | N/A |

## Popular Datasets by API Usage

Based on DataSF statistics, these are the most accessed datasets:

1. **Addresses** (~49k API calls/day) - Foundation for address lookups
2. **Registered Business Locations** (~10k API calls/day) - Business directory
3. **311 Cases** - Service request tracking
4. **Building Permits** - Construction activity
5. **SFPD Incident Reports** - Crime data

## Code Examples

### Python

```python
import requests

# Query DataSF
def get_sf_data(dataset_id, params=None):
    url = f"https://data.sfgov.org/resource/{dataset_id}.json"
    response = requests.get(url, params=params)
    return response.json()

# Get recent 311 cases
cases = get_sf_data("vw6y-z8j6", {
    "$limit": 100,
    "$order": "requested_datetime DESC"
})

# Get BART arrivals
def get_bart_arrivals(station):
    url = f"http://api.bart.gov/api/etd.aspx"
    params = {
        "cmd": "etd",
        "orig": station,
        "key": "MW9S-E7SL-26DU-VV8V",
        "json": "y"
    }
    response = requests.get(url, params=params)
    return response.json()

arrivals = get_bart_arrivals("EMBR")
```

### JavaScript

```javascript
// Query DataSF
async function getSFData(datasetId, params = {}) {
  const url = new URL(`https://data.sfgov.org/resource/${datasetId}.json`);
  Object.entries(params).forEach(([key, value]) => 
    url.searchParams.append(key, value)
  );
  const response = await fetch(url);
  return response.json();
}

// Get recent crime incidents
const crimes = await getSFData("wg3w-h783", {
  "$limit": 100,
  "$order": "incident_datetime DESC"
});

// Get Bay Wheels station status
async function getBikeAvailability() {
  const response = await fetch(
    "https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json"
  );
  return response.json();
}
```

## Project Ideas

- **311 Hotspot Mapper** - Visualize service requests by neighborhood to identify areas needing attention
- **Real-Time Transit Tracker** - Combine 511 and BART APIs for a unified transit view
- **Neighborhood Safety Dashboard** - Map crime incidents and 911 calls by district
- **Affordable Housing Finder** - Help residents discover upcoming affordable housing projects
- **Local Business Explorer** - Search and filter registered businesses by type and location
- **Restaurant Health Score Checker** - Let diners verify health inspection results before eating

## Additional Resources

- **DataSF Blog:** https://datasf.substack.com
- **Postman Collection:** https://www.postman.com/postman/postman-team-collections/collection/hqqfme1/open-data-in-san-francisco
- **Dataset Explainers:** https://sfdigitalservices.gitbook.io/dataset-explainers
- **511 Developer Support:** 511sfbaydeveloperresources@googlegroups.com
- **BART Developer Program:** https://www.bart.gov/about/developers

## Contributing

Found a new API or dataset? Submit a pull request to add it. Please include:
- Resource name and description
- API endpoint or dataset ID
- Authentication requirements
- Example queries

## License

This guide is provided for informational purposes. Individual datasets and APIs are subject to their respective terms of use. Most San Francisco open data is provided under open data policies encouraging reuse.

