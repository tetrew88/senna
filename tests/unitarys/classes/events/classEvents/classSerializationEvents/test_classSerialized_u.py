"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *

class Test_classSerialized_u(unittest.TestCase):
    """
        testing class of the ClassSerialized

            attribute:
                classSerialized: class to test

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
        self.classSerialized = ClassSerialized(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerialized",
            event="class serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSerialized, ClassSerialized)
        assert isinstance(self.classSerialized, ClassSerializationEvent)
        assert isinstance(self.classSerialized, ClassEvent)
        assert isinstance(self.classSerialized, Event)
        assert isinstance(self.classSerialized, MainClass)
        assert isinstance(self.classSerialized, Exception)

        assert self.classSerialized.id == 1
        assert self.classSerialized.serializationFormat == "json"
        assert self.classSerialized.targetId == 42
        assert self.classSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classSerialized.targetClassName == "TestTargetClass"
        assert self.classSerialized.targetClassId == 10
        assert self.classSerialized.targetClassCode == 0x100
        assert self.classSerialized.eventType == "classSerialized"
        assert self.classSerialized.event == "class serialized"
        assert self.classSerialized.classType == "ClassSerialized"
        assert self.classSerialized.className == "ClassSerialized"
        assert self.classSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassSerialized = ClassSerialized(readOnly=False)
        assert defaultClassSerialized.id == 0
        assert defaultClassSerialized.serializationFormat == "json"
        assert defaultClassSerialized.targetId == 0
        assert defaultClassSerialized.targetClassUuid == ""
        assert defaultClassSerialized.eventType == "classSerializationEvent"
        assert defaultClassSerialized.event == "class serialized"
        assert defaultClassSerialized.classType == "ClassSerialized"
        assert defaultClassSerialized.className == "ClassSerialized"
        assert defaultClassSerialized.isConform == True

        with self.assertRaises(ClassSerialized):
            raise defaultClassSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultClassSerialized
        with self.assertRaises(ClassEvent):
            raise defaultClassSerialized
        with self.assertRaises(Event):
            raise defaultClassSerialized

        with self.assertRaises(TypeError):
            ClassSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSerialized.to_dict()
        createdEvent = ClassSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSerialized.to_json()
        createdEvent = ClassSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classSerialized.id
        assert createdEvent.serializationFormat == self.classSerialized.serializationFormat
        assert createdEvent.targetId == self.classSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSerialized.to_bytes()
        createdEvent = ClassSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classSerialized.id
        assert createdEvent.serializationFormat == self.classSerialized.serializationFormat
        assert createdEvent.targetId == self.classSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassSerialized(
            serializationFormat="json_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classSerializationEvent_identity",
            event="class serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassSerialized_identity",
            description="instance of class serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class serialized event_identity",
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
                ClassSerialized.__init_from_dict__(instance.to_dict()),
                ClassSerialized.__init_from_json__(instance.to_json()),
                ClassSerialized.__init_from_bytes__(instance.to_bytes())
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
