# Route Alert User API

## About

The route alert user API allows a user to register, update, and create custom routes and preferences for receiving emailed "alerts" on those routes. The registration and password check API calls starting with "/user" are public.

## Alerts User Registration - /user

The /user/trip-register.json end point provides the means to send an alert user registration request. All requests require both a valid recaptcha response and a follow up email verification.

All API endpoints are prefixed by:

- /lmiga/user/

The registration end points do not require prior authentication, they are publicly available.

### POST trip-register.json

Submit an account for registration.

Payload

```json
{
  "email": "john@doe.com",
  "password": "requested password plain text",
  "format": "HTML" | "TEXT",
  "recaptchaResponse": "response"
}
```

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "message": "Registration successful. Check your email to verify your account."
  },
  "error": null
}
```

> [!NOTE]
> The email to the user will direct them to /Trips/VerifyAlertsRegistration, see trip-verify.json below.

### POST trip-check-email.json

Check to see if an email is available for registration.

Payload

```json
{
  "email": "check@this.com"
}
```

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "available": true
  },
  "error": null
}
```

### POST trip-password-reset-request.json

Request a password reset for the given user. The response is always successful to prevent email enumeration.

Payload

```json
{
  "email": "email@reset.com",
  "recaptchaResponse": "response"
}
```

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "message": "If an account exists with that email, a reset link has been sent."
  },
  "error": null
}
```

### POST trip-password-reset.json

Reset a user's password using the token received via email. Tokens expire after 1 hour and can only be used once.

Payload

```json
{
  "token": "uuid-token-from-email",
  "newPassword": "new_plaintext_password"
}
```

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "message": "Password has been reset successfully."
  },
  "error": null
}
```

Error Response — invalid or expired token (400 status)

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "INVALID_TOKEN",
    "message": "Invalid or expired reset token."
  }
}
```

### GET trip-verify.json

Takes on request parameter:

- code=xxx

Use this end point when the user clicks on the magic link in their email. Pass the code provided by the user to trip-verify.json?code=xxx. A successful response will mark the account as "email verified" which allows alert emails to be sent to it.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "message": "Email verified successfully."
  },
  "error": null
}
```

Already verified response (200 status)

```json
{
  "success": true,
  "data": {
    "message": "Email already verified."
  },
  "error": null
}
```

## Alerts User Account Maintenance - /user/trip

The account maintenance API requires prior authentication, see [Authentication](authentication.md). All API end points for the account maintenance start with:

- /lmiga/user/trip/

### POST resend-verification.json

Resend the email verification notification. Only applicable when the user's email has not yet been verified.

Successful Response (200 status)

```json
{
  "success": true,
  "data": "Verification email sent.",
  "error": null
}
```

Error Response — already verified (400 status)

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "ALREADY_VERIFIED",
    "message": "Email is already verified."
  }
}
```

### GET account.json

Retrieves the logged in user's account details.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "email": "users@email.com",
    "format": "HTML" | "TEXT",
    "emailVerified": true | false,
    "created": <ISO8601 timestamp>,
    "suspendAlertsPeriod": null | {
      "start": <ISO8601 timestamp>,
      "end": <ISO8601 timestamp>
    }
  },
  "error": null
}
```

### PUT account.json

Updates the user's account information. All fields are optional; only provided fields are updated. Changing the email address will set emailVerified to false and trigger a new verification email.

Payload

```json
{
  "email": "mynew@email.com",
  "password": "new_unencrypted_plaintext_password",
  "format": "HTML" | "TEXT",
  "suspendAlertsStart": "yyyy-MM-dd" | null,
  "suspendAlertsEnd": "yyyy-MM-dd" | null,
  "clearSuspendPeriod": true | false
}
```

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "email": "users@newemail.com",
    "format": "HTML" | "TEXT",
    "emailVerified": true | false,
    "created": <ISO8601 timestamp>,
    "suspendAlertsPeriod": null | {
      "start": <ISO8601 timestamp>,
      "end": <ISO8601 timestamp>
    }
  },
  "error": null
}
```

### DELETE account.json

Deletes the logged in user's account. All alert emails will cease.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "message": "Account deleted successfully."
  },
  "error": null
}
```

### POST logout.json

