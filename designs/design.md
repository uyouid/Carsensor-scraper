# Design

## Block diagram
![block diagram](./block_diagram.drawio.png)

## Sequence diagram
```mermaid
sequenceDiagram
  actor SorM as Scheduler or Manual
  participant Scraper
  participant Website
  participant Mongodb

  SorM->>Scraper: request
  Scraper->>Website: request
  Website-->>Scraper: return
  Scraper->>Scraper: format data
  Scraper->>Mongodb: create records
  Mongodb-->>Scraper: return
  Scraper-->>SorM: return
```
