from unittest import TestCase

from Rest_API_II.starter_code.models.store import StoreModel
from Rest_API_II.starter_code.tests.unit.unit_base_test import UnitBaseTest

class StoreTest(UnitBaseTest):
    def test_create_store(self):
        store = StoreModel('test')
        self.assertEqual(store.name,'test',
                         "The name of the store after creation does not equal to constructor argument")
        