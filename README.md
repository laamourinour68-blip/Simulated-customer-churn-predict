<h1>a simulated customers' churn project</h1>
<h3>Introduction:</h3>
The simulated customer churn project is a project that predicts the customer’s chance to churn the service by using your data like your tenure months,
your monthly charges , number of tickets and your type of contract than returning “Yes” or “No” as a result.<br>
<h3>The dataset used description:</h3>
<table>
  <tr>
    <th>Column</th>
    <th>Non-Null Count</th>
    <th>DTyoe</th>
  </tr>
  <tr>
    <td>customer_id</td>
    <td>160 non-null</td>
    <td>str</td>
  </tr>
  <tr>
    <td>tenure_months</td>
    <td>160 non-null</td>
    <td>int64</td>
  </tr>
  <tr>
    <td>monthly_charge</td>
    <td>160 non-null</td>
    <td>int64</td>
  </tr>
  <tr>
    <td>tickets</td>
    <td>160 non-null</td>
    <td>int64</td>
  </tr>
  <tr>
    <td>contract</td>
    <td>160 non-null</td>
    <td>str</td>
  </tr>
  <tr>
    <td>churn</td>
    <td>160 non-null</td>
    <td>int64</td>
  </tr>
</table>
<p>I changed later the type of "contract" columns to string by placing 0 for "Monthly" contract, 1 for "Quarterly" and 2 for "Annual"</p>
<h3>Data preprocessing:</h3>
<p>The dataset was small (160 rows) and imbalanced (for the churn column), so I used SMOTE and cross validation score to fix it.</p>
<h3>The models’ used:</h3>
<ul>
  <li>Logistic Regression = it scores 0.5958164642375168</li>
  <li>KNeighbors Classifier = it scores 0.7479082321187583</li>
  <li>SVC = it scores 0.648974358974359</li>
  <li>Decision Tree Classifier = it scores 0.7020782726045884</li>
  <li>Random Forest Classifier = it scores 0.7568286099865047 (it was the best one)</li>
</ul>
<h3>The results:</h3>
<p>I used streamlit to show the results. It's the first project for me I hope I did well.</p>
