import unittest
import json
from app import app

class APITestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_index(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Flight Delay Prediction API', response.get_data(as_text=True))

    def test_airports(self):
        response = self.app.get('/airports')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIsInstance(data, list)
        self.assertTrue(len(data) > 0)
        self.assertIn('AirportID', data[0])
        self.assertIn('AirportName', data[0])

    def test_predict(self):
        payload = {'day_of_week': 1, 'airport_id': 12892}
        response = self.app.post('/predict', data=json.dumps(payload), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('probability_delayed', data)
        self.assertIn('confidence_percent', data)

    def test_predict_missing_fields(self):
        response = self.app.post('/predict', data=json.dumps({}), content_type='application/json')
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn('error', data)

if __name__ == '__main__':
    unittest.main()