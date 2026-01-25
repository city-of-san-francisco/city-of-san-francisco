# San Francisco Transit APIs Skill

This skill enables querying real-time and static transit data for San Francisco Bay Area public transportation including Muni, BART, Caltrain, ferries, and bikeshare.

## Overview

San Francisco transit data is available through multiple APIs:
- **511 SF Bay API** - Unified regional transit (Muni, BART, Caltrain, ferries)
- **BART Legacy API** - BART-specific real-time data
- **Bay Wheels GBFS** - Bikeshare availability

## 511 SF Bay Transit API

### Authentication

Requires a free API token. Register at https://511.org/open-data/transit

### Base URL

```
http://api.511.org/transit/
```

### Rate Limits

Default: 60 requests per hour. Request increases via 511sfbaydeveloperresources@googlegroups.com

### Key Endpoints

| Endpoint | Description |
|----------|-------------|
| `gtfsoperators` | List all transit operators |
| `datafeeds` | Download GTFS schedule data |
| `TripUpdates` | Real-time trip updates (GTFS-RT) |
| `VehiclePositions` | Real-time vehicle locations |
| `ServiceAlerts` | Service disruption alerts |
| `StopMonitoring` | Arrivals at a specific stop |
| `lines` | Route/line information |
| `stops` | Stop locations |

### Operator Codes

| Operator | Code |
|----------|------|
| SF Muni | SF |
| BART | BA |
| Caltrain | CT |
| AC Transit | AC |
| Golden Gate Transit | GG |
| SamTrans | SM |
| VTA | VT |

### Example Queries

```bash
# List all operators
curl "http://api.511.org/transit/gtfsoperators?api_key=YOUR_KEY"

# Get Muni GTFS schedule data
curl "http://api.511.org/transit/datafeeds?api_key=YOUR_KEY&operator_id=SF" -o muni_gtfs.zip

# Real-time trip updates for Muni
curl "http://api.511.org/transit/TripUpdates?api_key=YOUR_KEY&agency=SF"

# Real-time vehicle positions for Muni
curl "http://api.511.org/transit/VehiclePositions?api_key=YOUR_KEY&agency=SF"

# Service alerts for BART
curl "http://api.511.org/transit/ServiceAlerts?api_key=YOUR_KEY&agency=BA"

# Stop monitoring (arrivals at a stop)
curl "http://api.511.org/transit/StopMonitoring?api_key=YOUR_KEY&agency=SF&stopCode=15184"

# Get all Muni lines
curl "http://api.511.org/transit/lines?api_key=YOUR_KEY&operator_id=SF"

# Get all Muni stops
curl "http://api.511.org/transit/stops?api_key=YOUR_KEY&operator_id=SF"
```

### Response Formats

- GTFS data: ZIP file containing CSV files
- GTFS-RT: Protocol Buffer (binary) or JSON
- SIRI endpoints: XML or JSON

Add `&format=json` for JSON responses where supported.

## BART Legacy API

### Authentication

Public API key available (no registration required):
```
MW9S-E7SL-26DU-VV8V
```

Or register for your own key at https://www.bart.gov/schedules/developers/api

### Base URL

```
http://api.bart.gov/api/
```

### Response Format

Default is XML. Add `&json=y` for JSON responses.

### Key Endpoints

| Endpoint | Command | Description |
|----------|---------|-------------|
| `etd.aspx` | `etd` | Real-time departure estimates |
| `stn.aspx` | `stns` | All station information |
| `stn.aspx` | `stninfo` | Single station details |
| `bsa.aspx` | `bsa` | Service advisories |
| `bsa.aspx` | `elev` | Elevator status |
| `bsa.aspx` | `count` | Train count |
| `sched.aspx` | `depart` | Trip planning (depart by) |
| `sched.aspx` | `arrive` | Trip planning (arrive by) |
| `route.aspx` | `routes` | All routes |
| `route.aspx` | `routeinfo` | Single route details |

### Station Codes

| Station | Code |
|---------|------|
| Embarcadero | EMBR |
| Montgomery | MONT |
| Powell | POWL |
| Civic Center | CIVC |
| 16th St Mission | 16TH |
| 24th St Mission | 24TH |
| Glen Park | GLEN |
| Balboa Park | BALB |
| Daly City | DALY |
| Colma | COLM |
| SFO Airport | SFIA |
| Millbrae | MLBR |
| Downtown Berkeley | DBRK |
| Oakland City Center | 12TH |
| MacArthur | MCAR |

Full list: https://api.bart.gov/docs/overview/abbrev.aspx

### Example Queries

