from flask import Flask, render_template, request, send_file, redirect, url_for
import io
import pandas as pd

import import_csv as logic

app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    # filter parameters come via query string
    year = request.args.get('year', None)
    career = request.args.get('career', None)
    df = logic.filter_data(year, career)
    metrics = logic.compute_metrics(df)

    # build choices for selectors
    master = logic.load_data()
    years = sorted(master['año'].dropna().unique(), reverse=True)
    careers = ['Todas las Carreras'] + sorted(master['carrera'].dropna().unique())

    risk_df = logic.get_risk_cases(df)

    return render_template(
        'dashboard.html',
        metrics=metrics,
        years=years,
        careers=careers,
        selected_year=year,
        selected_career=career,
        risk_cases=risk_df.to_dict(orient='records'),
        table=df.to_dict(orient='records')
    )


@app.route('/export', methods=['GET'])
def export():
    year = request.args.get('year', None)
    career = request.args.get('career', None)
    df = logic.filter_data(year, career)
    output = io.StringIO()
    df.to_csv(output, index=False)
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name='export.csv'
    )


@app.route('/import', methods=['POST'])
def import_data():
    file = request.files.get('file')
    if file:
        try:
            new_df = pd.read_csv(file)
            logic.save_data(new_df)
        except Exception:
            pass
    # after importing, redirect back to main page
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
