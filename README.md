# Lawrence and KU in 3D

**Open the model: https://yash2123vardhan.github.io/lawrence-ku-3d/**

A 3D model of Lawrence, Kansas and the University of Kansas that runs in the browser. Drag to turn, right-drag or use two fingers to move, and scroll or pinch to zoom.

It is one web page, `index.html`, with no server. It needs an internet connection because it loads the three.js library from the web.

## What is real and what is estimated

- **From map and survey data:** about 6,000 building outlines, streets, footpaths, parking lots, business names and ground heights.
- **From aerial photos:** six playgrounds (First Baptist, Hillcrest, South Park, Clinton, Centennial and Ludlam).
- **From plans and photos:** Costco, LMH Health West Campus, Central Station, the Lied Center, the Dole Institute, Capitol Federal Hall, the KU Visitor Center, The Oread, Chi Omega, Immanuel Lutheran Church, the St. Lawrence center, the Meadowbrook apartments, the Orchards Corners shops, TriCentury Bank, and David Booth Kansas Memorial Stadium, which is drawn finished, as in the architect's picture.
- **From October 2025 imagery:** outlines of about 1,900 buildings west of Iowa Street.
- **Estimated:** most building heights and wall details, about 330 houses along 6th Street and south Iowa Street, most trees, cars and people.

## Code

| Path | What it is |
| --- | --- |
| `index.html` | The finished page |
| `src/head.html` | Page layout, buttons and credits |
| `src/p0*.js` | Map data: outlines, streets, footpaths, business names, ground heights |
| `src/p1_lib.js` to `src/p8_ui.js` | Terrain, buildings, campus, downtown, people, lighting and controls |
| `src/data/`, `src/*.py` | Raw map data and the scripts that turn it into the `p0*.js` files |

To rebuild `index.html`, run `bash src/build.sh`.

## Credits

- Map data: © OpenStreetMap contributors, available under the [Open Database License](https://www.openstreetmap.org/copyright)
- Building outlines west of Iowa Street: FEMA and Oak Ridge National Laboratory, [USA Structures](https://gis-fema.hub.arcgis.com/pages/usa-structures)
- Ground heights: U.S. Geological Survey 3D Elevation Program
- 3D library: [three.js](https://threejs.org), MIT license

This is a personal project. It is not affiliated with the University of Kansas or any business shown.
