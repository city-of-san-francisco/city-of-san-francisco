# San Francisco Housing & Building Permits Data Skill

This skill enables querying San Francisco housing and building data including permits, development pipeline, affordable housing projects, and property information through the DataSF open data portal.

## Overview

San Francisco provides comprehensive data on building activity, housing development, and property information. This data is valuable for tracking construction, analyzing development trends, and understanding housing availability.

## Authentication

No API key required. Data is accessed via the Socrata Open Data API (SODA).

## Key Datasets

| Dataset | ID | Description | Update Frequency |
|---------|-----|-------------|------------------|
| Building Permits | p4e4-a5a7 | All permits since 2013 | Daily/Weekly |
| Development Pipeline | k55i-dnjd | Major projects in planning/construction | Quarterly |
| Affordable Housing Pipeline | aaxw-2cb8 | Affordable housing projects | Quarterly |
| Building Permit Addenda | 22qx-2acm | Permit amendments | Daily |
| Permit Contacts | 22qx-2acm | Contractor information | Daily |

## Building Permits

### Endpoint

```
https://data.sfgov.org/resource/p4e4-a5a7.json
```

### Key Fields

| Field | Description |
|-------|-------------|
| `permit_number` | Unique permit identifier |
| `permit_type` | Permit type code |
| `permit_type_definition` | Permit type description |
| `permit_creation_date` | When permit was created |
| `filed_date` | When permit was filed |
| `issued_date` | When permit was issued |
| `completed_date` | When work was completed |
| `status` | Current permit status |
| `status_date` | Date of status change |
| `description` | Work description |
| `street_number` | Street number |
| `street_name` | Street name |
| `street_suffix` | Street suffix (ST, AVE, etc.) |
| `unit` | Unit number |
| `zipcode` | ZIP code |
| `neighborhoods_analysis_boundaries` | Neighborhood |
| `supervisor_district` | District number |
| `estimated_cost` | Estimated project cost |
| `revised_cost` | Revised cost |
| `existing_use` | Current building use |
| `proposed_use` | Proposed building use |
| `existing_units` | Current unit count |
| `proposed_units` | Proposed unit count |
| `plansets` | Number of plan sets |
| `location` | GeoJSON point |

### Permit Types

| Type | Description |
|------|-------------|
| 1 | New Construction |
| 2 | Demolition |
| 3 | Alterations |
| 4 | Additions |
| 5 | Grading |
| 6 | Sign |
| 7 | Mechanical |
| 8 | Electrical |

### Permit Status Values

- Filed
- Issued
- Complete
- Expired
- Cancelled
- Withdrawn
- Suspended
- Reinstated

### Example Queries

```bash
# Recent permits
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$order=filed_date DESC&\$limit=50"

# Permits on a specific street
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?street_name=MARKET"

# Permits at a specific address
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?street_number=123&street_name=MAIN"

# New construction permits
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?permit_type=1"

# Permits by neighborhood
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?neighborhoods_analysis_boundaries=Mission"

# Issued permits in date range
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=issued_date between '2026-01-01' and '2026-01-31'"

# High-value permits (over $1M)
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=estimated_cost > 1000000&\$order=estimated_cost DESC"

# Permits adding housing units
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=proposed_units > existing_units"

# Permit counts by neighborhood
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$select=neighborhoods_analysis_boundaries,count(*)&\$group=neighborhoods_analysis_boundaries&\$order=count(*) DESC"

# Permits by status
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$select=status,count(*)&\$group=status"

# Search permit descriptions
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=description like '%ADU%'"
```

### Response Example

```json
[
  {
    "permit_number": "202601010001",
    "permit_type": "3",
    "permit_type_definition": "alterations",
    "permit_creation_date": "2026-01-15T00:00:00.000",
    "filed_date": "2026-01-15T00:00:00.000",
    "issued_date": "2026-01-20T00:00:00.000",
    "status": "issued",
    "description": "KITCHEN AND BATHROOM REMODEL",
    "street_number": "123",
    "street_name": "MAIN",
    "street_suffix": "ST",
    "zipcode": "94105",
    "neighborhoods_analysis_boundaries": "Financial District",
    "estimated_cost": "75000",
    "existing_use": "apartments",
    "proposed_use": "apartments",
    "existing_units": "1",
    "proposed_units": "1"
  }
]
```

## Development Pipeline

### Endpoint

```
https://data.sfgov.org/resource/k55i-dnjd.json
```

Tracks major development projects from planning through completion.

### Key Fields

