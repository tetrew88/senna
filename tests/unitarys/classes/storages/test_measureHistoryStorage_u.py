"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.storages.measureHistoryStorage import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testStorages import *

class Test_measureHistoryStorage_u(StoragesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryStorage

            heritage:
                StoragesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                open and close
                save and read the points
                storage which is closed
                remove
                clean
                update
                from_dict
    """

    coreClass = MeasureHistoryStorage

    def setUp(self):
        StoragesTests.setUp(self)
        self.instance = MeasureHistoryStorage(storageName="tests", storagePath=os.path.join(self.directory, "measures", "measures.db"), readOnly=False)
        self.addCleanup(self.instance.close)
        assert self.instance.open() == True

    def get_element(self, name: str):
        return {"uuid": name, "type": "temperature", "unit": "°C", "sourceId": "sensorId", "sourceName": "sensor", "placeId": ""}

    def save(self, name: str, points: dict):
        return self.instance.save_points([{"element": self.get_element(name), "points": points}])

    def test_creation(self):
        storage = MeasureHistoryStorage()
        assert (storage.storagePath, storage.storageIsOpen, self.instance.storageIsOpen, self.instance.isConform) == ("", False, True, True)
        assert "storagePath: " in str(self.instance)
        self.instance._storagePath = 1
        assert (str(self.instance), self.instance.to_dict()) == (NOT_CONFORM_TEXT, {})

    def test_attributes(self):
        with self.assertRaises(TypeError):
            MeasureHistoryStorage(storagePath=1)
        with self.assertRaises(TypeError):
            self.instance.storagePath = 1
        with self.assertRaises(PermissionError):
            MeasureHistoryStorage().storagePath = "a"
        with self.assertRaises(PermissionError):
            self.instance.storageIsOpen = False

    def test_open_and_close(self):
        assert self.save("a", {0: [20, 1, 20, 20]}) == True
        # a second opening closes the first one
        assert self.instance.open() == self.instance.close() == True
        assert self.instance.close() == False
        assert self.instance.open() == True
        assert self.instance.read_elements() == [self.get_element("a")]

        # a path without folder is used from the folder of the program, and "" is the memory
        storage = MeasureHistoryStorage(readOnly=False)
        assert storage.open() == True
        assert (storage.read_elements(), storage.close()) == ([], True)
        storage.storagePath = "measures.db"

        with mock.patch("sqlite3.connect", side_effect=OSError("disk")) as connect:
            assert (storage.open(), storage.storageIsOpen, connect.call_args[0][0]) == (False, False, "measures.db")

        # a file which is not a database
        storage.storagePath = os.path.join(self.directory, "other.db")
        with open(storage.storagePath, "w") as file:
            file.write("this is not a database" * 100)

        assert (storage.open(), storage.storageIsOpen) == (False, False)

    def test_save_and_read_the_points(self):
        assert self.save("a", {0: [20, 1, 20, 20], 300: [44, 2, 21, 23]}) == True
        assert self.save("a", {300: [25, 1, 25, 25]}) == self.save("b", {0: [1, 1, 1, 1]}) == True
        assert self.instance.read_points(["a", "b"], 0, 600, 300) == {"a": {0: [20, 1, 20, 20], 300: [69, 3, 21, 25]}, "b": {0: [1, 1, 1, 1]}}
        assert self.instance.read_points(["a"], 0, 600, 900) == {"a": {0: [89, 4, 20, 25]}}
        # the end is not in the period
        assert self.instance.read_points(["a", "unknown"], 300, 300, 300) == {"a": {}, "unknown": {}}

        # the sensor has a new name
        assert self.instance.save_points([{"element": {**self.get_element("a"), "sourceName": "new"}, "points": {}}]) == True
        assert self.instance.read_elements()[0]["sourceName"] == "new"

        # an error in the second history: nothing is written
        histories = [{"element": self.get_element("c"), "points": {0: [1, 1, 1, 1]}}, {"element": {}, "points": {}}]
        assert self.instance.save_points(histories) == False
        assert [element["uuid"] for element in self.instance.read_elements()] == ["a", "b"]
        # an element without points has no meaning here
        assert self.instance.save_element(self.get_element("c")) == False

    def test_storage_which_is_closed(self):
        assert self.instance.close() == True
        assert self.instance.read_elements() is self.instance.read_points(["a", "b"], 0, 1, 300) is self.instance.clean_points(0, 0) is None
        assert self.save("a", {}) == self.instance.remove_element("a") == self.instance.is_ready() == False

        # a table which disappeared
        assert self.instance.open() == True
        self.instance._storageConnection.execute("DROP TABLE histories")
        assert self.instance.read_elements() is None

    def test_remove(self):
        for name in ["a", "b", "c"]:
            assert self.save(name, {0: [1, 1, 1, 1]}) == True

        assert self.instance.remove_element("a") == self.instance.remove_histories(["b", "unknown"]) == True
        assert self.instance.remove_histories(["a"]) == self.instance.remove_histories([]) == False
        assert self.instance.read_elements() == [self.get_element("c")]
        assert self.instance.read_rows("SELECT COUNT(*) FROM points") == [(1,)]

    def test_clean(self):
        assert self.save("a", {time: [time, 1, time, time] for time in range(3600, 18000, 300)}) == self.save("old", {0: [1, 1, 1, 1]}) == True
        # 11000 is in the third hour: it is not cut in two
        assert self.instance.clean_points(11000, 300) == {"gatheredPointsCount": 24, "removedPointsCount": 1, "removedHistoriesCount": 1}
        assert [element["uuid"] for element in self.instance.read_elements()] == ["a"]
        points = self.instance.read_points(["a"], 0, 20000, 300)["a"]
        assert (len(points), points[3600], points[10800]) == (26, [sum(range(3600, 7200, 300)), 12, 3600, 6900], [10800, 1, 10800, 10800])

        # a late measure goes in the hour which is already gathered
        assert self.save("a", {3600: [1, 1, 1, 1]}) == True
        assert self.instance.clean_points(11000, 300)["gatheredPointsCount"] == 1
        assert self.instance.read_points(["a"], 0, 7200, 3600)["a"][3600][1:] == [13, 1, 6900]

    def test_update(self):
        assert self.instance.update({"storagePath": "new", "description": "new"}) == True
        assert (self.instance.storagePath, self.instance.description) == ("new", "new")
        assert self.instance.update({"unknown": 1}) == self.instance.update(1) == MeasureHistoryStorage().update({"storagePath": "a"}) == False

    def test_from_dict(self):
        storage = MeasureHistoryStorage(readOnly=False)
        assert storage.from_dict(self.instance.to_dict()) == True
        assert (storage.storagePath, storage.storageIsOpen) == (self.instance.storagePath, False)

        for data in [{**self.instance.to_dict(), "storagePath": 1}, {**self.instance.to_dict(), "tags": 1}, 1]:
            assert storage.from_dict(data) == False

        assert MeasureHistoryStorage().from_dict(self.instance.to_dict()) == False
