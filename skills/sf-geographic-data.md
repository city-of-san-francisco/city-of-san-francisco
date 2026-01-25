# San Francisco Geographic & Mapping Data Skill

This skill enables querying San Francisco geographic data including neighborhood boundaries, supervisor districts, parcel data, and spatial queries through the DataSF open data portal and SF Planning GIS services.

## Overview

San Francisco provides comprehensive geographic data for mapping applications, spatial analysis, and location-based queries. Data is available through DataSF (Socrata API) and the SF Planning Department's ArcGIS REST services.

## Authentication

No API key required for either DataSF or SF Planning GIS services.

## Key Datasets

| Dataset | ID | Description | Format |
|---------|-----|-------------|--------|
| SF Neighborhoods | pty2-tcw4 | 41 neighborhood boundaries | GeoJSON, Shapefile |
| Supervisor Districts | 8nkz-x4ny | 11 district boundaries | GeoJSON, Shapefile |
| ZIP Codes | u5j3-svi6 | ZIP code boundaries | GeoJSON, Shapefile |
| Street Tree List | tkzw-k3nq | Public street trees | JSON, GeoJSON |
| Addresses | dxjs-vqsy | All city addresses | JSON |

## DataSF Geographic Endpoints

### Base URL

```
https://data.sfgov.org/resource/{dataset_id}.{format}
```

Supported formats: `json`, `csv`, `geojson`

### Neighborhood Boundaries

```bash
# Get all neighborhoods as GeoJSON
curl "https://data.sfgov.org/resource/pty2-tcw4.geojson"

# Get as JSON with geometry
curl "https://data.sfgov.org/resource/pty2-tcw4.json"

# Get specific neighborhood
curl "https://data.sfgov.org/resource/pty2-tcw4.json?name=Mission"
```

### Supervisor Districts

```bash
# Get all districts as GeoJSON
curl "https://data.sfgov.org/resource/8nkz-x4ny.geojson"

# Get specific district
curl "https://data.sfgov.org/resource/8nkz-x4ny.json?supervisor=9"
```

### ZIP Code Boundaries

```bash
# Get all ZIP codes as GeoJSON
curl "https://data.sfgov.org/resource/u5j3-svi6.geojson"

# Get specific ZIP code
curl "https://data.sfgov.org/resource/u5j3-svi6.json?zip_code=94110"
```

## Spatial Query Functions

DataSF supports spatial queries using SoQL functions:

### Within Circle (Radius Search)

Find points within a radius (in meters) of a location:

```bash
# 311 cases within 500m of a point
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$where=within_circle(point, 37.7749, -122.4194, 500)"

# Businesses within 1km of Union Square
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=within_circle(location, 37.7879, -122.4074, 1000)"

# Crime incidents within 200m of a location
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$where=within_circle(point, 37.7599, -122.4148, 200)"
```

### Within Box (Bounding Box)

Find points within a rectangular area:

```bash
# Points within a bounding box
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$where=within_box(point, 37.76, -122.42, 37.78, -122.40)"
```

### Within Polygon

Find points within a polygon:

```bash
# Points within a custom polygon
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$where=within_polygon(point, 'MULTIPOLYGON(((-122.42 37.76, -122.41 37.76, -122.41 37.77, -122.42 37.77, -122.42 37.76)))')"
```

### Distance Calculation

Calculate distance between points:

```bash
# Order by distance from a point
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=*,distance_in_meters(location, 'POINT(-122.4194 37.7749)') as distance&\$order=distance&\$limit=10"
```

## SF Planning GIS Services

### Base URL

```
https://sfplanninggis.org/arcgiswa/rest/services/
```

### Available Services

| Service | Description |
|---------|-------------|
| PlanningData/MapServer | Zoning, land use, planning areas |
| CityData/MapServer | City boundaries, infrastructure |

### Key Layers (PlanningData)

| Layer ID | Name |
|----------|------|
| 0 | Zoning Districts |
| 1 | Height and Bulk Districts |
| 2 | Special Use Districts |
| 3 | Historic Districts |
| 4 | Planning Code Section 311 |

### Query Examples

```bash
# Get zoning districts layer info
curl "https://sfplanninggis.org/arcgiswa/rest/services/PlanningData/MapServer/0?f=json"

# Query zoning at a point
curl "https://sfplanninggis.org/arcgiswa/rest/services/PlanningData/MapServer/0/query?geometry=-122.4194,37.7749&geometryType=esriGeometryPoint&spatialRel=esriSpatialRelIntersects&outFields=*&f=json"

# Query zoning by district name
curl "https://sfplanninggis.org/arcgiswa/rest/services/PlanningData/MapServer/0/query?where=zoning like 'NC%'&outFields=*&f=json"

# Get all layers
curl "https://sfplanninggis.org/arcgiswa/rest/services/PlanningData/MapServer/layers?f=json"
```

