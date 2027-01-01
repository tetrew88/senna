"""extra import"""
import unittest

"""core imports"""
from classes.notifications.notification import *
from tests.commons.commonClassTests_u import *

class Test_notification_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Notification

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                readers
                is_same
                update
                from_dict
    """

    coreClass = Notification

    def setUp(self):
        self.instance = Notification(notificationTitle="low battery", notificationText="sensor of the corridor", notificationLevel="warning", notificationSender="house", notificationCount=2, notificationReaders=["tetrew"], id=1, readOnly=False)

    def test_creation(self):
        notification = Notification()
        assert (notification.notificationTitle, notification.notificationText, notification.notificationLevel, notification.notificationSender, notification.notificationCount, notification.notificationReaders) == ("", "", "information", "", 1, [])
        assert (notification.isConform, self.instance.isConform) == (True, True)
        assert Notification.get_hidden_attributes_names() == ["notificationText"]

        for text in ["notificationTitle: low battery", "notificationCount: 2", "notificationReaders: ['tetrew']"]:
            assert text in str(self.instance)

        # the list given stays the one of the caller
        readers = ["tetrew"]
        notification = Notification(notificationReaders=readers, readOnly=False)
        readers.append("lea")
        notification.notificationReaders.append("lea")
        assert notification.notificationReaders == ["tetrew"]

    def test_attributes(self):
        values = {
            "notificationTitle": (["new", "", "x" * 100], [1, None, "x" * 101, "two\nlines", " space"]),
            "notificationText": (["new", "", "two\nlines", "x" * 500], [1, None, "x" * 501]),
            "notificationLevel": (["information", "good", "warning", "error"], ["", "other", None, 1]),
            "notificationSender": (["new", ""], [1, None, "x" * 101, "two\nlines"]),
            "notificationCount": ([1, 50], [0, -1, True, 1.5, "1", None]),
            "notificationReaders": ([[], ["tetrew", "lea"]], ["tetrew", [1], [""], ["tetrew", "tetrew"]])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(Notification(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                # None: no list given
                with self.assertRaises(TypeError):
                    Notification(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(Notification(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", badValues[0])
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)
            setattr(self.instance, f"_{name}", backup)

        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_readers(self):
        assert (self.instance.is_read(), self.instance.is_read("tetrew"), self.instance.is_read("lea")) == (True, True, False)
        assert self.instance.add_reader("lea") == self.instance.add_reader("lea") == True
        assert self.instance.notificationReaders == ["tetrew", "lea"]
        assert self.instance.add_reader("") == self.instance.add_reader(None) == Notification().add_reader("lea") == False
        assert Notification().is_read() == False

    def test_is_same(self):
        same = Notification(notificationTitle="low battery", notificationText="sensor of the corridor", notificationLevel="warning", notificationSender="house", readOnly=False)
        assert self.instance.is_same(same) == True

        for name, value in [("notificationTitle", "other"), ("notificationText", "other"), ("notificationLevel", "error"), ("notificationSender", "other")]:
            other = same.clone(readOnly=False)
            setattr(other, name, value)
            assert self.instance.is_same(other) == False

        assert self.instance.is_same(None) == self.instance.is_same(MainClass()) == False

    def test_update(self):
        newValues = {"notificationTitle": "a", "notificationText": "b", "notificationLevel": "good", "notificationSender": "c", "notificationCount": 7, "notificationReaders": ["lea"]}
        assert self.instance.update({**newValues, "unknownKey": 1}) == True
        assert {name: getattr(self.instance, name) for name in newValues} == newValues
        assert self.instance.update({"description": "new"}) == True
        assert self.instance.update({"unknownKey": 1}) == self.instance.update(None) == Notification().update(newValues) == False

    def test_from_dict(self):
        other = Notification(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}, {**self.instance.to_dict(), "notificationLevel": "bad"}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert Notification().from_dict(self.instance.to_dict()) == False
