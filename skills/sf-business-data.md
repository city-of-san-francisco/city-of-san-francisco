# San Francisco Business & Economic Data Skill

This skill enables querying San Francisco business and economic data including registered businesses, restaurant health inspections, city contracts, and economic indicators through the DataSF open data portal.

## Overview

San Francisco provides comprehensive data on businesses operating in the city, health inspections, city spending, and economic activity. This data supports business directories, market analysis, and transparency applications.

## Authentication

No API key required. Data is accessed via the Socrata Open Data API (SODA).

## Key Datasets

| Dataset | ID | Description | Update Frequency |
|---------|-----|-------------|------------------|
| Registered Business Locations | g8m3-pdis | All registered businesses | Weekly (Tuesdays) |
| Restaurant Health Scores | pyih-qa8i | Health inspection results | Varies |
| Health Inspection Violations | f29f-c3np | Detailed violations | Varies |
| Supplier Contracts | cqi5-hm2d | City vendor contracts | Varies |
| City Employee Salaries | 88g8-5mnd | Employee compensation | Annual |

## Registered Business Locations

### Endpoint

```
https://data.sfgov.org/resource/g8m3-pdis.json
```

One of the most popular datasets (~10k API calls/day).

### Key Fields

| Field | Description |
|-------|-------------|
| `ttxid` | Business account number |
| `certificate_number` | Business certificate |
| `ownership_name` | Legal owner name |
| `dba_name` | Doing Business As name |
| `full_business_address` | Complete address |
| `street_address` | Street address |
| `city` | City |
| `state` | State |
| `source_zipcode` | ZIP code |
| `business_start_date` | When business started |
| `business_end_date` | When business closed (if applicable) |
| `location_start_date` | When at current location |
| `location_end_date` | When left location |
| `naic_code` | NAICS industry code |
| `naic_code_description` | Industry description |
| `parking_tax` | Subject to parking tax |
| `transient_occupancy_tax` | Subject to hotel tax |
| `lic` | License type |
| `neighborhoods_analysis_boundaries` | Neighborhood |
| `supervisor_district` | District number |
| `location` | GeoJSON point |

### Business Status

- Active businesses have no `business_end_date`
- Closed businesses have a `business_end_date` value

### Example Queries

```bash
# All active businesses
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=business_end_date IS NULL&\$limit=100"

# Search by business name
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=dba_name like '%COFFEE%'"

# Businesses in a neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?neighborhoods_analysis_boundaries=Mission"

# Businesses by industry (NAICS code)
curl "https://data.sfgov.org/resource/g8m3-pdis.json?naic_code=722511"

# Restaurants (NAICS 722)
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=naic_code like '722%'"

# Recently opened businesses
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=business_start_date > '2025-01-01'&\$order=business_start_date DESC"

# Businesses at a specific address
curl "https://data.sfgov.org/resource/g8m3-pdis.json?street_address=123%20MAIN%20ST"

# Businesses by ZIP code
curl "https://data.sfgov.org/resource/g8m3-pdis.json?source_zipcode=94110"

# Count by neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=neighborhoods_analysis_boundaries,count(*)&\$where=business_end_date IS NULL&\$group=neighborhoods_analysis_boundaries&\$order=count(*) DESC"

# Count by industry
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=naic_code_description,count(*)&\$where=business_end_date IS NULL&\$group=naic_code_description&\$order=count(*) DESC&\$limit=20"

# Hotels (transient occupancy tax)
curl "https://data.sfgov.org/resource/g8m3-pdis.json?transient_occupancy_tax=true"

# Businesses near a location
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$where=within_circle(location, 37.7749, -122.4194, 500)"
```

### Response Example

```json
[
  {
    "ttxid": "0012345-00-001",
    "certificate_number": "12345",
    "ownership_name": "SMITH JOHN",
    "dba_name": "JOHN'S COFFEE SHOP",
    "full_business_address": "123 MAIN ST, San Francisco, CA 94105",
    "street_address": "123 MAIN ST",
    "city": "San Francisco",
    "state": "CA",
    "source_zipcode": "94105",
    "business_start_date": "2020-01-15T00:00:00.000",
    "naic_code": "722515",
    "naic_code_description": "Snack and Nonalcoholic Beverage Bars",
    "neighborhoods_analysis_boundaries": "Financial District",
    "supervisor_district": "3",
    "location": {
      "type": "Point",
      "coordinates": [-122.3964, 37.7912]
    }
  }
]
```

## Restaurant Health Scores

### Endpoint

```
https://data.sfgov.org/resource/pyih-qa8i.json
```

### Key Fields

| Field | Description |
|-------|-------------|
| `business_id` | Business identifier |
| `business_name` | Restaurant name |
| `business_address` | Address |
| `business_city` | City |
| `business_postal_code` | ZIP code |
| `inspection_id` | Inspection identifier |
| `inspection_date` | Date of inspection |
| `inspection_score` | Score (0-100) |
| `inspection_type` | Type of inspection |
| `violation_id` | Violation identifier |
| `violation_description` | Violation details |
| `risk_category` | Risk level |

### Inspection Types

- Routine - Unscheduled
- Routine - Scheduled
- Reinspection/Followup
- Complaint
- New Ownership
- New Construction

