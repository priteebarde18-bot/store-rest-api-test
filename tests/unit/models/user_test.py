from Rest_API_II.starter_code.models.user import UserModel
from Rest_API_II.starter_code.tests.unit.unit_base_test import UnitBaseTest

class UserTest(UnitBaseTest):
    def test_create_user(self):
        user = UserModel('test','abcd')
        self.assertEqual(user.username, 'test')
        self.assertEqual(user.password, 'abcd')
