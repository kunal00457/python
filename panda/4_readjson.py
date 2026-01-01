import pandas as pd
"""
    Read JSON
    Big data sets are often stored, or extracted as JSON.
    JSON is plain text, but has the format of an object, and is well known inth world of programming,
    including Pandas
    In our example we will be using a JSON file called 'data.json'.
"""
df = pd.read_json("panda/data.json")
print(df.to_string())

"""
    Dictionary as JSON
    JSOn = Python DIctionary
    JSON objets have the same format as Python dictionaries.
    If your JSON code is not in a file, but in a Python Dictionary, you can lead it into a DataFrame directly:
"""
data = {
    "duration" : {
        "0":60,
        "1":60,
        "2":60,
        "3":45,
        "4":45,
        "5":45
    },
    "Pulse" : {
        "0":110,
        "1":117,
        "2":103,
        "3":109,
        "4":117,
        "5":102
    },
    "Maxpulse" : {
        "0":130,
        "1":145,
        "2":135,
        "3":175,
        "4":148,
        "5":127
    },
    "Calories" : {
        "0":409.1,
        "1":479.0,
        "2":340.0,
        "3":282.4,
        "4":406.0,
        "5":300.5
    }
}
df = pd.DataFrame(data)
print(df)