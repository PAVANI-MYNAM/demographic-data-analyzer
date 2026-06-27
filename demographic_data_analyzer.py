import pandas as pd

column_names = [
    "age", "workclass", "fnlwgt", "education", "education-num",
    "marital-status", "occupation", "relationship", "race", "sex",
    "capital-gain", "capital-loss", "hours-per-week",
    "native-country", "salary"
]

df = pd.read_csv(
    "adult.data",
    names=column_names,
    skipinitialspace=True
)
def calculate_demographic_data(print_data=True):
    race_count = df["race"].value_counts()
    average_age_men = round(
    df[df["sex"] == "Male"]["age"].mean(),
    1
    )
    higher_education = df["education"].isin(
    ["Bachelors", "Masters", "Doctorate"]
    )

    higher_education_rich = round(
    (
        df[higher_education]["salary"] == ">50K"
    ).mean() * 100,
    1
    )
    lower_education = ~higher_education

    lower_education_rich = round(
    (
        df[lower_education]["salary"] == ">50K"
    ).mean() * 100,
    1
    )
    min_work_hours = df["hours-per-week"].min()
    num_min_workers = df[
    df["hours-per-week"] == min_work_hours
    ]

    rich_percentage = round(
    (
        num_min_workers["salary"] == ">50K"
    ).mean() * 100,
    1
    )
    country_percentage = (
    df[df["salary"] == ">50K"]
    .groupby("native-country")
    .size()
    /
    df.groupby("native-country").size()
    ) * 100

    highest_earning_country = country_percentage.idxmax()

    highest_earning_country_percentage = round(
    country_percentage.max(),
    1
    )
    top_IN_occupation = (
    df[
        (df["native-country"] == "India") &
        (df["salary"] == ">50K")
    ]["occupation"]
    .value_counts()
    .idxmax()
    )
    percentage_bachelors = round(
    (df["education"] == "Bachelors").mean() * 100,
    1
    )
    return { 
    "race_count": race_count,
    "average_age_men": average_age_men,
    "percentage_bachelors": percentage_bachelors,
    "higher_education_rich": higher_education_rich,
    "lower_education_rich": lower_education_rich,
    "min_work_hours": min_work_hours,
    "rich_percentage": rich_percentage,
    "highest_earning_country": highest_earning_country,
    "highest_earning_country_percentage":
        highest_earning_country_percentage,
    "top_IN_occupation": top_IN_occupation
    }