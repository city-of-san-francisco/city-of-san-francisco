# DataSF Open Data API Skill

This skill enables querying San Francisco's open data portal (DataSF) to retrieve civic data including 311 service requests, crime incidents, building permits, business registrations, and more.

## Overview

DataSF (data.sfgov.org) is San Francisco's official open data portal with 1,100+ datasets. It uses the Socrata Open Data API (SODA) which provides a consistent interface for all datasets.

## Authentication

No API key is required for most queries. For high-volume use, register for a free app token at https://data.sfgov.org/profile/edit/developer_settings

## Base URL

```
https://data.sfgov.org/resource/{dataset_id}.{format}
```

Supported formats: `json`, `csv`, `geojson`

## Key Datasets

| Dataset | ID | Description | Update Frequency |
|---------|-----|-------------|------------------|
| 311 Cases | vw6y-z8j6 | Service requests since 2008 | Daily |
| SFPD Incident Reports | wg3w-h783 | Crime incidents since 2018 | Daily |
| Building Permits | p4e4-a5a7 | Permits since 2013 | Daily/Weekly |
| Registered Businesses | g8m3-pdis | All registered businesses | Weekly (Tuesdays) |
| Restaurant Health Scores | pyih-qa8i | Health inspection results | Varies |
| Police Calls (Real-time) | gnap-fj3t | 911 dispatch logs | Every 10 minutes |
| SF Neighborhoods | pty2-tcw4 | Neighborhood boundaries | Static |
| Development Pipeline | k55i-dnjd | Major development projects | Quarterly |
| Street Trees | tkzw-k3nq | Public street tree inventory | Varies |
| Our415 Events | 9xqb-guwy | Family events | Daily |

## Query Parameters (SoQL)

The API uses SoQL (Socrata Query Language), similar to SQL:

| Parameter | Description | Example |
|-----------|-------------|---------|
| `$select` | Choose columns | `$select=incident_category,incident_datetime` |
| `$where` | Filter conditions | `$where=incident_datetime > '2026-01-01'` |
| `$limit` | Max results (default 1000) | `$limit=500` |
| `$offset` | Skip results for pagination | `$offset=1000` |
| `$order` | Sort results | `$order=incident_datetime DESC` |
| `$group` | Group by column | `$group=analysis_neighborhood` |
| `$having` | Filter grouped results | `$having=count(*) > 10` |
| `$q` | Full-text search | `$q=graffiti` |

## Common Query Patterns

### Get Recent Records
```
GET https://data.sfgov.org/resource/{id}.json?$order=date_field DESC&$limit=100
```

### Filter by Date Range
```
GET https://data.sfgov.org/resource/{id}.json?$where=date_field between '2026-01-01' and '2026-01-31'
```

### Filter by Neighborhood
```
GET https://data.sfgov.org/resource/{id}.json?analysis_neighborhood=Mission
```

### Search by Text
```
GET https://data.sfgov.org/resource/{id}.json?$where=field_name like '%search_term%'
```

### Geospatial Query (within radius)
```
GET https://data.sfgov.org/resource/{id}.json?$where=within_circle(point, 37.7793, -122.419, 1000)
```

### Aggregate/Count
```
GET https://data.sfgov.org/resource/{id}.json?$select=category,count(*)&$group=category
```

## Example Queries

### 311 Service Requests
```bash
# Recent 311 cases
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$limit=50&\$order=requested_datetime DESC"

# Graffiti reports in Mission
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?service_name=Graffiti&neighborhoods_sffind_boundaries=Mission"

# 311 cases by type (aggregated)
curl "https://data.sfgov.org/resource/vw6y-z8j6.json?\$select=service_name,count(*)&\$group=service_name&\$order=count(*) DESC"
```

### Crime Data
```bash
# Recent incidents
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$limit=100&\$order=incident_datetime DESC"

# Theft incidents in specific area
curl "https://data.sfgov.org/resource/wg3w-h783.json?incident_category=Larceny%20Theft&analysis_neighborhood=Financial%20District"

# Crime counts by neighborhood
curl "https://data.sfgov.org/resource/wg3w-h783.json?\$select=analysis_neighborhood,count(*)&\$group=analysis_neighborhood&\$order=count(*) DESC"
```

### Building Permits
```bash
# Recent permits
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$order=filed_date DESC&\$limit=50"

# Permits on a specific street
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?street_name=MARKET"

# New construction permits
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=permit_type_definition like '%new construction%'"
```

### Business Data
```bash
# Search businesses by name
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=dba_name like '%COFFEE%'"

# Businesses in a neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?neighborhoods_analysis_boundaries=Mission"

# Active businesses by type
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=business_status='Active'&naic_code_description=Restaurants"
```

### Geographic Data
```bash
# Get neighborhood boundaries as GeoJSON
curl "https://data.sfgov.org/resource/pty2-tcw4.geojson"

# Get street trees near a location
curl "https://data.sfgov.org/resource/tkzw-k3nq.json?\$where=within_circle(location, 37.7749, -122.4194, 500)"
```

## Response Format

JSON responses return an array of objects:
```json
[
  {
    "incident_id": "123456",
    "incident_datetime": "2026-01-25T10:30:00.000",
    "incident_category": "Larceny Theft",
    "analysis_neighborhood": "Mission",
    "latitude": "37.7599",
    "longitude": "-122.4148"
  }
]
```

## Error Handling

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 400 | Bad request (invalid query) |
| 403 | Forbidden (rate limited without token) |
| 404 | Dataset not found |
| 500 | Server error |

## Rate Limits

Without an app token, requests may be throttled during high traffic. With a token, you get higher limits. Include the token as a header:
```
X-App-Token: your_app_token
```

## Best Practices

1. Always use `$limit` to control response size
2. Use `$select` to request only needed fields
3. Filter server-side with `$where` rather than client-side
4. Use pagination (`$offset`) for large result sets
5. Cache responses when data doesn't change frequently
6. Check dataset metadata for update frequency

## Related Resources

- API Documentation: https://data.sfgov.org/developers
- Dataset Explainers: https://sfdigitalservices.gitbook.io/dataset-explainers
- DataSF Blog: https://datasf.substack.com