### Example Queries

```bash
# Recent inspections
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$order=inspection_date DESC&\$limit=100"

# Search by restaurant name
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$where=business_name like '%PIZZA%'"

# Low scores (below 80)
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$where=inspection_score < 80&\$order=inspection_score"

# High scores (90+)
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$where=inspection_score >= 90&\$order=inspection_date DESC"

# Inspections by ZIP code
curl "https://data.sfgov.org/resource/pyih-qa8i.json?business_postal_code=94110"

# Inspections at a specific address
curl "https://data.sfgov.org/resource/pyih-qa8i.json?business_address=123%20MAIN%20ST"

# Average score by ZIP code
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$select=business_postal_code,avg(inspection_score)&\$group=business_postal_code&\$order=avg(inspection_score) DESC"

# High-risk violations
curl "https://data.sfgov.org/resource/pyih-qa8i.json?risk_category=High%20Risk"

# Recent routine inspections
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$where=inspection_type like '%Routine%' AND inspection_date > '2025-01-01'&\$order=inspection_date DESC"
```

## Common NAICS Codes

| Code | Description |
|------|-------------|
| 722511 | Full-Service Restaurants |
| 722513 | Limited-Service Restaurants |
| 722515 | Snack and Nonalcoholic Beverage Bars |
| 445110 | Supermarkets and Grocery Stores |
| 448140 | Family Clothing Stores |
| 453220 | Gift, Novelty, and Souvenir Stores |
| 531110 | Lessors of Residential Buildings |
| 541110 | Offices of Lawyers |
| 541211 | Offices of CPAs |
| 621111 | Offices of Physicians |

## City Contracts and Spending

### Supplier Contracts

```bash
# Recent contracts
curl "https://data.sfgov.org/resource/cqi5-hm2d.json?\$order=contract_date DESC&\$limit=50"

# Contracts by vendor
curl "https://data.sfgov.org/resource/cqi5-hm2d.json?\$where=vendor_name like '%ACME%'"

# Large contracts
curl "https://data.sfgov.org/resource/cqi5-hm2d.json?\$where=contract_amount > 1000000&\$order=contract_amount DESC"
```

### Employee Salaries

```bash
# Highest paid employees
curl "https://data.sfgov.org/resource/88g8-5mnd.json?\$order=total_compensation DESC&\$limit=100"

# Employees by department
curl "https://data.sfgov.org/resource/88g8-5mnd.json?department=Police"

# Average salary by department
curl "https://data.sfgov.org/resource/88g8-5mnd.json?\$select=department,avg(total_compensation)&\$group=department&\$order=avg(total_compensation) DESC"
```

## Common Analysis Patterns

### Business Trends

```bash
# New businesses by month
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=date_trunc_ym(business_start_date) as month,count(*)&\$group=month&\$order=month DESC&\$limit=24"

# Business closures by month
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=date_trunc_ym(business_end_date) as month,count(*)&\$where=business_end_date IS NOT NULL&\$group=month&\$order=month DESC&\$limit=24"

# Net business growth by neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=neighborhoods_analysis_boundaries,count(*)&\$where=business_start_date > '2025-01-01' AND business_end_date IS NULL&\$group=neighborhoods_analysis_boundaries&\$order=count(*) DESC"
```

### Industry Analysis

```bash
# Restaurant density by neighborhood
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=neighborhoods_analysis_boundaries,count(*)&\$where=naic_code like '722%' AND business_end_date IS NULL&\$group=neighborhoods_analysis_boundaries&\$order=count(*) DESC"

# Retail vs service businesses
curl "https://data.sfgov.org/resource/g8m3-pdis.json?\$select=naic_code_description,count(*)&\$where=business_end_date IS NULL&\$group=naic_code_description&\$order=count(*) DESC&\$limit=50"
```

### Health Score Analysis

```bash
# Average scores over time
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$select=date_trunc_ym(inspection_date) as month,avg(inspection_score)&\$group=month&\$order=month"

# Restaurants with multiple low scores
curl "https://data.sfgov.org/resource/pyih-qa8i.json?\$select=business_name,business_address,count(*),avg(inspection_score)&\$where=inspection_score < 80&\$group=business_name,business_address&\$having=count(*) > 1"
```

## Data Considerations

1. **Business Registration**: Not all businesses are registered; some may be exempt
2. **Update Lag**: Weekly updates mean new businesses may take up to a week to appear
3. **Address Changes**: Business may have multiple records if they moved
4. **Health Scores**: Not all food establishments are inspected with the same frequency
5. **NAICS Codes**: Some businesses may have incorrect or outdated codes

## Best Practices

1. Filter for active businesses (`business_end_date IS NULL`)
2. Use NAICS codes for industry filtering
3. Combine with neighborhood boundaries for mapping
4. Cross-reference health scores with business registrations
5. Consider seasonal patterns in business openings/closings

## Related Resources

- SF Business Portal: https://sfgov.org/businessportal
- Health Department: https://www.sfdph.org
- Dataset Explainer: https://sfdigitalservices.gitbook.io/dataset-explainers/registered-business-locations-faq
- NAICS Codes: https://www.census.gov/naics/