### Response Format

ArcGIS REST returns JSON with features:

```json
{
  "features": [
    {
      "attributes": {
        "OBJECTID": 1,
        "zoning": "NC-2",
        "zoning_sim": "Neighborhood Commercial"
      },
      "geometry": {
        "rings": [[[-122.42, 37.76], ...]]
      }
    }
  ]
}
```

## Street Trees

### Endpoint

```
https://data.sfgov.org/resource/tkzw-k3nq.json
```

### Key Fields

| Field | Description |
|-------|-------------|
| `tree_id` | Unique identifier |
| `qspecies` | Species name |
| `qaddress` | Address |
| `siteorder` | Position at address |
| `planttype` | Type of planting |
| `qcaretaker` | Responsible party |
| `plantdate` | When planted |
| `dbh` | Diameter at breast height |
| `latitude` | Latitude |
| `longitude` | Longitude |

### Example Queries

```bash
# Trees near a location
curl "https://data.sfgov.org/resource/tkzw-k3nq.json?\$where=within_circle(location, 37.7749, -122.4194, 200)"

# Trees by species
curl "https://data.sfgov.org/resource/tkzw-k3nq.json?\$where=qspecies like '%Oak%'"

# Recently planted trees
curl "https://data.sfgov.org/resource/tkzw-k3nq.json?\$where=plantdate > '2024-01-01'&\$order=plantdate DESC"

# Tree count by species
curl "https://data.sfgov.org/resource/tkzw-k3nq.json?\$select=qspecies,count(*)&\$group=qspecies&\$order=count(*) DESC&\$limit=20"

# Trees on a specific street
curl "https://data.sfgov.org/resource/tkzw-k3nq.json?\$where=qaddress like '%MARKET ST%'"
```

## Common Mapping Patterns

### Choropleth Map Data

Aggregate data by neighborhood for choropleth maps:

```bash
# Crime count by neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=analysis_neighborhood,count(*) as incidents&\$group=analysis_neighborhood"

# Business count by neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=neighborhoods_analysis_boundaries,count(*) as businesses&\$where=business_end_date IS NULL&\$group=neighborhoods_analysis_boundaries"

# 311 cases by neighborhood
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$select=neighborhoods_sffind_boundaries,count(*) as cases&\$group=neighborhoods_sffind_boundaries"
```

### Point Clustering

Get points for clustering on a map:

```bash
# All crime points (limited)
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=incident_id,latitude,longitude,incident_category&\$limit=5000"

# Business locations
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=ttxid,dba_name,latitude,longitude&\$where=business_end_date IS NULL&\$limit=5000"
```

### Heatmap Data

Get point data for heatmaps:

```bash
# 311 cases for heatmap
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$select=latitude,longitude&\$where=latitude IS NOT NULL&\$limit=10000"

# Crime incidents for heatmap
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=latitude,longitude&\$where=latitude IS NOT NULL&\$limit=10000"
```

## Coordinate Reference Systems

- DataSF uses WGS84 (EPSG:4326) - standard lat/long
- ArcGIS services may use Web Mercator (EPSG:3857)
- Shapefiles may use NAD83 / California State Plane

## Key San Francisco Coordinates

| Location | Latitude | Longitude |
|----------|----------|-----------|
| City Hall | 37.7793 | -122.4193 |
| Union Square | 37.7879 | -122.4074 |
| Ferry Building | 37.7955 | -122.3937 |
| Golden Gate Park | 37.7694 | -122.4862 |
| Mission Dolores | 37.7599 | -122.4269 |
| Fisherman's Wharf | 37.8080 | -122.4177 |

## Best Practices

1. Use GeoJSON format for web mapping libraries
2. Limit point queries to avoid large responses
3. Use spatial filters server-side when possible
4. Cache boundary data (changes infrequently)
5. Consider simplifying polygons for performance
6. Use appropriate coordinate systems for your mapping library

## Mapping Libraries

These datasets work well with:
- **Leaflet** - Lightweight, mobile-friendly
- **Mapbox GL JS** - Vector tiles, 3D support
- **deck.gl** - Large dataset visualization
- **Kepler.gl** - Geospatial analysis
- **D3.js** - Custom visualizations

## Related Resources

- SF Property Information Map: https://sfplanninggis.org/pim/
- SF Planning GIS Hub: https://sfgov.maps.arcgis.com
- DataSF Geographic Data: https://data.sfgov.org/browse?category=Geographic+Locations+%26+Boundaries
