from flask import Flask, render_template, send_file
from processor import process_csv_files, generate_report

app = Flask(__name__)

@app.route("/")
def index():
    summary = process_csv_files()
    report_path = generate_report(summary)
    return render_template("index.html", summary=summary)

@app.route("/download")
def download():
    return send_file("reports/summary_report.csv", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)