Logs the trip alerts user out by expiring the `alertsLoggedIn` cookie. Any admin session in the
same browser is left untouched — see [Logout](authentication.md#logout) for how this differs from
`/user/logout.json`, which ends every session.

Unlike the rest of `/user/trip/`, this endpoint does not require authentication. Expiring a cookie
the caller may not have is harmless, and logging out should never fail with a 403. Calling it
without a session returns the same success response.

This is also how an administrator stops [masquerading as a trip
user](../admin/admin-my-routes-users.md#become-user-masquerade) and returns to being just an
administrator, with no separate endpoint needed — for an ordinary trip user the same call is a
plain logout.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "success": true,
    "message": "Logged out"
  },
  "error": null
}
```

## Custom Routes

Registered trip alert users can create custom routes to receive email alerts on those routes. Route planning is a public endpoint; saving, updating, and deleting routes require authentication.

### POST /lmiga/routePlanner.json

Plans a route and returns its path. This endpoint is public (no authentication required).

Payload

```json
{
  "start": {
    "latLng": { "lat": 44.0, "lng": -88.0 },
    "address": "descriptive text" | null,
    "heading": <degrees clockwise from true north>     // optional, see Placement options
  },
  "end": {
    "latLng": { "lat": 44.0, "lng": -88.0 },
    "address": "descriptive text" | null,
    "snapToMainline": true | false,                    // optional, see Placement options
    "direction": "N" | "S" | "E" | "W"                 // optional, with snapToMainline
  },
  "waypoints": [
    { "lat": 44.0, "lng": -88.0 }, { "lat": 43.0, "lng": -87.0 }
    ],
  "keepToRamps": true | false,                         // optional, see Placement options
  // the following options are not required in the request
  "useStartDirection": true | false,
  "maxDistance": <meters>,
  "maxTravelTime": <seconds>,
  "metric": "DISTANCE" | "STATIC_TRAVEL_TIME" | "DYNAMIC_TRAVEL_TIME",
  "uTurnAngleThreshold": 135.0,
  "preferredName": null,
  "preferredName2": null,
  "leftTurnPenaltySec": 8.0,
  "rightTurnPenaltySec": 3.0,
  "minorTurnThresholdDeg": 10.0,
  "minorTurnPenaltyPerDeg": 0.02,
  "preferredRoadFactor": 0.2,
  "leaveRoadPenaltyFactor": 1.8,
  "avoidTolls": true | false,
  "tollSegmentPenaltyCost": <double>,
  "avoidHighways": true | false,
  "highwaySegmentPenaltyFactor": <double>,
  "allowEmergencyOnlyLinks": true | false,
  "expresswaySpeedInMetersPerSecond": 26.82,
  "majorArterialSpeedInMetersPerSecond": 17.88,
  "otherSpeedInMetersPerSecond": 11.18
}
```

**allowEmergencyOnlyLinks** (default false) lets the route use links only emergency vehicles may use, such as median crossovers.

#### Placement options

By default the start and the destination go on the road their **address** names, or on the nearest suitable road. Three optional fields place them the way a vehicle on an expressway is placed instead. They are meant for a driver heading to a place beside an expressway, such as a truck parking rest area:

| Field | Applies to | Description |
| --- | --- | --- |
| heading | start | The vehicle's heading in degrees clockwise from true north, as the browser's `coords.heading` gives it. The start goes on the carriageway travelling that way, and the route must start in that direction. If no carriageway near the start goes that way, the start goes on the nearest road and the route may start either way. Omit it, or send null, when the heading is unknown. |
| snapToMainline | end | When true, the destination goes on the through lanes of the nearest expressway within 1 km, not on a road nearer to it such as a rest area's own roads. The route then ends on that carriageway beside the destination, not inside a rest area. With no expressway within 1 km, the destination goes on the nearest road. |
| direction | end | `N`, `S`, `E` or `W`, only with **snapToMainline**: the direction of travel the destination serves. The carriageway signed for that direction is chosen when it is no more than 150 m farther away than the nearest one. (The Funks Grove northbound rest area, I-55 mile 149, is nearer to the southbound lanes than to its own.) |
| keepToRamps | request | When true, the route may leave a controlled-access expressway only by a ramp. It cannot turn around through a median link or a rest area. |

Each option replaces the address-based placement for the end it is set on. An end without one is placed as usual.

With these options, the route is the one behind the road distance that `tpimsGpsReport.json?roadDistance=true` gives for the same position, heading and parking lot. Send `"heading"`, `"snapToMainline": true` with the lot's **direction**, `"keepToRamps": true` and `"metric": "STATIC_TRAVEL_TIME"`; **lengthMeters** is then that road distance in meters.

```json
{
  "start": { "latLng": { "lat": 39.80, "lng": -89.65 }, "heading": 12.5 },
  "end":   { "latLng": { "lat": 39.89, "lng": -89.61 }, "snapToMainline": true, "direction": "N" },
  "keepToRamps": true,
  "metric": "STATIC_TRAVEL_TIME"
}
```

The placement options cannot be combined with **waypoints**.

Successful Response (200 status)

The route will be planned and the resulting route is returned. The response includes a **routeData** field containing the server's internal serialized route. This is an opaque JSON object — store it as-is and pass it back when saving or updating the route to avoid redundant route re-computation on the server.

```json
{
  "success": true,
  "data": {
    "path": [ { "lat": 44.0, "lng": -88.0 }, ... { "lat": 42.0, "lng": -86.0 } ],
    "lengthMeters": 1200.0,
    "routeData": { ... },
    "driveTimeSeconds": 72.0
  },
  "error": null
}
```

| Field | Description |
| --- | --- |
| path | The route's shape, from start to destination. |
| lengthMeters | The route's length in meters. |
| routeData | The planned route, opaque (see below). |
| driveTimeSeconds | Drive time over the route in seconds, from live traffic where available, otherwise at the speed limits. Only present when a placement option is used. |

> [!NOTE]
>   **routeData** is an opaque object. Do not modify or inspect its contents. Pass it unchanged to create.json or the update route endpoint to skip re-planning. If omitted from those requests, the server will re-plan the route from waypoints using default route options.

Live traffic for a planned route is a separate request: POST `{ "routeData": { ... } }` to `/lmiga/routeTraffic.json` (public). The response has the same fields as a stored route's [routeTraffic.json](#get-idroutetrafficjson): travel time, speed, congestion level, speed segments (**links**), incidents and road work.

Error Responses

| Status | error.code | When |
| --- | --- | --- |
| 400 | OUT_OF_COVERAGE | The start, the destination or a via point is outside the Travel Midwest coverage area. |
| 400 | INVALID_OPTIONS | The placement options are combined in a way they cannot be: with **waypoints**; **heading** on the destination; **snapToMainline** or **direction** on the start; **direction** without **snapToMainline**; or a **direction** other than N, S, E or W. |
| 400 | MALFORMED_REQUEST | The request body cannot be read. |
| 422 | NO_ROUTE | No route can be found between the locations. |
| 500 | ROUTE_FAILED | Planning failed unexpectedly. |

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "INVALID_OPTIONS",
    "message": "Via points cannot be combined with heading, snapToMainline or keepToRamps."
  }
}
```

