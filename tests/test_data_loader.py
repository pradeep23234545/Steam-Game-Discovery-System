import pandas as pd
import pytest

from data.loader import load_data, get_all_genres


def test_load_data_applies_inr_conversion(tmp_path):
    csv = tmp_path / "steam.csv"
    csv.write_text(
        "appid,name,developer,publisher,platforms,required_age,categories,genres,steamspy_tags,achievements,"
        "positive_ratings,negative_ratings,average_playtime,median_playtime,owners,price,languages\n"
        "1,Game A,Dev,Pub,windows,0,Cat,Action,Tag,10,1000,100,500,400,1000-2000,10,english\n"
        "2,Game B,Dev,Pub,windows,0,Cat,Strategy,Tag,5,500,50,200,150,1000-2000,0,french\n"
    )
    df = load_data(str(csv))
    # French-only game filtered out
    assert len(df) == 1
    # USD->INR applied
    assert df.iloc[0]["price_inr"] == 820.0
    # dedupe keeps highest rated
    assert "genre_Action" in df.columns


def test_load_data_dedupes_by_appid_name(tmp_path):
    csv = tmp_path / "steam.csv"
    csv.write_text(
        "appid,name,developer,publisher,platforms,required_age,categories,genres,steamspy_tags,achievements,"
        "positive_ratings,negative_ratings,average_playtime,median_playtime,owners,price,languages\n"
        "1,Game A,Dev,Pub,windows,0,Cat,Action,Tag,10,1000,100,500,400,1000-2000,10,english\n"
        "1,Game A,Dev,Pub,windows,0,Cat,Action,Tag,10,2000,100,500,400,1000-2000,10,english\n"
    )
    df = load_data(str(csv))
    assert len(df) == 1
    assert df.iloc[0]["positive_ratings"] == 2000


def test_get_all_genres_empty():
    assert get_all_genres(pd.DataFrame()) == []
