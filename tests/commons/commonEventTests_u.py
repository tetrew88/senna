"""extra import"""
import copy
import inspect
import json
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.events.event import *
from classes.events.errors.error import Error
from tests.commons.testHelpers.testValues import *

class CommonEventTests_u:
    """
        unitary tests shared by all the events and errors

            each test class of an event inherit of this class and give:
                eventClass: class to test
                mothers: direct mothers of the class to test, in the order of the heritage
                defaultValues: default values of the class to test (except the values of DEFAULT_VALUES and of the target)

            attribute:
                instance: instance of the class to test, all its attributes have the first value of TEST_VALUES

            test list:
                class conformity
                creation (default values, given values, bad values)
                precise except (the class is caught by each of its mothers)

                attributes (each test check all the attributes of the class):
                    properties, conformity, update, to_dict, from_dict, __str__

                static methods:
                    __init_from_dict__
                    __init_from_json__
                    __init_from_bytes__

                identity and readOnly:
                    restore_identity, clone, unlock, containers
    """

    eventClass = None
    mothers = ()
    defaultValues = {}

    def setUp(self):
        self.instance = self.build_instance()

        # the source is old: a class rebuilt from its data must keep these datetimes
        self.instance._instantiationDatetime = datetime(2001, 1, 1, 1, 1, 1, tzinfo=timezone.utc)
        self.instance._lastModificationDatetime = datetime(2001, 1, 2, 1, 1, 1, tzinfo=timezone.utc)


    """tools of the tests"""
    def get_attributes(self):
        """
            method used for get the names and the types of all the attributes of the class to test
            (except readOnly and eventDatetime, tested separately)

                return:
                    dict
        """
        attributes = {}

        for name, parameter in inspect.signature(self.eventClass.__init__).parameters.items():
            if name not in ("self", "readOnly", "eventDatetime"):
                attributes[name] = parameter.annotation

        return attributes

    def get_target_default_values(self):
        """
            method used for get the default values of the attributes of the target (an event without target have none)
        """
        return {}

    def get_value(self, name: str, position: int = 0):
        """
            method used for get a copy of a value of TEST_VALUES (0: first value, 1: second value)
        """
        return copy.deepcopy(TEST_VALUES[name][position])

    def build_instance(self, readOnly: bool = False, position: int = 0):
        """
            method used for create an instance: all the attributes have a value different from the default value
        """
        values = {}

        for name in self.get_attributes():
            values[name] = self.get_value(name, position)

        return self.eventClass(**values, eventDatetime=datetime(2025, 6, 15, 8, 30), readOnly=readOnly)


    """class tests"""
    def test_class_conformity(self):
        assert self.eventClass.__bases__ == self.mothers
        assert isinstance(self.instance, Event)
        assert isinstance(self.instance, MainClass)
        assert isinstance(self.instance, Exception)
        assert isinstance(self.instance, Error) == issubclass(self.eventClass, Error)

        for name in self.get_attributes():
            assert getattr(self.instance, name) == self.get_value(name), name

        assert self.instance.eventDatetime == datetime(2025, 6, 15, 8, 30).astimezone(timezone.utc)
        assert self.instance.readOnly == False
        assert self.instance.isConform == True


    def test_creation(self):
        className = self.eventClass.__name__
        awaitedValues = {**DEFAULT_VALUES, "className": className, "classType": className, **self.get_target_default_values(), **self.defaultValues}
        defaultInstance = self.eventClass()

        assert set(awaitedValues) == set(self.get_attributes()) | {"readOnly"}

        for name, awaitedValue in awaitedValues.items():
            assert getattr(defaultInstance, name) == awaitedValue, name
            assert type(getattr(defaultInstance, name)) == type(awaitedValue), name

        assert defaultInstance.isConform == True

        for name, attributeType in self.get_attributes().items():
            with self.assertRaises(TypeError, msg=name):
                self.eventClass(**{name: BAD_VALUES[attributeType]})

        for name in ("classLevel", "eventLevel", "priority"):
            for badLevel in (-1, 4):
                with self.assertRaises(TypeError, msg=name):
                    self.eventClass(**{name: badLevel})

        with self.assertRaises(TypeError):
            self.eventClass(readOnly="bad_bool")
        with self.assertRaises(TypeError):
            self.eventClass(eventDatetime="bad_datetime")


    def test_precise_except(self):
        for mother in self.eventClass.__mro__:
            if mother not in (MainClass, object):
                with self.assertRaises(mother):
                    raise self.instance


    """attributes tests"""
    def test_properties(self):
        for name, attributeType in self.get_attributes().items():
            newValue = self.get_value(name, 1)

            setattr(self.instance, name, newValue)
            assert getattr(self.instance, name) == newValue, name

            with self.assertRaises(TypeError, msg=name):
                setattr(self.instance, name, BAD_VALUES[attributeType])
            assert getattr(self.instance, name) == newValue, name


    def test_check_attributes_conformity(self):
        assert self.instance.check_attributes_conformity() == True

        for name, attributeType in self.get_attributes().items():
            goodValue = getattr(self.instance, f"_{name}")
            setattr(self.instance, f"_{name}", BAD_VALUES[attributeType])

            assert getattr(self.instance, f"check_{name}_conformity")() == False, name
            assert self.instance.check_attributes_conformity() == False, name
            assert self.instance.isConform == False, name
            assert self.instance.to_dict() == {}, name
            assert str(self.instance) == NOT_CONFORM_TEXT, name

            setattr(self.instance, f"_{name}", goodValue)
            assert getattr(self.instance, f"check_{name}_conformity")() == True, name

        assert self.instance.check_attributes_conformity() == True


    def test_check_attributes_conformity_bad_content(self):
        # the type is good but the content is not
        badContents = {
            "classLevel": [-1, 4],
            "eventLevel": [-1, 4],
            "priority": [-1, 4],
            "tags": [["goodTag", 123]],
            "extraData": [{"goodKey": 1, 123: 2}]
        }

        for name, badValues in badContents.items():
            goodValue = getattr(self.instance, f"_{name}")

            for badValue in badValues:
                setattr(self.instance, f"_{name}", badValue)
                assert getattr(self.instance, f"check_{name}_conformity")() == False, (name, badValue)
                assert self.instance.check_attributes_conformity() == False, (name, badValue)
                assert self.instance.to_dict() == {}, (name, badValue)

            setattr(self.instance, f"_{name}", goodValue)

        assert self.instance.check_attributes_conformity() == True


    def test_update(self):
        for name in self.get_attributes():
            # the instanceVersion is tested alone: it change at each modification
            if name != "instanceVersion":
                instance = self.build_instance()
                assert instance.update({name: self.get_value(name, 1)}) == True, name

                for otherName in self.get_attributes():
                    if otherName != "instanceVersion":
                        position = 1 if otherName == name else 0
                        assert getattr(instance, otherName) == self.get_value(otherName, position), (name, otherName)

        assert self.instance.update({"instanceVersion": 12}) == True
        assert self.instance.instanceVersion == 12

        assert self.instance.update({"unknownKey": 1}) == False
        assert self.instance.update("not_a_dict") == False

        assert self.instance.update({"readOnly": True}) == True
        assert self.instance.readOnly == True
        for name in self.get_attributes():
            assert self.instance.update({name: self.get_value(name, 1)}) == False, name


    def test_to_dict(self):
        data = self.instance.to_dict()

        for name in self.get_attributes():
            assert data[name] == self.get_value(name), name

        assert data["readOnly"] == False
        assert data["uuid"] == self.instance.uuid
        assert data["checksum"] == self.instance.checksum
        assert data["eventDatetimeIsoFormat"] == self.instance.eventDatetimeIsoFormat
        assert "checksum" not in self.instance.to_dict(excludeChecksum=True)


    def test_from_dict(self):
        source = self.build_instance(readOnly=True)
        target = self.eventClass(readOnly=False)

        assert target.from_dict(source.to_dict()) == True
        assert target == source
        assert target.to_dict() == source.to_dict()
        assert target.readOnly == True

        # the class is now locked: nothing change
        assert target.from_dict(self.build_instance(position=1).to_dict()) == False
        assert target == source

        target = self.eventClass(readOnly=False)
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False


    def test_failure_of_the_mother(self):
        mother = self.eventClass.__bases__[0]
        data = self.instance.to_dict()

        if "to_dict" in vars(self.eventClass):
            with mock.patch.object(mother, "to_dict", return_value=False):
                assert self.instance.to_dict() == {}

        if "from_dict" in vars(self.eventClass):
            checksum = self.instance.checksum
            with mock.patch.object(mother, "from_dict", return_value=False):
                assert self.instance.from_dict(data) == False
            assert self.instance.checksum == checksum

        if "check_attributes_conformity" in vars(self.eventClass):
            with mock.patch.object(mother, "check_attributes_conformity", return_value=False):
                assert self.instance.check_attributes_conformity() == False


    def test__str__(self):
        text = str(self.instance)

        for name in self.get_attributes():
            assert f"{name}: {self.get_value(name)}\n" in text, name

        assert f"strEventDatetime: {self.instance.strEventDatetime}\n" in text
        assert f"eventDatetimeIsoFormat: {self.instance.eventDatetimeIsoFormat}\n" in text


    """static methods tests"""
    def check_rebuilt_instance(self, rebuilt):
        """
            method used for check that a rebuilt instance is the same than the source
        """
        assert type(rebuilt) == self.eventClass
        assert rebuilt == self.instance
        assert rebuilt.checksum == self.instance.checksum
        assert rebuilt.uuid == self.instance.uuid
        assert rebuilt.instantiationDatetime == self.instance.instantiationDatetime
        assert rebuilt.lastModificationDatetime == self.instance.lastModificationDatetime

        for name in self.get_attributes():
            assert getattr(rebuilt, name) == self.get_value(name), name


    def test__init_from_dict__(self):
        data = self.instance.to_dict()
        self.check_rebuilt_instance(self.eventClass.__init_from_dict__(data))

        with self.assertRaises(TypeError):
            self.eventClass.__init_from_dict__(False)

        for name in [*self.get_attributes(), "readOnly", "eventDatetimeIsoFormat"]:
            with self.assertRaises(KeyError, msg=name):
                self.eventClass.__init_from_dict__({key: value for key, value in data.items() if key != name})


    def test__init_from_json__(self):
        self.check_rebuilt_instance(self.eventClass.__init_from_json__(self.instance.to_json()))

        with self.assertRaises(TypeError):
            self.eventClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            self.eventClass.__init_from_json__(json.dumps({"id": 1}))


    def test__init_from_bytes__(self):
        self.check_rebuilt_instance(self.eventClass.__init_from_bytes__(self.instance.to_bytes()))

        with self.assertRaises(TypeError):
            self.eventClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            self.eventClass.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def test_restore_identity(self):
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }
        checksum = self.instance.checksum

        assert self.instance.restore_identity({}) == False
        assert self.instance.checksum == checksum

        assert self.instance.restore_identity(data) == True
        for name, value in data.items():
            assert getattr(self.instance, name) == value, name

        with self.assertRaises(TypeError):
            self.instance.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_clone_new_identity_same_content(self):
        # the source is old (see setUp): its datetimes must not be copied in the clone
        checksum = self.instance.checksum
        beforeClone = datetime.now(timezone.utc)

        clone = self.instance.clone()

        assert clone.instantiationDatetime >= beforeClone
        assert clone.lastModificationDatetime >= beforeClone
        assert type(clone) == self.eventClass
        assert clone.uuid != self.instance.uuid
        assert self.instance.checksum == checksum

        for name in self.get_attributes():
            assert getattr(clone, name) == self.get_value(name), name
        assert clone.eventDatetime == self.instance.eventDatetime


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        for name, attributeType in self.get_attributes().items():
            if attributeType in (dict, list):
                assert getattr(self.instance, name) is getattr(self.instance, name), name