### POST /lmiga/tripRouteCameras.json

Returns the cameras along a planned route, for showing camera views of the route. Like
routePlanner.json this endpoint is public — no authentication required.

Payload

```json
{
  "path": [
    { "lat": 42.0, "lng": -88.0 },
    { "lat": 41.9, "lng": -87.9 }
  ],
  "incidentDistances": [ 1200.0, 8400.0 ],
  "congestionDistance": 5300.0
}
```

- **path** (required) — the route geometry as an ordered list of points. At least two
  points are required; a request with fewer returns 400. Long paths are simplified
  before querying.
- **incidentDistances** (optional) — distances in metres along the route at which
  incidents occur, used to choose which camera to feature.
- **congestionDistance** (optional) — distance in metres along the route to the
  congestion of interest, used to choose which camera to feature.

Cameras are selected within a fixed buffer either side of the route. Exactly one camera
may be marked `featured` — the one nearest an incident, else nearest the congestion,
else nearest the route midpoint, preferring cameras close enough to actually see the
road.

#### Response

A GeoJSON FeatureCollection of Point features, one per camera. Feature properties:

- id — the camera external ID
- locDesc — the location description for the camera
- src — the name of the source agency operating the camera
- age — the formatted age of the most recent image, or "Unknown" for a disabled camera or one with
  no image. **Deprecated** — computed at request time, so the response can never be cached, and it
  wraps at 60 minutes; use `lastUpdated`. Still served, and will be removed once the Travel Midwest
  web app has switched over
- lastUpdated — the time this camera's newest image was taken, ISO-8601 with an explicit UTC offset,
  e.g. `"2026-09-09T11:52:03-05:00"`; `null` wherever `age` would say "Unknown"
