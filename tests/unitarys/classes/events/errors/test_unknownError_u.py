"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.unknownError import *

class Test_unknownError_u(unittest.TestCase):
    """
        testing class of the UnknownError

            attribute:
                unknownError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.unknownError = UnknownError(
            id=1,
            eventId=10,
            eventType="unknownError",
            event="unknown error message",
            subEvent="testSubUnknownError",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="UnknownError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=2,
            classCode=0x500,
            className="UnknownError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["unknownErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=3
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.unknownError, UnknownError)
        assert isinstance(self.unknownError, UnknownEvent)
        assert isinstance(self.unknownError, Error)
        assert isinstance(self.unknownError, Event)
        assert isinstance(self.unknownError, MainClass)
        assert isinstance(self.unknownError, Exception)

        assert self.unknownError.id == 1
        assert self.unknownError.eventId == 10
        assert self.unknownError.eventType == "unknownError"
        assert self.unknownError.event == "unknown error message"
        assert self.unknownError.subEvent == "testSubUnknownError"
        assert self.unknownError.eventCode == 500
        assert self.unknownError.eventLevel == 3
        assert self.unknownError.processed == False
        assert self.unknownError.classType == "UnknownError"
        assert self.unknownError.className == "UnknownError"
        assert self.unknownError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultUnknownError = UnknownError(readOnly=False)
        assert defaultUnknownError.id == 0
        assert defaultUnknownError.eventId == 0
        assert defaultUnknownError.eventType == "unknownError"
        assert defaultUnknownError.event == "unknown error"
        assert defaultUnknownError.classType == "UnknownError"
        assert defaultUnknownError.className == "UnknownError"
        assert defaultUnknownError.isConform == True

        with self.assertRaises(UnknownError):
            raise defaultUnknownError

        with self.assertRaises(UnknownEvent):
            raise defaultUnknownError

        with self.assertRaises(Error):
            raise defaultUnknownError

        with self.assertRaises(Event):
            raise defaultUnknownError

        with self.assertRaises(Exception):
            raise defaultUnknownError

        with self.assertRaises(TypeError):
            UnknownError(id="bad_int")
        with self.assertRaises(TypeError):
            UnknownError(eventId="bad_int")
        with self.assertRaises(TypeError):
            UnknownError(eventType=123)
        with self.assertRaises(TypeError):
            UnknownError(event=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.unknownError.to_dict()
        createdError = UnknownError.__init_from_dict__(validDict)

        assert isinstance(createdError, UnknownError)
        assert isinstance(createdError, UnknownEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.eventId == validDict["eventId"]
        assert createdError.eventType == validDict["eventType"]
        assert createdError.event == validDict["event"]
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            UnknownError.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            UnknownError.__init_from_dict__({"eventId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.unknownError.to_json()
        createdError = UnknownError.__init_from_json__(validJson)

        assert isinstance(createdError, UnknownError)
        assert isinstance(createdError, UnknownEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == self.unknownError.id
        assert createdError.eventId == self.unknownError.eventId
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            UnknownError.__init_from_json__(False)

        with self.assertRaises(KeyError):
            UnknownError.__init_from_json__(json.dumps({"eventId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.unknownError.to_bytes()
        createdError = UnknownError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, UnknownError)
        assert isinstance(createdError, UnknownEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == self.unknownError.id
        assert createdError.eventId == self.unknownError.eventId
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            UnknownError.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            UnknownError.__init_from_bytes__(json.dumps({"eventId": 1}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return UnknownError(
            eventId=1,
            eventType="unknownError_identity",
            event="unknown error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="UnknownError_identity",
            description="instance of unknown error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="UnknownError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an unknown error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                UnknownError.__init_from_dict__(instance.to_dict()),
                UnknownError.__init_from_json__(instance.to_json()),
                UnknownError.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