| Field | Description |
|-------|-------------|
| `project_id` | Unique project identifier |
| `project_name` | Project name |
| `project_status` | Current status |
| `address` | Project address |
| `planning_neighborhood` | Neighborhood |
| `supervisor_district` | District |
| `units` | Total proposed units |
| `affordable_units` | Affordable units |
| `net_units` | Net new units |
| `commercial_sqft` | Commercial square footage |
| `retail_sqft` | Retail square footage |
| `office_sqft` | Office square footage |
| `entitled_date` | When project was entitled |
| `first_construction_date` | Construction start |
| `completion_date` | Completion date |

### Project Status Values

- Planning Filed
- Planning Approved
- Building Permit Filed
- Building Permit Issued
- Under Construction
- Completed

### Example Queries

```bash
# All pipeline projects
curl "https://data.sfgov.org/resource/k55i-dnjd.json"

# Projects under construction
curl "https://data.sfgov.org/resource/k55i-dnjd.json?project_status=Under%20Construction"

# Large projects (100+ units)
curl "https://data.sfgov.org/resource/k55i-dnjd.json?\$where=units >= 100&\$order=units DESC"

# Projects by neighborhood
curl "https://data.sfgov.org/resource/k55i-dnjd.json?planning_neighborhood=Mission"

# Projects with affordable units
curl "https://data.sfgov.org/resource/k55i-dnjd.json?\$where=affordable_units > 0"

# Total units by neighborhood
curl "https://data.sfgov.org/resource/k55i-dnjd.json?\$select=planning_neighborhood,sum(units) as total_units&\$group=planning_neighborhood&\$order=total_units DESC"

# Recently completed projects
curl "https://data.sfgov.org/resource/k55i-dnjd.json?\$where=completion_date > '2025-01-01'&\$order=completion_date DESC"
```

## Affordable Housing Pipeline

### Endpoint

```
https://data.sfgov.org/resource/aaxw-2cb8.json
```

Tracks affordable housing projects with city involvement.

### Key Fields

| Field | Description |
|-------|-------------|
| `project_id` | Project identifier |
| `project_name` | Project name |
| `project_status` | Current status |
| `address` | Project address |
| `neighborhood` | Neighborhood |
| `total_units` | Total units |
| `affordable_units` | Affordable units |
| `ami_levels` | Income levels served |
| `funding_sources` | City funding sources |
| `developer` | Developer name |

### Example Queries

```bash
# All affordable housing projects
curl "https://data.sfgov.org/resource/aaxw-2cb8.json"

# Projects in planning
curl "https://data.sfgov.org/resource/aaxw-2cb8.json?project_status=In%20Planning"

# Projects by neighborhood
curl "https://data.sfgov.org/resource/aaxw-2cb8.json?neighborhood=Mission"

# Large affordable projects
curl "https://data.sfgov.org/resource/aaxw-2cb8.json?\$where=affordable_units >= 50&\$order=affordable_units DESC"

# Total affordable units by neighborhood
curl "https://data.sfgov.org/resource/aaxw-2cb8.json?\$select=neighborhood,sum(affordable_units) as units&\$group=neighborhood&\$order=units DESC"
```

## Common Analysis Patterns

### Construction Activity Trends

```bash
# Monthly permit counts
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$select=date_trunc_ym(filed_date) as month,count(*)&\$group=month&\$order=month"

# Permits by type over time
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$select=date_trunc_y(filed_date) as year,permit_type_definition,count(*)&\$group=year,permit_type_definition&\$order=year"
```

### Housing Production

```bash
# Net new units by year
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$select=date_trunc_y(issued_date) as year,sum(proposed_units - existing_units) as net_units&\$where=proposed_units > existing_units&\$group=year&\$order=year"

# ADU permits
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=description like '%ACCESSORY DWELLING%' OR description like '%ADU%'"
```

### Geographic Analysis

```bash
# Permits near a location
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$where=within_circle(location, 37.7749, -122.4194, 500)"

# Construction value by neighborhood
curl "https://data.sfgov.org/resource/p4e4-a5a7.json?\$select=neighborhoods_analysis_boundaries,sum(estimated_cost) as total_value&\$group=neighborhoods_analysis_boundaries&\$order=total_value DESC"
```

## Data Considerations

1. **Large Dataset**: Building permits has 1M+ records; always use filters
2. **Update Lag**: Permits may take days to appear after filing
3. **Cost Estimates**: Estimated costs are often revised
4. **Unit Counts**: May not reflect final approved units
5. **Pipeline Data**: Quarterly snapshots, not real-time

## Best Practices

1. Use date filters to limit data volume
2. Filter by status for active permits only
3. Use `$select` to request only needed fields
4. Combine with neighborhood boundaries for mapping
5. Cross-reference permit numbers for related records

## Related Resources

- SF Property Information Map: https://sfplanninggis.org/pim/
- Planning Department: https://sfplanning.org
- Building Inspection: https://sfdbi.org
- Dataset Explainer: https://sfdigitalservices.gitbook.io/dataset-explainers
