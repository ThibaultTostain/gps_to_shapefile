import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

# Paths
csv_file_path = "input.csv"
shp_file_path = "output.shp"

# Avoid " and , for the coordinnates in csv file
def clean_coordinate(value):
    value = str(value)
    value = value.replace(',', '.')
    value = value.replace('"', '')
    try:
        return float(value)
    except ValueError:
        print("ERROR : clean_coordinate : ", value)
        return None

# Apply correction to the csv values
def clean_df(df):
    df['latitude'] = df['latitude'].apply(clean_coordinate)
    df['longitude'] = df['longitude'].apply(clean_coordinate)
    return df

# Conversion of a dataframe to a geodataframe
def df_to_gdf(df):
    # Normalize column names to lowercase for consistency
    df.columns = [c.strip() for c in df.columns]

    # Check for required columns
    required_columns = {'name', 'latitude', 'longitude'}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Create geometry column
    df['geometry'] = df.apply(lambda row: Point(row['longitude'], row['latitude']), axis=1)

    # Reorder: put core columns first, then the others
    core_columns = ['name', 'latitude', 'longitude']
    other_columns = [c for c in df.columns if c not in core_columns + ['geometry']]
    ordered_columns = core_columns + other_columns + ['geometry']

    # Create GeoDataFrame
    gdf = gpd.GeoDataFrame(
        df[ordered_columns],
        geometry='geometry',
        crs="EPSG:4326"
    )

    return gdf

# Actual program
print("--- Start ---")
print("Read the CSV file")
df = pd.read_csv(csv_file_path)
print("Clean the CSV file")
df = clean_df(df)
print("Convert the CSV to shapefile")
gdf = df_to_gdf(df)
print("Save the shapefile")
gdf.to_file(shp_file_path, driver='ESRI Shapefile', encoding='utf-8')
print("--- END ---")