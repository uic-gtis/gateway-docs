# Truck Parking Reports

## About

[Truck Parking Information System (TPIMS)](https://truckparking.travelmidwest.com/) provides parking lot locations and stall availability information.

## Truck Parking GPS Report

The truck parking GPS report accepts a latitude and longitude, returning a list of truck parking lots sorted by distance from the provided coordinates.

By default the distance is a straight line. In [road distance mode](#road-distance-mode) the nearest lots are ranked by driving distance instead, and each gets a drive time.

### Request

```console
https://travelmidwest.com/lmiga/tpimsGpsReport.json
```

A POST parameter named "currentPosition" is required as input. See section 5.3 of https://www.w3.org/TR/geolocation-API.

- (((
coords — Coordinates from HTML GeoLocation API's getCurrentPosition() method. See also [w3schools](https://www.w3schools.com/html/html5_geolocation.asp) and [w3.org](https://www.w3.org/TR/geolocation-API/).
- (((
| Property | Returns |
| --- | --- |
| coords.latitude | The latitude as a decimal number (always returned) |
| coords.longitude | The longitude as a decimal number (always returned) |
| coords.accuracy | The accuracy of position (always returned) |
| coords.altitude | The altitude in meters above the mean sea level (returned if available) |
| coords.altitudeAccuracy | The altitude accuracy of position (returned if available) |
| coords.heading | The heading as degrees clockwise from North (returned if available) |
| coords.speed | The speed in meters per second (returned if available) |

- timestamp — The date/time of the response (returned if available)

Two optional query parameters select [road distance mode](#road-distance-mode):

- roadDistance — `true` to rank the nearest lots by driving distance. Default `false`.
- limit — how many of the lots nearest in a straight line to route to. Default 20, at most 40. Ignored unless `roadDistance=true`.

### Response

The response will consist of a list of truck parking lot objects and distInMiles:

- lot
  - siteId - unique string identifying the parking lot
  - name - string name of the parking lot
  - timestamp - string timestamp of when lot availability data was last updated is ISO 8601 format
  - availableSpots - string representing number of stalls open for parking
  - capacity - string representing number of stalls in parking lot
  - exit - highway exit to reach parking lot
  - highway - string name of highway or expressway lot is located on
  - milePost - string milepost number where lot is located on highway
  - amenities - array of strings representing amenities at the parking lot
  - images - array of string URLs of images for parking lot
  - trustData - boolean true or false
  - open - boolean true or false
  - trend - string Clearing, Steady, Filling, or Unknown
  - lotUrl - string URL of the lot's own web page, or null
- distanceInMiles - float number distance from currentPosition to the lot
- roadDistanceInMiles - float number driving distance from currentPosition to the highway beside the lot. Road distance mode only, and only when the lot was routed to.
- driveTimeInMinutes - float number drive time over that route, using current traffic where it is known and speed limits elsewhere. Present whenever roadDistanceInMiles is.
- distanceType - string `road` when the lot is ranked by roadDistanceInMiles, `straightLine` when it is ranked by distanceInMiles. Road distance mode only.

In the default mode distanceInMiles is the straight-line distance and the last three fields are left out.

### Example

Request with GPS coordinates in Peoria, Illinois:

```console
curl 'https://testing81.travelmidwest.com/lmiga/tpimsGpsReport.json' -H 'Accept: application/json' --data-raw '{"coords": {"accuracy":228,"altitude":null,"altitudeAccuracy":null,"heading":null,"latitude":40.69365,"longitude":-89.58899,"speed":null},"timestamp":1710253937081}'
```

Response:

```json
[{
        "distanceInMiles": 18.881216217486024,
        "lot": {
            "siteId": "IL00074IE011400005",
            "availableSpots": "21",
            "capacity": "25",
            "timestamp": "2024-03-12T14:33:21.331Z",
            "exit": "",
            "highway": "EB I-74",
            "milePost": "114.0",
            "amenities": [],
            "images": [],
            "trustData": true,
            "open": true,
            "trend": "Clearing"
        }
    }, {
        "distanceInMiles": 19.549926716708704,
        "lot": {
            "siteId": "IL00074IW011400006",
            "availableSpots": "12",
            "capacity": "18",
            "timestamp": "2024-03-12T14:32:50.351Z",
            "exit": "",
            "highway": "WB I-74",
            "milePost": "114.0",
            "amenities": [],
            "images": [],
            "trustData": true,
            "open": true,
            "trend": "Filling"
        }
    }, {
        "distanceInMiles": 29.183996303699008,
        "lot": {
            "siteId": "IL00074IW006200004",
            "availableSpots": "4",
            "capacity": "12",
            "timestamp": "2024-03-12T14:33:21.516Z",
            "exit": "",
            "highway": "WB I-74",
            "milePost": "62.0",
            "amenities": [],
            "images": [],
            "trustData": true,
            "open": true,
            "trend": "Steady"
        }
    }, {
        "distanceInMiles": 29.335122706946592,
        "lot": {
            "siteId": "IL00074IE006200001",
            "availableSpots": "9",
            "capacity": "13",
            "timestamp": "2024-03-12T14:32:48.756Z",
            "exit": "",
            "highway": "EB I-74",
            "milePost": "62.0",
            "amenities": [],
            "images": [],
            "trustData": true,
            "open": true,
            "trend": "Steady"
        }
    }
]
```

### Road distance mode

> [!NOTE]
> Not yet available: road distance mode is added by
> [gateway #603](https://github.com/uic-gtis/gateway/pull/603). It reaches the testing websites
> when that pull request is merged, and production when it is deployed there. Until then the
> server ignores `roadDistance` and `limit` and returns the straight-line report.

A straight line can rank a lot behind the driver, or across the median, ahead of one a few miles on along their own side of the road. With `roadDistance=true` the report routes from currentPosition to the `limit` lots nearest in a straight line and ranks those lots by driving distance.

- **The heading matters.** Send `coords.heading`, in degrees clockwise from north. It places the vehicle on the side of a divided highway that it is traveling, and the route starts in that direction. Browsers often report a null heading; work it out from two successive positions instead. With no heading the vehicle is placed on the nearest road, in either direction.
- **Routes end on the highway beside the lot**, on the lot's side of the road, not inside the rest area.
- **Routes leave an interstate only by a ramp**, never through a median crossover, so a lot on the far side of the median is as far as the drive out to an interchange and back.
- **Ordering.** The routed lots come first, in order of roadDistanceInMiles. A routed lot that could not be reached keeps its straight-line distance, is marked `straightLine`, and is placed among them by that distance. The lots beyond `limit` follow in straight-line order, also marked `straightLine`.
- **Lots outside the coverage area cannot be routed to.** Only lots inside the Travel Midwest coverage area can be routed to; the others are always `straightLine`. A currentPosition outside the coverage area gets the default straight-line report.
- **Time.** Routing to 20 lots takes about half a second, and up to about 1.5 seconds for 40. A report waits at most 8 seconds; a lot not routed by then is marked `straightLine`.

### Road distance example

A truck northbound on I-57 south of Effingham, Illinois, routing to the 4 nearest lots:

```console
curl 'https://testing81.travelmidwest.com/lmiga/tpimsGpsReport.json?roadDistance=true&limit=4' -H 'Content-Type: application/json' -H 'Accept: application/json' --data-raw '{"coords": {"accuracy":10,"altitude":null,"altitudeAccuracy":null,"heading":78,"latitude":39.14277,"longitude":-88.5476,"speed":29},"timestamp":1765290000000}'
```

Response, showing the first five entries with each `lot` cut down to four fields:

```json
[{
        "distanceInMiles": 4.031378338537463,
        "lot": {"siteId": "IL00057IN016500044", "name": "Green Creek", "highway": "NB I-57", "milePost": "165.0"},
        "roadDistanceInMiles": 4.9712325635011485,
        "driveTimeInMinutes": 4.450232692285775,
        "distanceType": "road"
    }, {
        "distanceInMiles": 8.37226940354757,
        "lot": {"siteId": "IL00070IW008700045", "name": "National Trail", "highway": "WB I-70", "milePost": "87.0"},
        "roadDistanceInMiles": 11.52904330425217,
        "driveTimeInMinutes": 10.361942804731784,
        "distanceType": "road"
    }, {
        "distanceInMiles": 8.664599506614698,
        "lot": {"siteId": "IL00070IE008600051", "name": "National Trail", "highway": "EB I-70", "milePost": "86.0"},
        "roadDistanceInMiles": 20.514059607703146,
        "driveTimeInMinutes": 18.207678773942675,
        "distanceType": "road"
    }, {
        "distanceInMiles": 4.604203658978682,
        "lot": {"siteId": "IL00057IS016500018", "name": "Green Creek", "highway": "SB I-57", "milePost": "165.0"},
        "roadDistanceInMiles": 25.74720205894989,
        "driveTimeInMinutes": 22.322325547803487,
        "distanceType": "road"
    }, {
        "distanceInMiles": 43.89738764144063,
        "lot": {"siteId": "IL00057IN011400033", "name": "Post Oak", "highway": "NB I-57", "milePost": "114.0"},
        "distanceType": "straightLine"
    }
]
```

Green Creek southbound is the second-nearest lot in a straight line (4.6 miles), but it is across the median. The truck has to drive on to an interchange and come back, so it ranks fourth, at 25.7 miles. Post Oak, beyond the limit of 4, follows in straight-line order. The drive times in this example were worked out from speed limits.

## Truck Parking Report

The truck parking report returns a list of all known truck parking lots in the coverage area.

### Request

```console
https://travelmidwest.com/lmiga/tpimsReport.json
```

### Response

The response will consist of a list of truck parking lot objects, each with the following fields:

- siteId - unique string identifying the parking lot
- name - string name of the parking lot
- timestamp - string timestamp of when lot availability data was last updated is ISO 8601 format
- availableSpots - string representing number of stalls open for parking
- capacity - string representing number of stalls in parking lot
- exit - highway exit to reach parking lot
- highway - string name of highway or expressway lot is located on
- milePost - string milepost number where lot is located on highway
- amenities - array of strings representing amenities at the parking lot
- images - array of string URLs of images for parking lot
- trustData - boolean true or false
- open - boolean true or false
- trend - string Clearing, Steady, Filling, or Unknown
- lotUrl - string URL of the lot's own web page, or null
