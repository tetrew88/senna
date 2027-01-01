"""extra import"""
import threading
import time
from unittest import mock

"""core imports"""
from classes.buses.busManager import *
from classes.buses.networkEventBus import *

class RecordingBus(Bus):
    """
        bus which keeps its own events
    """
    def __init__(self, *arguments, **attributes):
        Bus.__init__(self, *arguments, **attributes)
        self.events = []

    def on_event(self, event):
        self.events.append(event)


class RecordingBusManager(BusManager):
    """
        manager which keeps its events and the ones of its buses
    """
    def __init__(self, *arguments, **attributes):
        BusManager.__init__(self, *arguments, **attributes)
        self.events = []

    def on_event(self, event):
        self.events.append(event)


class BusTests:
    """
        methods shared by the tests of the buses
    """

    def wait_until(self, condition, timeout: float = 10):
        """
            method used for wait for the work of the subscribers, done in the background (return: bool (False if the condition is never true))
        """
        limit = time.monotonic() + timeout

        while condition() == False and time.monotonic() < limit:
            time.sleep(0.005)

        return condition()

    def start_bus(self, bus):
        """
            method used for start a bus, it is stopped at the end of the test (return: the bus)
        """
        assert bus.start() == True
        self.addCleanup(self.end_bus, bus)

        return bus

    def end_bus(self, bus):
        bus.unlock()
        bus.stop(1)

    def create_blocked_handler(self):
        """
            method used for create a function which blocks its subscriber, it is released at the end of the test
            (return: (function, event set when it is called, event to set for release it, list of the received elements))
        """
        entered = threading.Event()
        release = threading.Event()
        received = []
        self.addCleanup(release.set)

        def handler(element):
            received.append(element)
            entered.set()
            release.wait(10)

        return handler, entered, release, received

    def get_events_names(self, source):
        return [type(event).__name__ for event in source.events]


class BusAttributesTests(BusTests):
    """
        tests shared by the classes of the buses which have attributes

            each test class gives:
                goodValues: {attribute: (value, other value)}
                badValues: {attribute: refused values}
                readOnlyNames: attributes which can not be modified
                corruptedNames: internal attributes, None makes the class not conform
                motherClass: first mother
    """

    def test_creation(self):
        assert self.coreClass().isConform == True
        instance = self.coreClass(**{name: values[0] for name, values in self.goodValues.items()})

        for name, values in self.goodValues.items():
            assert getattr(instance, name) == values[0]

        for name, badValues in {**self.badValues, "id": ["bad"]}.items():
            for badValue in badValues:
                with self.assertRaises(TypeError):
                    self.coreClass(**{name: badValue})

    def test_attributes(self):
        for name, values in self.goodValues.items():
            for value in values:
                version = self.instance.instanceVersion
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == value
                assert self.instance.instanceVersion == version + 1

            for badValue in self.badValues[name]:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, badValue)

            with self.assertRaises(PermissionError):
                setattr(self.coreClass(), name, values[0])

        for name in self.readOnlyNames:
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, getattr(self.instance, name))

    def test_lists_are_copied(self):
        for name, values in self.goodValues.items():
            if isinstance(values[0], list):
                given = list(values[0])
                setattr(self.instance, name, given)
                given.append("added")
                getattr(self.instance, name).append("added")
                assert getattr(self.instance, name) == values[0]

    def test_conformity(self):
        for name in (*self.corruptedNames, "_id"):
            instance = self.coreClass()
            setattr(instance, name, None)
            assert instance.check_attributes_conformity() == False
            assert instance.to_dict() == {}
            assert str(instance) == NOT_CONFORM_TEXT

    def test_update(self):
        for name, values in self.goodValues.items():
            assert self.instance.update({name: values[1], "unknown": 1}) == True
            assert getattr(self.instance, name) == values[1]
            assert self.coreClass().update({name: values[1]}) == False

        assert self.instance.update({"description": "testDescription"}) == True
        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False

    def test_from_dict(self):
        data = self.instance.to_dict()
        other = self.coreClass(readOnly=False)
        assert other.from_dict(data) == True
        assert other == self.instance
        assert self.instance.from_dict("bad") == False
        assert self.coreClass().from_dict(data) == False

        for name, badValues in self.badValues.items():
            assert self.instance.from_dict(data | {name: badValues[0], "description": "changed"}) == False
            assert self.instance.to_dict() == data

        with mock.patch.object(self.motherClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False

        with mock.patch.object(self.motherClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test_str(self):
        for name in self.goodValues:
            assert f"{name}: {getattr(self.instance, name)}" in str(self.instance)
