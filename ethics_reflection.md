Q1: How did you verify and document the data sources for this project?

Answer:
I collected the dataset directly from the official GitHub REST API, focusing on Machine Learning repositories. I ensured the authenticity of the data by using GitHub's provided endpoints without altering the raw structure during extraction. All API endpoints and source details are clearly documented in the repository's code.

Q2: How did you handle missing or duplicate data responsibly without biasing the analysis?

Answer:
During the cleaning phase using Pandas, I checked for missing values and duplicates. I handled missing data carefully—either by dropping incomplete records or imputing default non-misleading values—ensuring that no fake data was fabricated. Duplicates were removed to prevent skewed results, maintaining the overall integrity and fairness of the analytical insights.

Q3: How does your project adhere to responsible practices regarding public data and licensing?

Answer:
I only accessed publicly available repository metadata provided by GitHub's API, strictly adhering to their Terms of Service and rate limits. I respected open-source licensing (such as MIT, Apache, etc.) associated with the repositories and ensured no private or personally identifiable information (PII) was collected or exposed in this project.