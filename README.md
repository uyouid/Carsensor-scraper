# Carsensor-scraper
This is scraping app from [carsensor website](https://www.carsensor.net/usedcar/index.html). This app is to fetch used car information from website and insert records into mongodb.

## Design
- See [design.md](https://github.com/uyouid/Carsensor-scraper/blob/main/designs/design.md).

## How to run app
- Run mongodb
  - See [README.md](https://github.com/uyouid/Carsensor-scraper/blob/main/app/mongodb/README.md) in `app/mongodb` folder.
- Run scraper
  - See [README.md](https://github.com/uyouid/Carsensor-scraper/blob/main/app/scraper/README.md) in `app/scraper` folder.

If scraper is successful, we can see records in mongodb collection.
![mongodb collection](./images/mongodb_viewing_collection.png)

## License
Licensed under the [MIT License](https://github.com/uyouid/Carsensor-scraper/blob/main/LICENSE).
