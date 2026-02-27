import unittest
from app import app
import import_csv
import io
import pandas as pd

class DashboardTest(unittest.TestCase):
    def setUp(self):
        # backup current CSV
        self.original = import_csv.load_data()

    def tearDown(self):
        # restore original data
        import_csv.save_data(self.original)

    def test_filter_and_metrics(self):
        df = import_csv.filter_data(year='2024', career='Ingeniería Industrial')
        self.assertTrue((df['año'] == 2024).all())
        self.assertTrue((df['carrera'] == 'Ingeniería Industrial').all())
        metrics = import_csv.compute_metrics(df)
        self.assertIn('average_grade', metrics)

    def test_import_export_endpoints(self):
        with app.test_client() as c:
            # export default
            r = c.get('/export')
            self.assertEqual(r.status_code, 200)
            self.assertTrue('csv' in r.content_type)

            # import a new tiny CSV and check that data changed
            buf = io.StringIO('id_estudiante,carrera,materia,calificacion,semestre,año\n1,Test,Test,5,1,2025\n')
            data = {'file': (io.BytesIO(buf.getvalue().encode('utf-8')), 'test.csv')}
            r2 = c.post('/import', data=data, content_type='multipart/form-data')
            self.assertEqual(r2.status_code, 302)  # redirect
            newdf = import_csv.load_data()
            self.assertEqual(len(newdf), 1)

    def test_index_filters(self):
        with app.test_client() as c:
            r = c.get('/?year=2023&career=Ingeniería Civil')
            self.assertEqual(r.status_code, 200)
            self.assertIn('Ingeniería Civil', r.data.decode())

if __name__ == '__main__':
    unittest.main()
