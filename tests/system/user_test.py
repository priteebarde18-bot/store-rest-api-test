from Rest_API_II.starter_code.models.user import UserModel
from Rest_API_II.starter_code.tests.base_test import BaseTest
import json

class UserTest(BaseTest):
    def test_register_user(self):
        with self.app() as client:
            with self.app_context():
                response = client.post('/register',
                                      data =json.dumps({'username':'test', 'password':'1234'}),
                                      content_type='application/json')

                self.assertEqual(response.status_code, 201)
                self.assertIsNotNone(UserModel.find_by_username('test'))
                self.assertDictEqual({'message':'User test registered successfully.'}, json.loads(response.data))

    def test_register_and_login(self):
        with self.app() as client:
            with self.app_context():
                 client.post('/register',data=json.dumps({'username': 'test', 'password': '1234'}),content_type='application/json')
                 auth_response = client.post('/auth',data=json.dumps({'username': 'test', 'password': '1234'}),content_type='application/json')
                 self.assertIn('access_token',json.loads(auth_response.data).keys())
    def test_register_duplicate_user(self):
        with self.app() as client:
            with self.app_context():
                client.post('/register', data=json.dumps({'username': 'test', 'password': '1234'}),content_type='application/json')
                response = client.post('/register', data=json.dumps({'username': 'test', 'password': '1234'}),content_type='application/json')
                self.assertEqual(response.status_code, 400)
                self.assertDictEqual({'message': 'A user with test name already exists.'}, json.loads(response.data))