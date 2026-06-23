import os

def generate_html_report(results):

    os.makedirs("reports", exist_ok=True)

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Data Quality Report</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                margin: 40px;
                background-color: #f4f4f4;
            }}

            h1 {{
                color: #333;
            }}

            h2 {{
                color: #444;
                margin-top: 30px;
            }}

            table {{
                border-collapse: collapse;
                width: 80%;
                background: white;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
            }}

            th {{
                background-color: #4CAF50;
                color: white;
            }}

            .score {{
                font-size: 24px;
                font-weight: bold;
                color: green;
            }}

            .section {{
                background: white;
                padding: 15px;
                margin-top: 15px;
                border-radius: 8px;
            }}

        </style>

    </head>

    <body>

        <h1>Data Quality Report</h1>

        <div class="section">

            <h2>Dataset Summary</h2>

            <p><b>Rows:</b> {results['rows']}</p>

            <p><b>Columns:</b> {results['columns']}</p>

        </div>

        <div class="section">

            <h2>Quality Score</h2>

            <p class="score">
                {results['quality_score']} / 100
            </p>

        </div>

        <div class="section">

            <h2>Null Values</h2>

            <table>

                <tr>
                    <th>Column</th>
                    <th>Count</th>
                    <th>Percentage</th>
                </tr>
    """

    # Null Values

    for column, info in results["nulls"].items():

        html_content += f"""
            <tr>
                <td>{column}</td>
                <td>{info['count']}</td>
                <td>{info['percentage']}%</td>
            </tr>
        """

    html_content += """
            </table>

        </div>

        <div class="section">

            <h2>Duplicate Rows</h2>
    """

    html_content += f"""
        <p>{results['duplicates']}</p>
    """

    html_content += """
        </div>

        <div class="section">

            <h2>Type Errors</h2>

            <table>

                <tr>
                    <th>Column</th>
                    <th>Expected Type</th>
                    <th>Invalid Values</th>
                </tr>
    """

    # Type Errors

    for error in results["type_errors"]:

        html_content += f"""
            <tr>
                <td>{error['column']}</td>
                <td>{error['expected_type']}</td>
                <td>{error['invalid_values']}</td>
            </tr>
        """

    html_content += """
            </table>

        </div>

        <div class="section">

            <h2>Outliers</h2>

            <table>

                <tr>
                    <th>Column</th>
                    <th>Outlier Values</th>
                </tr>
    """

    # Outliers

    for column, values in results["outliers"].items():

        html_content += f"""
            <tr>
                <td>{column}</td>
                <td>{values}</td>
            </tr>
        """

    html_content += """
            </table>

        </div>

    </body>

    </html>
    """

    with open("reports/report.html", "w", encoding="utf-8") as file:

        file.write(html_content)

    print("HTML report generated successfully!")