- dis — true if the camera is disabled
- dirs — the available direction codes for the camera
- remUrls — direct image URLs for remote cameras, parallel to **dirs**; use the
  [/snapshot](../show-camera.md#image-urls) endpoint for cameras that are not remote
- distAlongRoute — the distance in metres from the start of the route to the camera
- featured — true for the single camera chosen as most relevant to the route
- xOff, yOff, xJust, yJust — offsets and justification used to place the icon to the
  side of the road

### Saved Route Endpoints

The following endpoints require authentication. All are prefixed by:

- /lmiga/user/trip/

#### GET routes.json

List all saved routes for the authenticated user, enriched with real-time traffic info.

Successful Response (200 status)

The list response uses a slim summary DTO — it does not include full alert preferences. Use GET {id}/route.json to retrieve the full configuration for a specific route.

```json
{
  "success": true,
  "data": [
    {
      "routeId": 123,
      "displayName": "Morning Commute",
      "noAlerts": false,
      "congestionLevel": "NON_CONGESTION",
      "travelTimeSeconds": 1234.5,
      "waypointCount": 2,
      "waypoints": [
        { "lat": 41.8, "lng": -87.6, "label": "Home" },
        { "lat": 42.0, "lng": -87.8, "label": "Work" }
      ]
    }
  ],
  "error": null
}
```

> [!NOTE]
>   **congestionLevel** and **travelTimeSeconds** are populated from live traffic data. They may be absent if the server could not load traffic for the route.

#### POST create.json

Save a new custom route with alert preferences.

If ***routeData*** (from the routePlanner.json response) is included, the server uses the pre-planned route directly, avoiding expensive re-computation. If omitted, the server re-plans the route from waypoints using default route options.

**Payload**

```json
{
  "displayName": "Morning Commute",
  "waypoints": [
    { "lat": 41.8, "lng": -87.6, "label": "Home" },
    { "lat": 42.0, "lng": -87.8, "label": "Work" }
  ],
  "preferences": {
    "noAlerts": false,
    "travelTime": true,
    "congestion": false,
    "construction": false,
    "incident": false,
    "weather": true,
    "allSevereIncidents": false,
    "speedThreshold": 1000.0,
    "frequency": 86400000,
    "daysOfWeek": {
      "monday": true, "tuesday": true, "wednesday": true,
      "thursday": true, "friday": true,
      "saturday": false, "sunday": false
    },
    "period": "06:00 to 18:00",
    "noIncidentsPeriod": null
  },
  "routeData": { ... }
}
```

~|=Field|=Required|=Description
~|displayName|yes|User-facing name for the route
~|waypoints|yes|At least 2 lat/lng points (start and end); each may include an optional **label** (address text)
~|preferences|no|Alert preferences (defaults applied if omitted)
~|routeData|no|Opaque route object from routePlanner.json response. If provided, the server skips re-planning.

> [!NOTE]
>   **period** and **noIncidentsPeriod** are serialized as strings in the format "HH:MM to HH:MM" (24-hour time). When sending values to the server (in create or update), use the same string format.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "routeId": 123,
    "displayName": "Morning Commute",
    "lengthMeters": 45678.9,
    "waypointCount": 2,
    "waypoints": [
      { "lat": 41.8, "lng": -87.6, "label": "Home" },
      { "lat": 42.0, "lng": -87.8, "label": "Work" }
    ],
    "noAlerts": false,
    "travelTime": true,
    "congestion": false,
    "construction": false,
    "incident": false,
    "weather": true,
    "allSevereIncidents": false,
    "speedThreshold": 1000.0,
    "frequency": 86400000,
    "daysOfWeek": { ... },
    "period": "06:00 to 18:00",
    "noIncidentsPeriod": null
  },
  "error": null
}
```

Error Response — invalid routeData (400 status)

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "INVALID_ROUTE_DATA",
    "message": "routeData contains no route sections"
  }
}
```

#### GET {id}/route.json

Get a specific saved route by its custom route ID.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "routeId": 123,
    "displayName": "Morning Commute",
    "lengthMeters": 45678.9,
    "waypointCount": 2,
    "waypoints": [
      { "lat": 41.8, "lng": -87.6, "label": "Home" },
      { "lat": 42.0, "lng": -87.8, "label": "Work" }
    ],
    "noAlerts": false,
    "travelTime": true,
    "congestion": false,
    "construction": false,
    "incident": false,
    "weather": true,
    "allSevereIncidents": false,
    "speedThreshold": 1000.0,
    "frequency": 86400000,
    "daysOfWeek": { ... },
    "period": "06:00 to 18:00",
    "noIncidentsPeriod": null
  },
  "error": null
}
```

#### GET {id}/routeMap.json

Get the stored route map data (path and routeData) for a saved route without re-planning.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "path": [ { "lat": 44.0, "lng": -88.0 }, ... ],
    "routeData": { ... },
    "lengthMeters": 45678.9
  },
  "error": null
}
```

#### GET {id}/routeTraffic.json

