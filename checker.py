import pandas as pd

class DataQualityChecker:

    def __init__(self, df):
        self.df = df

    # Dataset Summary
    def dataset_summary(self):

        return {"rows": self.df.shape[0], "columns": self.df.shape[1]}

    # Null Value Detection
    def check_nulls(self):

        null_columns = {}

        for column in self.df.columns:

            null_count = self.df[column].isnull().sum()

            if null_count > 0:

                null_columns[column] = {
                    "count": int(null_count),
                    "percentage": round((null_count / len(self.df)) * 100, 2),
                }

        return null_columns

    # Duplicate Detection
    def check_duplicates(self):

        return int(self.df.duplicated().sum())

    # Type Checking
    def check_types(self):

        errors = []

        for column in self.df.columns:

            if self.df[column].dtype == "object":

                converted = pd.to_numeric(self.df[column], errors="coerce")

                numeric_count = converted.notna().sum()

                total_count = self.df[column].notna().sum()

                # Mixed numeric + text column
                if (
                    total_count > 0
                    and numeric_count > 0
                    and numeric_count < total_count
                ):

                    invalid_mask = converted.isna() & self.df[column].notna()

                    invalid_values = self.df.loc[invalid_mask, column].tolist()

                    errors.append(
                        {
                            "column": column,
                            "expected_type": "numeric",
                            "invalid_values": invalid_values,
                        }
                    )

        return errors
    
    # Outlier Detection (IQR)
    def check_outliers(self):

        outlier_report = {}

        numeric_columns = self.df.select_dtypes(include="number").columns

        for column in numeric_columns:

            Q1 = self.df[column].quantile(0.25)

            Q3 = self.df[column].quantile(0.75)

            IQR = Q3 - Q1

            lower_bound = Q1 - 1.5 * IQR

            upper_bound = Q3 + 1.5 * IQR

            outliers = self.df[
                (self.df[column] < lower_bound) | (self.df[column] > upper_bound)
            ][column]

            if len(outliers) > 0:

                outlier_report[column] = outliers.tolist()

        return outlier_report

    # Quality Score
    def calculate_quality_score(self, nulls, duplicates, type_errors, outliers):

        score = 100

        total_nulls = sum(info["count"] for info in nulls.values())

        score -= total_nulls

        score -= duplicates * 2

        score -= len(type_errors) * 10

        score -= len(outliers) * 3

        return max(score, 0)

    # Auto Cleaning
    def auto_clean(self):

        cleaned_df = self.df.copy()

        cleaning_report = {
            "duplicates_removed": 0,
            "nulls_filled": 0,
            "type_errors_fixed": 0,
            "outliers_handled": 0,
        }

        # Remove Duplicates
        before_rows = len(cleaned_df)

        cleaned_df = cleaned_df.drop_duplicates()

        after_rows = len(cleaned_df)

        cleaning_report["duplicates_removed"] = before_rows - after_rows

        # Fix Type Errors
        for col in cleaned_df.columns:

            converted = pd.to_numeric(cleaned_df[col], errors="coerce")

            total_values = cleaned_df[col].notna().sum()

            numeric_values = converted.notna().sum()

            # Treat column as numeric if most values are numeric
            if (
                total_values > 0
                and numeric_values > 0
                and numeric_values / total_values >= 0.7
            ):

                type_errors = converted.isna().sum() - cleaned_df[col].isna().sum()

                if type_errors > 0:

                    cleaning_report["type_errors_fixed"] += int(type_errors)

                cleaned_df[col] = converted

        # Fill Null Values
        numeric_columns = cleaned_df.select_dtypes(include="number").columns

        for col in numeric_columns:

            null_count = cleaned_df[col].isnull().sum()

            if null_count > 0:

                median_value = cleaned_df[col].median()

                cleaned_df[col] = cleaned_df[col].fillna(median_value)

                cleaning_report["nulls_filled"] += int(null_count)

        text_columns = cleaned_df.select_dtypes(exclude="number").columns

        for col in text_columns:

            null_count = cleaned_df[col].isnull().sum()

            if null_count > 0:

                cleaned_df[col] = cleaned_df[col].fillna("Unknown")

                cleaning_report["nulls_filled"] += int(null_count)

        # Handle Outliers (IQR)
        for col in numeric_columns:

            Q1 = cleaned_df[col].quantile(0.25)

            Q3 = cleaned_df[col].quantile(0.75)

            IQR = Q3 - Q1

            lower_bound = Q1 - 1.5 * IQR

            upper_bound = Q3 + 1.5 * IQR

            outlier_mask = (cleaned_df[col] < lower_bound) | (
                cleaned_df[col] > upper_bound
            )

            outlier_count = int(outlier_mask.sum())

            if outlier_count > 0:

                cleaning_report["outliers_handled"] += outlier_count

                cleaned_df.loc[cleaned_df[col] < lower_bound, col] = lower_bound

                cleaned_df.loc[cleaned_df[col] > upper_bound, col] = upper_bound

        return cleaned_df, cleaning_report

    # Run All Checks
    def run_all_checks(self):

        summary = self.dataset_summary()

        nulls = self.check_nulls()

        duplicates = self.check_duplicates()

        type_errors = self.check_types()

        outliers = self.check_outliers()

        quality_score = self.calculate_quality_score(
            nulls, duplicates, type_errors, outliers
        )

        return {
            "rows": summary["rows"],
            "columns": summary["columns"],
            "nulls": nulls,
            "duplicates": duplicates,
            "type_errors": type_errors,
            "outliers": outliers,
            "quality_score": quality_score,
        }