```bash
# Real-time departures from Embarcadero
curl "http://api.bart.gov/api/etd.aspx?cmd=etd&orig=EMBR&key=MW9S-E7SL-26DU-VV8V&json=y"

# Departures filtered by direction (North/South)
curl "http://api.bart.gov/api/etd.aspx?cmd=etd&orig=EMBR&dir=n&key=MW9S-E7SL-26DU-VV8V&json=y"

# All station information
curl "http://api.bart.gov/api/stn.aspx?cmd=stns&key=MW9S-E7SL-26DU-VV8V&json=y"

# Single station details
curl "http://api.bart.gov/api/stn.aspx?cmd=stninfo&orig=EMBR&key=MW9S-E7SL-26DU-VV8V&json=y"

# Service advisories
curl "http://api.bart.gov/api/bsa.aspx?cmd=bsa&key=MW9S-E7SL-26DU-VV8V&json=y"

# Elevator status
curl "http://api.bart.gov/api/bsa.aspx?cmd=elev&key=MW9S-E7SL-26DU-VV8V&json=y"

# Current train count
curl "http://api.bart.gov/api/bsa.aspx?cmd=count&key=MW9S-E7SL-26DU-VV8V&json=y"

# Trip planning (depart now)
curl "http://api.bart.gov/api/sched.aspx?cmd=depart&orig=EMBR&dest=DALY&date=now&key=MW9S-E7SL-26DU-VV8V&json=y"

# Trip planning (arrive by time)
curl "http://api.bart.gov/api/sched.aspx?cmd=arrive&orig=EMBR&dest=DALY&time=5:00pm&key=MW9S-E7SL-26DU-VV8V&json=y"

# All routes
curl "http://api.bart.gov/api/route.aspx?cmd=routes&key=MW9S-E7SL-26DU-VV8V&json=y"

# Fare information
curl "http://api.bart.gov/api/sched.aspx?cmd=fare&orig=EMBR&dest=DALY&key=MW9S-E7SL-26DU-VV8V&json=y"
```

### Response Example (ETD)

```json
{
  "root": {
    "station": [{
      "name": "Embarcadero",
      "abbr": "EMBR",
      "etd": [{
        "destination": "Daly City",
        "abbreviation": "DALY",
        "estimate": [{
          "minutes": "3",
          "platform": "1",
          "direction": "South",
          "length": "10",
          "color": "BLUE"
        }]
      }]
    }]
  }
}
```

## Bay Wheels Bikeshare (GBFS)

### Authentication

No authentication required.

### Base URL

```
https://gbfs.lyft.com/gbfs/2.3/bay/en/
```

### Endpoints

| Endpoint | Description |
|----------|-------------|
| `gbfs.json` | Auto-discovery file |
| `system_information.json` | System metadata |
| `station_information.json` | All station locations and details |
| `station_status.json` | Real-time bike/dock availability |
| `free_bike_status.json` | Available floating bikes |
| `vehicle_types.json` | Types of vehicles available |

### Example Queries

```bash
# System information
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/system_information.json"

# All station locations
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/station_information.json"

# Real-time availability at all stations
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/station_status.json"

# Available floating bikes
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/free_bike_status.json"

# Vehicle types
curl "https://gbfs.lyft.com/gbfs/2.3/bay/en/vehicle_types.json"
```

### Response Example (Station Status)

```json
{
  "data": {
    "stations": [{
      "station_id": "123",
      "num_bikes_available": 5,
      "num_ebikes_available": 3,
      "num_docks_available": 10,
      "is_installed": true,
      "is_renting": true,
      "is_returning": true,
      "last_reported": 1706140800
    }]
  }
}
```

### Historical Data

Trip history data available at: https://lyft.com/bikes/bay-wheels/system-data

## GTFS and GTFS-RT

Both 511 and BART provide data in GTFS (General Transit Feed Specification) format:

### GTFS Static Files

Standard CSV files in a ZIP archive:
- `agency.txt` - Transit agency info
- `stops.txt` - Stop locations
- `routes.txt` - Route definitions
- `trips.txt` - Trip sequences
- `stop_times.txt` - Arrival/departure times
- `calendar.txt` - Service schedules

### GTFS-Realtime

Protocol Buffer format with three feed types:
- **TripUpdates** - Delays, cancellations, changed routes
- **VehiclePositions** - Real-time vehicle locations
- **ServiceAlerts** - Disruptions and announcements

Libraries for parsing:
- Python: `gtfs-realtime-bindings`
- JavaScript: `gtfs-realtime-bindings`
- Java: `gtfs-realtime-bindings`

## Best Practices

1. Cache static data (GTFS schedules) - updates infrequently
2. Poll real-time data appropriately (every 30-60 seconds)
3. Handle API errors gracefully - transit APIs can be unreliable
4. Use GTFS-RT for real-time, SIRI for stop-specific queries
5. Combine multiple APIs for comprehensive coverage

## Related Resources

- 511 Documentation: https://511.org/open-data/transit
- BART API Docs: https://api.bart.gov/docs/overview/index.aspx
- BART GTFS-RT: https://www.bart.gov/schedules/developers/gtfs-realtime
- GBFS Specification: https://github.com/MobilityData/gbfs