Get live traffic data for a stored route. Returns current travel time, speed, congestion level, speed segments, incidents, and road work along the route.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "travelTimeSeconds": 1234.5,
    "lengthMeters": 45678.9,
    "speedMetersPerSecond": 27.5,
    "speedLimitMph": 55.0,
    "congestionLevel": "NON_CONGESTION",
    "links": [
      { "c": [ { "lat": 44.0, "lng": -88.0 }, ... ], "s": 26.82 }
    ],
    "incidents": [
      {
        "externalId": "EVT-123",
        "description": "Major accident on I-90",
        "severity": "HIGH",
        "distanceAlongRouteMeters": 5432.1,
        "locationDescription": "I-90 near Lake Shore Drive",
        "lat": 41.88,
        "lng": -87.63,
        "popup": { ... }
      }
    ],
    "roadWork": [
      {
        "externalId": "CON-456",
        "description": "Lane closure",
        "severity": "MEDIUM",
        "distanceAlongRouteMeters": 8200.0,
        "locationDescription": "I-290 westbound",
        "lat": 41.87,
        "lng": -87.75,
        "popup": { ... }
      }
    ]
  },
  "error": null
}
```

> [!NOTE]
>   **links** contains speed segments for rendering color-coded traffic overlays. Each entry has **c** (array of lat/lng coordinates) and **s** (speed in meters per second).

#### GET {id}/routeWeather.json

Get weather alerts and winter road conditions for a stored route.

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "weatherAlerts": [ ... ],
    "winterConditions": [ ... ]
  },
  "error": null
}
```

#### PUT {id}/route.json

Update a saved route. All fields are optional — only provided fields are changed.

To update **only** the display name or alert preferences, send just those fields. To update the **route geometry**, include both **routeData** and **waypoints** (at least 2). This replaces the saved route path without requiring a full re-plan.

Payload

```json
{
  "displayName": "Updated Name",
  "preferences": {
    "noAlerts": false,
    "travelTime": true,
    "congestion": true,
    "construction": false,
    "incident": true,
    "weather": true,
    "allSevereIncidents": false,
    "speedThreshold": 1000.0,
    "frequency": 86400000,
    "daysOfWeek": {
      "monday": true, "tuesday": true, "wednesday": true,
      "thursday": true, "friday": true,
      "saturday": false, "sunday": false
    },
    "period": "06:00 to 18:00",
    "noIncidentsPeriod": null
  },
  "waypoints": [
    { "lat": 41.8, "lng": -87.6, "label": "Home" },
    { "lat": 42.0, "lng": -87.8, "label": "Work" }
  ],
  "routeData": { ... }
}
```

| Field | Required | Description |
| --- | --- | --- |
| displayName | no | New display name |
| preferences | no | Updated alert preferences |
| routeData | no | Opaque route object from routePlanner.json. If provided, **waypoints** is required. |
| waypoints | no | Required when routeData is provided (at least 2 points). Ignored otherwise. |

Successful Response (200 status)

```json
{
  "success": true,
  "data": {
    "routeId": 123,
    "displayName": "Updated Name",
    "lengthMeters": 45678.9,
    "waypointCount": 2,
    "waypoints": [ ... ],
    "noAlerts": false,
    "travelTime": true,
    "congestion": true,
    "construction": false,
    "incident": true,
    "weather": true,
    "allSevereIncidents": false,
    "speedThreshold": 1000.0,
    "frequency": 86400000,
    "daysOfWeek": { ... },
    "period": "06:00 to 18:00",
    "noIncidentsPeriod": null
  },
  "error": null
}
```

Error Response — routeData provided without waypoints (400 status)

```json
{
  "success": false,
  "data": null,
  "error": {
    "code": "MISSING_WAYPOINTS",
    "message": "waypoints (at least 2) required when updating route geometry"
  }
}
```

#### DELETE {id}/route.json

Delete a saved route.

Successful Response (200 status)

```json
{
  "success": true,
  "data": "Route deleted",
  "error": null
}
```

#### POST {id}/send-now.json

Send a one-off alert email immediately for a saved route. Optionally accepts unsaved preference overrides from the UI dialog to use instead of the route's saved preferences.

Payload (optional — send empty body or omit to use saved preferences)

```json
{
  "noAlerts": false,
  "travelTime": true,
  "congestion": true,
  "construction": false,
  "incident": true,
  "weather": true,
  "allSevereIncidents": false,
  "speedThreshold": 1000.0,
  "frequency": 86400000,
  "daysOfWeek": { ... },
  "period": "06:00 to 18:00",
  "noIncidentsPeriod": null
}
```

Successful Response (200 status)

```json
{
  "success": true,
  "data": "Alert email sent successfully.",
  "error": null
}
```

Error Response — email not verified (400 status)

```
{
  "success": false,
  "data": null,
  "error": {
    "code": "EMAIL_NOT_VERIFIED",
    "message": "Please verify your email address before sending alerts."
  }
}
```
