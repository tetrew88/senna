"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *

class Test_classDeserialized_u(unittest.TestCase):
    """
        testing class of the ClassDeserialized

            attribute:
                classDeserialized: class to test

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
        self.classDeserialized = ClassDeserialized(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classDeserialized",
            event="class deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDeserialized, ClassDeserialized)
        assert isinstance(self.classDeserialized, ClassSerializationEvent)
        assert isinstance(self.classDeserialized, ClassEvent)
        assert isinstance(self.classDeserialized, Event)
        assert isinstance(self.classDeserialized, MainClass)
        assert isinstance(self.classDeserialized, Exception)

        assert self.classDeserialized.id == 1
        assert self.classDeserialized.serializationFormat == "json"
        assert self.classDeserialized.targetId == 42
        assert self.classDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classDeserialized.targetClassName == "TestTargetClass"
        assert self.classDeserialized.targetClassId == 10
        assert self.classDeserialized.targetClassCode == 0x100
        assert self.classDeserialized.eventType == "classDeserialized"
        assert self.classDeserialized.event == "class deserialized"
        assert self.classDeserialized.classType == "ClassDeserialized"
        assert self.classDeserialized.className == "ClassDeserialized"
        assert self.classDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassDeserialized = ClassDeserialized(readOnly=False)
        assert defaultClassDeserialized.id == 0
        assert defaultClassDeserialized.serializationFormat == "json"
        assert defaultClassDeserialized.targetId == 0
        assert defaultClassDeserialized.targetClassUuid == ""
        assert defaultClassDeserialized.eventType == "classSerializationEvent"
        assert defaultClassDeserialized.event == "class deserialized"
        assert defaultClassDeserialized.classType == "ClassDeserialized"
        assert defaultClassDeserialized.className == "ClassDeserialized"
        assert defaultClassDeserialized.isConform == True

        with self.assertRaises(ClassDeserialized):
            raise defaultClassDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultClassDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultClassDeserialized
        with self.assertRaises(Event):
            raise defaultClassDeserialized

        with self.assertRaises(TypeError):
            ClassDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDeserialized.to_dict()
        createdEvent = ClassDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDeserialized.to_json()
        createdEvent = ClassDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classDeserialized.id
        assert createdEvent.serializationFormat == self.classDeserialized.serializationFormat
        assert createdEvent.targetId == self.classDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDeserialized.to_bytes()
        createdEvent = ClassDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classDeserialized.id
        assert createdEvent.serializationFormat == self.classDeserialized.serializationFormat
        assert createdEvent.targetId == self.classDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassDeserialized(
            serializationFormat="json_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classSerializationEvent_identity",
            event="class deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassDeserialized_identity",
            description="instance of class deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class deserialized event_identity",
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
                ClassDeserialized.__init_from_dict__(instance.to_dict()),
                ClassDeserialized.__init_from_json__(instance.to_json()),
                ClassDeserialized.__init_from_bytes__(instance.to_bytes())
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
