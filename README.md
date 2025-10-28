# GPS points to SHAPEFILE
![Static Badge](https://img.shields.io/badge/python-white?logo=python&logoColor=#3776AB)
![Static Badge](https://img.shields.io/badge/gnubash-white?logo=gnubash&logoColor=#4EAA25)
![Static Badge](https://img.shields.io/badge/linux-white?logo=linux&logoColor=#FCC624)

The goal here is to convert GPS points with additional information into a shapefile.

## How to use it

To use it, I recommend using Linux or WSL on Windows. You just have to:
1. Put your CSV file in this repository with the right structure.
2. Change this line in the code to give the name of your file:
    ```python
    # Paths
    csv_file_path = "input.csv"
    shp_file_path = "output.shp"
    ```
3. Run these commands when you start a session with the program:
    ```bash
    ./setup.bash
    source .venv/bin/activate
    ```
4. And this command when you want to convert your data:
    ```bash
    python conversion.py
    ```

## CSV structure

The input CSV must have this structure:

```csv
name,longitude,latitude,nameofattributeA,nameofattributeB
1,0.01,0.01,attributeA,attributeB
2,0.01,-0.01,attributeA,attributeB with spaces and numbers 42724
...
wow,-0.01,-0.01,attributeA with spaces,attributeB
numbers6873,-0.01,0.01,attributeA,attributeBwithnumbers536
```

In the first line, you must have "name,longitude,latitude" and you can have some extra attributes.
Each of these categories has a different format, but in all case, they cannot contain commas or non-ASCII characters. In additon:
- Name: Can be number, string or whatever you want.
- Longitute and latitude: Must be a number (positive or negative) with a dot between the integer and the decimal part, not a comma.
- Attributes: Same as for the name.

## GPS points format conversion

If your data is represented like a°b'c"d (DMS format) you should do $res = a + \frac{b}{60} + \frac{c }{3'600}+ \frac{d}{36'000}$ to obtain a DD format.

For the sign, it's also simple: if it's north or east, it's positive; if it's south or ouest, it's negative.

You can do it on LibreOffice (which I use for now) or with Python, but I haven't implemented it yet. Here is an exemple:
``` python
def DMS_to_DD(a,b,c,d,dir):
    val = a + (b/60) + (c/3600) + (d/36000)
    if (dir == "N") or (dir == "E"):
        return val
    else
        return -val
```

## Test the data with QGIS

You can test the output file with QGIS if you want. Add a vector layer with the `.shp` file as input, you can also add an OpenStreetMap background - just be aware of the ordre of layers and put the points above the background.

## How it works

To do this, I use Python avec three librairies : pandas, geopandas and shapely.
In the near futur, I want to test polars, an alternative to pandas with much better performance.