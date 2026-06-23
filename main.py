import pandas as pd
from checker import DataQualityChecker
from reporter import generate_html_report

def load_dataset(file_path):

    if file_path.endswith(".csv"):
        return pd.read_csv(file_path)

    elif file_path.endswith(".json"):
        return pd.read_json(file_path)

    else:
        raise ValueError("Unsupported file format. Please provide CSV or JSON.")


def main():

    file_path = input("Enter dataset path: ")

    try:

        # Load dataset
        df = load_dataset(file_path)

        # Create checker object
        checker = DataQualityChecker(df)

        # Run quality checks
        results = checker.run_all_checks()

        # Display report
        print("\n========== DATA QUALITY REPORT ==========\n")

        print(f"Rows: {results['rows']}")
        print(f"Columns: {results['columns']}")

        print("\nNull Values:")
        print(results["nulls"])

        print("\nDuplicate Rows:")
        print(results["duplicates"])

        print("\nType Errors:")
        print(results["type_errors"])

        print("\nOutliers:")
        print(results["outliers"])

        print(f"\nQuality Score: {results['quality_score']}/100")

        # Generate HTML report
        generate_html_report(results)

        print("\nHTML report generated successfully!")

        # Auto Cleaning Option
        choice = input("\nDo you want to auto-clean the dataset? (y/n): ")

        if choice.lower() == "y":

            cleaned_df, cleaning_report = checker.auto_clean()

            cleaned_df.to_csv("reports/cleaned_dataset.csv", index=False)

            print("\n========== AUTO CLEAN REPORT ==========\n")

            for key, value in cleaning_report.items():

                print(f"{key}: {value}")

            print("\nCleaned dataset saved successfully!")

            print("Location: reports/cleaned_dataset.csv")

        else:

            print("\nAuto-clean skipped.")

    except Exception as e:

        print(f"\nError: {e}")


if __name__ == "__main__":
    main()
