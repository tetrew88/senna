"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.unknownEvent import *
from classes.events.errors.error import *

class Test_unknownEvent_u(unittest.TestCase):
    """
        testing class of the UnknownEvent

            attribute:
                unknownEvent: class to test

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
        self.unknownEvent = UnknownEvent(
            id=1,
            eventId=20,
            eventType="unknownEvent",
            event="unknown event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="UnknownEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="UnknownEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["unknownEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.unknownEvent, UnknownEvent)
        assert isinstance(self.unknownEvent, Event)
        assert isinstance(self.unknownEvent, MainClass)
        assert isinstance(self.unknownEvent, Exception)
        assert not isinstance(self.unknownEvent, Error)

        assert self.unknownEvent.id == 1
        assert self.unknownEvent.eventId == 20
        assert self.unknownEvent.eventType == "unknownEvent"
        assert self.unknownEvent.event == "unknown event"
        assert self.unknownEvent.subEvent == "testSubEvent"
        assert self.unknownEvent.eventCode == 404
        assert self.unknownEvent.eventLevel == 1
        assert self.unknownEvent.processed == False
        assert self.unknownEvent.classType == "UnknownEvent"
        assert self.unknownEvent.className == "UnknownEvent"
        assert self.unknownEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = UnknownEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.eventType == "unknownEvent"
        assert defaultEvt.event == "unknown event"
        assert defaultEvt.classType == "UnknownEvent"
        assert defaultEvt.isConform == True
        assert not isinstance(defaultEvt, Error)

        with self.assertRaises(UnknownEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt
        with self.assertRaises(Exception):
            raise defaultEvt

        with self.assertRaises(TypeError):
            UnknownEvent(eventId="bad_int")
        with self.assertRaises(TypeError):
            UnknownEvent(eventType=123)
        with self.assertRaises(TypeError):
            UnknownEvent(processed="not_a_bool")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.unknownEvent.to_dict()
        createdEvent = UnknownEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Event)
        assert not isinstance(createdEvent, Error)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.eventType == "unknownEvent"
        assert createdEvent.event == "unknown event"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_dict__({"eventType": "unknownEvent"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.unknownEvent.to_json()
        createdEvent = UnknownEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.eventType == "unknownEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_json__(json.dumps({"eventType": "unknownEvent"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.unknownEvent.to_bytes()
        createdEvent = UnknownEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, UnknownEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.eventType == "unknownEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            UnknownEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            UnknownEvent.__init_from_bytes__(json.dumps({"eventType": "unknownEvent"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return UnknownEvent(
            eventId=1,
            eventType="unknownEvent_identity",
            event="unknown event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="UnknownEvent_identity",
            description="instance of unknown event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="UnknownEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an unknown event_identity",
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
                UnknownEvent.__init_from_dict__(instance.to_dict()),
                UnknownEvent.__init_from_json__(instance.to_json()),
                UnknownEvent.__init_from_bytes__(instance.to_bytes())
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
