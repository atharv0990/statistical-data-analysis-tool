import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. IMPORT EXCEL FILE
# ==========================================

path = r"C:\Users\Shivam\Desktop\data.xlsx"

try:
    df = pd.read_excel(path)
    print("\nExcel File Imported Successfully!")

except Exception as e:
    print("File Import Error:", e)
    raise SystemExit


# ==========================================
# 2. HELPER FUNCTIONS
# ==========================================

def show_columns():
    print("\nAvailable Columns:")
    for col in df.columns:
        print("-", col)


def get_numeric_columns():
    return df.select_dtypes(include=np.number).columns.tolist()


# ==========================================
# 3. MAIN MENU
# ==========================================

while True:

    print("""
================================================
         STATISTICAL DATA ANALYSIS TOOL
================================================

1.  First 5 Rows
2.  Last 5 Rows
3.  Dataset Information
4.  Statistical Summary
5.  Missing Values
6.  Duplicate Records
7.  Remove Duplicates
8.  Handle Missing Values

9.  Mean
10. Median
11. Minimum
12. Maximum
13. Standard Deviation
14. Variance
15. Sum

16. Export Cleaned Excel

------------- DATA VISUALIZATION ---------------

17. Histogram
18. Bar Chart
19. Line Chart
20. Pie Chart
21. Scatter Plot

22. Exit

================================================
""")

    try:

        choice = int(input("Enter Your Choice: "))

        # ======================================
        # DATASET OPERATIONS
        # ======================================

        if choice == 1:

            print("\n===== FIRST 5 ROWS =====")
            print(df.head())

        elif choice == 2:

            print("\n===== LAST 5 ROWS =====")
            print(df.tail())

        elif choice == 3:

            print("\n===== DATASET INFORMATION =====")

            print("Shape:", df.shape)
            print("Rows:", df.shape[0])
            print("Columns:", df.shape[1])
            print("Column Names:", df.columns.tolist())

            print("\nData Types:")
            print(df.dtypes)

            print("\nDataset Info:")
            df.info()

        elif choice == 4:

            print("\n===== STATISTICAL SUMMARY =====")
            print(df.describe(include="all"))

        # ======================================
        # DATA CLEANING
        # ======================================

        elif choice == 5:

            print("\n===== MISSING VALUES =====")
            print(df.isnull().sum())

            print("\nTotal Missing Values:",
                  df.isnull().sum().sum())

        elif choice == 6:

            print("\n===== DUPLICATE RECORDS =====")
            print("Duplicate Rows:", df.duplicated().sum())

        elif choice == 7:

            before = len(df)

            df = df.drop_duplicates()

            after = len(df)

            print("\nDuplicates Removed Successfully!")
            print("Rows Removed:", before - after)

        elif choice == 8:

            print("\n===== HANDLE MISSING VALUES =====")

            for column in df.columns:

                if df[column].isnull().sum() > 0:

                    if pd.api.types.is_numeric_dtype(df[column]):

                        median_value = df[column].median()

                        if pd.notna(median_value):
                            df[column] = df[column].fillna(
                                median_value
                            )

                    else:

                        mode_value = df[column].mode()

                        if not mode_value.empty:
                            df[column] = df[column].fillna(
                                mode_value[0]
                            )

            print("\nMissing Values Handled!")
            print("\nRemaining Missing Values:")
            print(df.isnull().sum())

        # ======================================
        # STATISTICAL ANALYSIS
        # ======================================

        elif choice in range(9, 16):

            numeric_data = df.select_dtypes(
                include=np.number
            )

            if numeric_data.empty:

                print("\nNo Numerical Columns Found!")

            else:

                if choice == 9:
                    print("\n===== MEAN =====")
                    print(numeric_data.mean())

                elif choice == 10:
                    print("\n===== MEDIAN =====")
                    print(numeric_data.median())

                elif choice == 11:
                    print("\n===== MINIMUM =====")
                    print(numeric_data.min())

                elif choice == 12:
                    print("\n===== MAXIMUM =====")
                    print(numeric_data.max())

                elif choice == 13:
                    print("\n===== STANDARD DEVIATION =====")
                    print(numeric_data.std())

                elif choice == 14:
                    print("\n===== VARIANCE =====")
                    print(numeric_data.var())

                elif choice == 15:
                    print("\n===== SUM =====")
                    print(numeric_data.sum())

        # ======================================
        # EXPORT EXCEL
        # ======================================

        elif choice == 16:

            output_path = "cleaned_data.xlsx"

            df.to_excel(output_path, index=False)

            print("\nExcel Exported Successfully!")
            print("File:", output_path)

        # ======================================
        # DATA VISUALIZATION
        # ======================================

        elif choice in range(17, 22):

            show_columns()

            # ----------------------------------
            # HISTOGRAM
            # ----------------------------------

            if choice == 17:

                column = input(
                    "\nEnter Numerical Column: "
                )

                if column not in df.columns:
                    print("Column Not Found!")

                elif column not in get_numeric_columns():
                    print("Select a Numerical Column!")

                elif df[column].dropna().empty:
                    print("No Data Available!")

                else:

                    plt.figure(figsize=(8, 5))

                    plt.hist(
                        df[column].dropna(),
                        bins=10,
                        edgecolor="black"
                    )

                    plt.title("Histogram")
                    plt.xlabel(column)
                    plt.ylabel("Frequency")

                    plt.tight_layout()
                    plt.show()

            # ----------------------------------
            # BAR CHART
            # ----------------------------------

            elif choice == 18:

                column = input(
                    "\nEnter Categorical Column: "
                )

                if column not in df.columns:
                    print("Column Not Found!")

                else:

                    counts = df[column].value_counts().head(10)

                    if counts.empty:
                        print("No Data Available!")

                    else:

                        plt.figure(figsize=(8, 5))

                        counts.plot(kind="bar")

                        plt.title("Bar Chart")
                        plt.xlabel(column)
                        plt.ylabel("Count")

                        plt.xticks(rotation=45)
                        plt.tight_layout()
                        plt.show()

            # ----------------------------------
            # LINE CHART
            # ----------------------------------

            elif choice == 19:

                column = input(
                    "\nEnter Numerical Column: "
                )

                if column not in df.columns:
                    print("Column Not Found!")

                elif column not in get_numeric_columns():
                    print("Select a Numerical Column!")

                elif df[column].dropna().empty:
                    print("No Data Available!")

                else:

                    plt.figure(figsize=(8, 5))

                    plt.plot(
                        df[column].reset_index(drop=True),
                        marker="o"
                    )

                    plt.title("Line Chart")
                    plt.xlabel("Index")
                    plt.ylabel(column)

                    plt.tight_layout()
                    plt.show()

            # ----------------------------------
            # PIE CHART
            # ----------------------------------

            elif choice == 20:

                column = input(
                    "\nEnter Categorical Column: "
                )

                if column not in df.columns:
                    print("Column Not Found!")

                else:

                    counts = df[column].value_counts().head(8)

                    if counts.empty:
                        print("No Data Available!")

                    else:

                        plt.figure(figsize=(7, 7))

                        counts.plot(
                            kind="pie",
                            autopct="%1.1f%%"
                        )

                        plt.title("Pie Chart")
                        plt.ylabel("")

                        plt.tight_layout()
                        plt.show()

            # ----------------------------------
            # SCATTER PLOT
            # ----------------------------------

            elif choice == 21:

                numeric_columns = get_numeric_columns()

                if len(numeric_columns) < 2:

                    print(
                        "At least 2 Numerical Columns Required!"
                    )

                else:

                    print(
                        "\nNumerical Columns:",
                        numeric_columns
                    )

                    x_column = input(
                        "Enter X-Axis Column: "
                    )

                    y_column = input(
                        "Enter Y-Axis Column: "
                    )

                    if (
                        x_column not in numeric_columns
                        or y_column not in numeric_columns
                    ):

                        print("Invalid Numerical Column!")

                    else:

                        plot_data = df[
                            [x_column, y_column]
                        ].dropna()

                        if plot_data.empty:

                            print("No Data Available!")

                        else:

                            plt.figure(figsize=(8, 5))

                            plt.scatter(
                                plot_data[x_column],
                                plot_data[y_column]
                            )

                            plt.title(
                                f"{x_column} vs {y_column}"
                            )

                            plt.xlabel(x_column)
                            plt.ylabel(y_column)

                            plt.tight_layout()
                            plt.show()

        # ======================================
        # EXIT
        # ======================================

        elif choice == 22:

            print("\nThank You!")
            print("Exiting Statistical Data Analysis Tool...")
            break

        else:

            print("\nInvalid Choice! Select 1-22.")

    except ValueError:

        print("\nInvalid Input! Please Enter a Number.")

    except Exception as e:

        print("\nError:", e)
        