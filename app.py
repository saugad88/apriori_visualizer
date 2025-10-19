from flask import Flask, render_template, request
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
import plotly.express as px
import plotly.io as pio

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    chart_html = None
    rules_html = None
    if request.method == "POST":
        file = request.files["file"]
        min_support = float(request.form.get("min_support", 0.5))
        min_conf = float(request.form.get("min_conf", 0.6))
        df = pd.read_csv(file)

        # Convert to boolean if numeric
        df = df.astype(bool)

        # Apriori
        frequent_itemsets = apriori(df, min_support=min_support, use_colnames=True)
        rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_conf)

        # Bar chart of itemset support
        fig = px.bar(
            frequent_itemsets,
            x="support",
            y=frequent_itemsets["itemsets"].astype(str),
            orientation="h",
            title="Frequent Itemsets by Support",
        )
        chart_html = pio.to_html(fig, full_html=False)

        # Table for rules
        rules_html = rules[["antecedents", "consequents", "support", "confidence", "lift"]].to_html(classes="data")

    return render_template("index.html", chart_html=chart_html, rules_html=rules_html)

if __name__ == "__main__":
    app.run(debug=True)
