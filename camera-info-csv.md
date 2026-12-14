# cameraInfo.csv

## About

The Gateway provides camera snapshot images throughout its coverage area in the form of camera icons on its maps and images in its camera report.

The publicly available `cameraInfo.csv` web service provides [metadata](https://en.wikipedia.org/wiki/Metadata) for the cameras in the Gateway/TravelMidwest.com coverage area with locations and image URLs:

```
https://travelmidwest.com/lmiga/cameraInfo.csv
```

Output is in [comma-separated values (CSV)](https://en.wikipedia.org/wiki/Comma-separated_values) ASCII format suitable for use in spreadsheets (e.g. Microsoft Excel, LibreOffice Calc) and a variety of other applications.

The full output currently includes more than 4,000 camera views:

```csv
ImgPath,CameraLocation,CameraDirection,y,x,SnapShot,WarningAge,TooOld,AgeInMinutes,VideoUrl,IdotDistrict
https://travelmidwest.com/showCamera?id=IL-IDOTD1-IK14F,"I-290/I-88 Split HD",NONE,41.873,-87.9052,"https://cctv.travelmidwest.com/snapshots/IL-IDOTD1_1_Cook_EB_I-290_4187300_-8790520_1_NONE.jpg",true,true,135160,1
https://travelmidwest.com/showCamera?id=IL-DUPAGECOUNTY-1&direction=E,"County Farm / Main Ent",E,41.86603,-88.14337,"https://cctv.travelmidwest.com/snapshots/IL-DUPAGECOUNTY_1_DuPage_SB_County-Farm_4186603_-8814337_1_E.jpg",false,false,1,1
https://travelmidwest.com/showCamera?id=IL-DUPAGECOUNTY-1&direction=N,"County Farm / Main Ent",N,41.86603,-88.14337,"https://cctv.travelmidwest.com/snapshots/IL-DUPAGECOUNTY_1_DuPage_SB_County-Farm_4186603_-8814337_1_N.jpg",false,false,1,1
https://travelmidwest.com/showCamera?id=IL-DUPAGECOUNTY-1&direction=S,"County Farm / Main Ent",S,41.86603,-88.14337,"https://cctv.travelmidwest.com/snapshots/IL-DUPAGECOUNTY_1_DuPage_SB_County-Farm_4186603_-8814337_1_S.jpg",false,false,1,1
https://travelmidwest.com/showCamera?id=IL-DUPAGECOUNTY-1&direction=W,"County Farm / Main Ent",W,41.86603,-88.14337,"https://cctv.travelmidwest.com/snapshots/IL-DUPAGECOUNTY_1_DuPage_SB_County-Farm_4186603_-8814337_1_W.jpg",false,false,1,1
https://travelmidwest.com/showCamera?id=IL-IDOTD4-camera_199&direction=E,"I-74 at Glen Oak DMS (#4199)",E,40.699712,-89.59306,"https://cctv.travelmidwest.com/snapshots/IL-IDOTD4_4_Peoria_SEB_I-74_4069971_-8959306_1_E.jpg",false,false,3,4
https://travelmidwest.com/showCamera?id=IL-IDOTD4-camera_199&direction=W,"I-74 at Glen Oak DMS (#4199)",W,40.699712,-89.59306,"https://cctv.travelmidwest.com/snapshots/IL-IDOTD4_4_Peoria_SEB_I-74_4069971_-8959306_1_W.jpg",false,false,3,4
```

> [!IMPORTANT]
> **The IDs of IDOT's downstate cameras are changing.** `IL-IDOTD4-camera_199` above becomes
> `IL-IDOTD4-4199` — the camera number IDOT already publishes in the location description.
> Anything that matches cameras between downloads by ID will need to re-read them. See
> [Camera identifiers](gateway-api/show-camera.md#camera-identifiers) for the details; the
> change lands with the release that introduces IDOT's per-district image layout.

The first line is a header row providing field/column labels for the remaining rows. There is one row per camera view, so a multi-directional camera appears once for each direction it faces; to count cameras rather than views, group rows by the `id` in the **ImgPath** column.

| Column | Value |
| --- | --- |
| ImgPath | **Warning:**<br>The **ImgPath** column is still included for legacy and compatibility reasons but its public use has been deprecated and no longer supported after December 13, 2024. Please use the URLs provided in the **SnapShot** column instead.<br>Deployments before 2026 wrote these URLs with a malformed scheme (`https//` rather than `https://`), which no browser will follow — another reason not to use this column.<br>Links to a snapshot display with the option to select from different camera views if available:<br>![camera_pop-up.366x370.jpg](images/camera_pop-up.366x370.jpg) |
| CameraLocation | Text description of where the camera is located. |
| CameraDirection | This is the direction a multi-directional camera was facing when it took its snapshot picture. Uni-directional cameras will always have "NONE" in this field. The valid values for this field are N, NE, NW, S, SE, SW, E, W, and NONE.<br>The following diagram depicts a uni-directional camera that faces only east. It is represented in `cameraInfo.csv` as one row of data with the camera's latitude, longitude, and the URL of the one image file it provides.<br>![Unidirectional Camera Diagram](images/unidirectional-camera-diagram.svg)<br>Multi-directional cameras pan, tilt, and zoom as part of automated programs so that they can see more than one direction of traffic. These cameras pan, tilt, and zoom to face one direction, snap a picture, move to the next direction, snap a picture, etc. These cameras have one latitude and longitude coordinate but provide multiple images.<br>The following diagram depicts a multi-directional camera that faces east and west as part of its automated routine. When it faces east it creates the `image_east.jpg` file and when it faces west it creates the `image_west.jpg` file.<br>![Multidirection Camera Diagram](images/multidirection-camera-diagram.svg)<br>A camera that faces a diagonal produces a row per diagonal in the same way. The four diagonals appear for IDOT's downstate cameras from 2026; earlier downloads carried only the cardinal four, and a few of these cameras publish nothing but diagonals. |
| y | Latitude in decimal degrees using the WGS84 datum. |
| x | Longitude in decimal degrees using the WGS84 datum. |
| SnapShot | Public download URL for a camera's image file suitable for custom applications. Additional details are available in our [XML and Camera Image Download Manual](user-guides-and-manuals/xml-and-camera-image-download-manual.md#camera-images). |
| WarningAge | "true" if no image has been received from the camera for 15 minutes, otherwise "false". |
| TooOld | "true" if no image has been received from the camera for 30 minutes, otherwise "false". |
| AgeInMinutes | This is the number of minutes that have elapsed between the time the `cameraInfo.csv` file was downloaded and when the camera last sent an image to the Gateway/TravelMidwest.com. |
| VideoUrl | HLS link to the live video for cameras that have live video and whose feed is currently allowed. Empty for every other camera, which is most of them. The link expires about two minutes after the file is downloaded (2 to 3 minutes), after which the CDN refuses it with HTTP 403: download the file again for a fresh one, and do not store or republish it. There is no expiry column; the expiry is the `expires=` value inside the link, in Unix seconds. |
| IdotDistrict | The Illinois Department of Transportation district the camera is in, 1 through 9. Empty for a camera outside Illinois, or one whose coordinates are unknown. The district comes from the camera's coordinates (the `y` and `x` columns), so it is present for every Illinois camera whatever agency owns it, including county and Tollway cameras, and it does not depend on the `SnapShot` file name. Every row of a multi-directional camera carries the same value. This column is new: it appears with the release that follows December 2026, as the last column, and any further columns will also be added at the end, so the positions of existing columns do not change. |

## Long-lived video links for approved partners

The video links above expire after 2 to 3 minutes for everyone. A partner approved to embed or relay live video - after IDOT's "Agreement for Use of Transportation Data and Video Images" is in place - is given the `long_video_allowed` role on its Travel Midwest account. Requests made as that account get **long-lived links** instead, lasting several hours (set by the Gateway's `videoTokenLongSeconds`, currently 4 hours; it may change as IDOT's policy is settled).

- **How:** fetch with HTTP Basic authentication, using the account's login (or email) and password, e.g. `curl -u LOGIN:PASSWORD https://travelmidwest.com/lmiga/cameraInfo.csv`. A browser logged in to travelmidwest.com as that account gets the same long links in the site's own video player.
- **Same documents, same fields.** Only the lifetime differs; the expiry is the `expires=` value inside each link (and `videoUrlExpires` in the JSON documents).
- **Refresh before expiry.** Fetch the document again before a link's `expires=` time; an expired link is refused (HTTP 403) even mid-stream.
- **Wrong or missing credentials** are not an error: the request is treated as anonymous and gets the ordinary short links.
- **Not for republishing.** Long links are for that partner's own use under the agreement. Responses carrying them are marked `Cache-Control: private, no-store`; do not cache them in a shared cache or publish them.
- **Revoking** the role stops new long links at once; links already issued work until their expiry.

## ArcGIS Online Integration

ArcGIS Online provides an "Add Layer from Web" function that can be used along with `cameraInfo.csv` to provide a camera layer for use on web sites.

It creates a point feature using the coordinates. The pop-up can be edited to use the ‘Snapshot’ attribute to show the image~:

![ArcGIS_Online.Add_Layer_from_Web.2018-7-18_7-29-52.560x300.jpg](images/ArcGIS_Online.Add_Layer_from_Web.2018-7-18_7-29-52.560x300.jpg)![ArcGIS_Online.point_feature.2018-7-18_7-28-26.593x300.jpg](images/ArcGIS_Online.point_feature.2018-7-18_7-28-26.593x300.jpg)

Questions and/or comments can be addressed to: [webmaster@travelmidwest.com](mailto:webmaster@travelmidwest.com?subject=cameraInfo.csv)
