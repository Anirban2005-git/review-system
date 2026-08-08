import pandas as pd

REQUIRED_COLUMNS = [
    "review_id",
    "product",
    "review",
    "rating"
]


def load_reviews(uploaded_file):
    """
    Load and convert the uploaded Amazon review dataset
    into the format required by the project.
    """

    df = pd.read_csv(uploaded_file)

    # Rename Amazon dataset columns
    df = df.rename(columns={
        "id": "review_id",
        "name": "product",
        "reviews.text": "review",
        "reviews.rating": "rating"
    })

    # Keep only the required columns
    df = df[["review_id", "product", "review", "rating"]]

    return df


def validate_dataset(df):
    missing = []

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            missing.append(column)

    return missing


def clean_reviews(df):

    df = df.drop_duplicates()

    df = df.dropna(subset=["review"])

    df["review"] = df["review"].astype(str).str.strip()

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

    df = df.dropna(subset=["rating"])

    df["rating"] = df["rating"].astype(int)

    return df


def dataset_statistics(df):

    return {
        "Total Reviews": len(df),
        "Average Rating": round(df["rating"].mean(), 2),
        "Highest Rating": df["rating"].max(),
        "Lowest Rating": df["rating"].min()
    }




# import pandas as pd


# # Required columns after normalization
# REQUIRED_COLUMNS = [
#     "review_id",
#     "product",
#     "review",
#     "rating"
# ]


# def load_reviews(uploaded_file):
#     """
#     Load customer review CSV file.
#     Automatically detects common column-name variations.
#     """

#     df = pd.read_csv(uploaded_file)

#     # Remove spaces from column names
#     df.columns = df.columns.str.strip()

#     # Create lowercase mapping
#     column_map = {
#         col.lower().strip(): col
#         for col in df.columns
#     }

#     # --------------------------------------------------
#     # Detect Review Column
#     # --------------------------------------------------

#     review_candidates = [
#         "review",
#         "reviews",
#         "review_text",
#         "review text",
#         "review_body",
#         "review body",
#         "text",
#         "comments",
#         "comment",
#         "customer_review",
#         "customer review"
#     ]

#     review_column = None

#     for candidate in review_candidates:

#         if candidate in column_map:
#             review_column = column_map[candidate]
#             break

#     # --------------------------------------------------
#     # Detect Rating Column
#     # --------------------------------------------------

#     rating_candidates = [
#         "rating",
#         "ratings",
#         "stars",
#         "star_rating",
#         "star rating",
#         "score",
#         "review_rating"
#     ]

#     rating_column = None

#     for candidate in rating_candidates:

#         if candidate in column_map:
#             rating_column = column_map[candidate]
#             break

#     # --------------------------------------------------
#     # Detect Product Column
#     # --------------------------------------------------

#     product_candidates = [
#         "product",
#         "product_name",
#         "product name",
#         "name",
#         "title",
#         "product_title",
#         "product title",
#         "item",
#         "item_name"
#     ]

#     product_column = None

#     for candidate in product_candidates:

#         if candidate in column_map:
#             product_column = column_map[candidate]
#             break

#     # --------------------------------------------------
#     # Detect Review ID Column
#     # --------------------------------------------------

#     id_candidates = [
#         "review_id",
#         "review id",
#         "reviewid",
#         "id",
#         "review_number",
#         "review number"
#     ]

#     id_column = None

#     for candidate in id_candidates:

#         if candidate in column_map:
#             id_column = column_map[candidate]
#             break

#     # --------------------------------------------------
#     # Check Required Data
#     # --------------------------------------------------

#     missing = []

#     if review_column is None:
#         missing.append("review")

#     if rating_column is None:
#         missing.append("rating")

#     if product_column is None:
#         missing.append("product")

#     if missing:

#         raise ValueError(
#             f"Could not automatically identify these required columns: {missing}. "
#             f"Available columns are: {list(df.columns)}"
#         )

#     # --------------------------------------------------
#     # Rename Columns
#     # --------------------------------------------------

#     rename_dict = {
#         review_column: "review",
#         rating_column: "rating",
#         product_column: "product"
#     }

#     df = df.rename(columns=rename_dict)

#     # --------------------------------------------------
#     # Create Review ID if Missing
#     # --------------------------------------------------

#     if id_column is not None:

#         df = df.rename(
#             columns={
#                 id_column: "review_id"
#             }
#         )

#     else:

#         df["review_id"] = range(1, len(df) + 1)

#     # --------------------------------------------------
#     # Keep Required Columns
#     # --------------------------------------------------

#     df = df[
#         [
#             "review_id",
#             "product",
#             "review",
#             "rating"
#         ]
#     ]

#     return df


# def validate_dataset(df):
#     """
#     Validate that required columns exist.
#     """

#     missing = [
#         column
#         for column in REQUIRED_COLUMNS
#         if column not in df.columns
#     ]

#     return missing


# def clean_reviews(df):
#     """
#     Clean customer review data.
#     """

#     df = df.copy()

#     # Remove missing reviews
#     df = df.dropna(
#         subset=["review"]
#     )

#     # Remove missing ratings
#     df = df.dropna(
#         subset=["rating"]
#     )

#     # Convert review to string
#     df["review"] = df["review"].astype(str)

#     # Remove extra spaces
#     df["review"] = (
#         df["review"]
#         .str.replace(r"\s+", " ", regex=True)
#         .str.strip()
#     )

#     # Convert rating to numeric
#     df["rating"] = pd.to_numeric(
#         df["rating"],
#         errors="coerce"
#     )

#     # Remove invalid ratings
#     df = df.dropna(
#         subset=["rating"]
#     )

#     # Keep ratings between 1 and 5
#     df = df[
#         (df["rating"] >= 1) &
#         (df["rating"] <= 5)
#     ]

#     # Remove empty reviews
#     df = df[
#         df["review"].str.len() > 0
#     ]

#     # Remove duplicate reviews
#     df = df.drop_duplicates(
#         subset=["review"]
#     )

#     # Reset index
#     df = df.reset_index(
#         drop=True
#     )

#     return df


# def dataset_statistics(df):
#     """
#     Calculate dataset statistics.
#     """

#     return {
#         "Total Reviews": len(df),

#         "Average Rating": round(
#             df["rating"].mean(),
#             2
#         ),

#         "Highest Rating": df["rating"].max(),

#         "Lowest Rating": df["rating"].min()
#     }