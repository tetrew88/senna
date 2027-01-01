"""extra import"""
import threading
import unittest

"""core imports"""
from classes.storages.measureHistoryStorage import *
from tests.commons.testHelpers.testStorages import *

class Test_measureHistoryStorage_f(StoragesTests, unittest.TestCase):
    """
        functional testing class of the MeasureHistoryStorage

            heritage:
                StoragesTests

            test scenarios:
                1. the measures are found again by another program
                2. two programs and several threads write at the same time: nothing is lost
    """

    def create_history_storage(self):
        storage = MeasureHistoryStorage(storageName="tests", storagePath=os.path.join(self.directory, "measures.db"), readOnly=False)
        self.addCleanup(storage.close)
        assert storage.open() == True

        return storage

    def get_history(self, name: str, points: dict):
        return {"element": {"uuid": name, "type": "humidity", "unit": "%", "sourceId": name, "sourceName": name, "placeId": ""}, "points": points}

    def test_functional_other_program(self):
        storage = self.create_history_storage()
        assert storage.save_points([self.get_history("a", {0: [50, 1, 50, 50]})]) == storage.close() == True
        assert self.create_history_storage().read_points(["a"], 0, 300, 300) == {"a": {0: [50, 1, 50, 50]}}

    def test_functional_same_time(self):
        storages = [self.create_history_storage(), self.create_history_storage()]
        results = []

        def write(storage, name):
            for number in range(10):
                results.append(storage.save_points([self.get_history(name, {number * 300: [1, 1, 1, 1]}), self.get_history("shared", {0: [1, 1, 1, 1]})]))

        threads = [threading.Thread(target=write, args=(storages[number % 2], str(number))) for number in range(4)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert results == [True] * 40
        points = storages[0].read_points(["0", "1", "2", "3", "shared"], 0, 3000, 300)
        assert ([len(points[name]) for name in "0123"], points["shared"]) == ([10] * 4, {0: [40, 40, 1, 1]})
