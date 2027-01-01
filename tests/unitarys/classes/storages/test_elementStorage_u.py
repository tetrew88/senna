"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.storages.elementStorage import *
from tests.commons.commonClassTests_u import *


class Test_elementStorage_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ElementStorage

            heritage:
                CommonClassTests_u

            test list:
                creation
                check element conformity
                save and read
                change
                remove
                storage not available
                data version
    """

    coreClass = ElementStorage

    def setUp(self):
        self.instance = ElementStorage(storageName="domiciles", id=1, readOnly=False)

    def test_creation(self):
        assert self.instance.isConform == self.instance.storageIsOpen == self.instance.is_ready() == True
        assert self.instance.read_elements() == []

        with self.assertRaises(TypeError):
            ElementStorage(storageName=1)
        with self.assertRaises(TypeError):
            self.instance.storageName = 1
        with self.assertRaises(PermissionError):
            ElementStorage().storageName = ""
        with self.assertRaises(PermissionError):
            self.instance.storageIsOpen = False
        self.instance.storageName = "other"
        assert self.instance.update({"storageName": "a", "unknown": 1}) == self.instance.update({"id": 2}) == True
        assert self.instance.update({}) == self.instance.update(1) == ElementStorage().update({"storageName": "a"}) == False
        assert "storageName: a" in str(self.instance)

        other = ElementStorage(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        for badData in [1, {}, {**self.instance.to_dict(), "id": "bad"}]:
            assert other.from_dict(badData) == False
        assert ElementStorage().from_dict(self.instance.to_dict()) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert other.from_dict(self.instance.to_dict()) == False

        self.instance._storageName = 1
        assert (self.instance.isConform, str(self.instance), self.instance.to_dict()) == (False, "class not conform", {})
        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_check_element_conformity(self):
        assert self.instance.check_element_conformity({"uuid": "a"}) == True

        for element in [None, 1, [], {}, {"uuid": 1}, {"uuid": ""}, {"name": "a"}]:
            assert self.instance.check_element_conformity(element) == self.instance.save_element(element) == False
        assert self.instance.read_elements() == []

    def test_save_and_read(self):
        element = {"uuid": "a", "values": [1]}
        assert self.instance.save_element(element) == self.instance.save_element({"uuid": "b"}) == True

        # the storage keeps and gives copies
        element["values"].append(2)
        self.instance.read_elements()[0]["values"].append(3)
        self.instance.read_element("a")["values"].append(4)
        assert self.instance.read_element("a") == {"uuid": "a", "values": [1]}

        # replaced at the same place
        assert self.instance.save_element({"uuid": "a", "values": []}) == True
        assert self.instance.read_elements() == [{"uuid": "a", "values": []}, {"uuid": "b"}]
        assert self.instance.read_element("unknown") is None

    def test_change(self):
        assert self.instance.save_element({"uuid": "a", "count": 1}) == self.instance.save_element({"uuid": "b", "count": 1}) == True
        assert self.instance.change_element("a", lambda element: {**element, "count": element["count"] + 1}) == True
        assert [element["count"] for element in self.instance.read_elements()] == [2, 1]

        for method in [lambda element: None, lambda element: {**element, "uuid": "b"}, lambda element: element["unknown"], "not_a_method"]:
            assert self.instance.change_element("a", method) == False
        assert self.instance.change_element("unknown", lambda element: element) == False
        assert self.instance.read_element("a") == {"uuid": "a", "count": 2}

    def test_remove(self):
        assert self.instance.save_element({"uuid": "a"}) == True
        assert self.instance.remove_element("b") == self.instance.remove_element(None) == False
        assert self.instance.remove_element("a") == True
        assert self.instance.read_elements() == []

    def test_storage_not_available(self):
        # a daughter which can not read its elements
        with mock.patch.object(self.instance, "read_data", return_value=None):
            assert self.instance.read_elements() is None
            assert self.instance.read_element("a") is None
            assert self.instance.save_element({"uuid": "a"}) == self.instance.remove_element("a") == self.instance.change_element("a", dict) == False

    def test_data_version(self):
        # in memory: the elements are always read again
        assert self.instance.get_data_version() is None
