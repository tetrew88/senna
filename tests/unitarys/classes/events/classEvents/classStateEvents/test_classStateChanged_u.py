"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *

class Test_classStateChanged_u(unittest.TestCase):
    """
        testing class of the ClassStateChanged

            attribute:
                classStateChanged: class to test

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
        self.classStateChanged = ClassStateChanged(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateChanged",
            event="class state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classStateChanged, ClassStateChanged)
        assert isinstance(self.classStateChanged, ClassStateEvent)
        assert isinstance(self.classStateChanged, ClassEvent)
        assert isinstance(self.classStateChanged, Event)
        assert isinstance(self.classStateChanged, MainClass)
        assert isinstance(self.classStateChanged, Exception)

        assert self.classStateChanged.id == 1
        assert self.classStateChanged.stateName == "isActive"
        assert self.classStateChanged.oldState == "False"
        assert self.classStateChanged.newState == "True"
        assert self.classStateChanged.targetId == 42
        assert self.classStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.classStateChanged.targetClassName == "TestTargetClass"
        assert self.classStateChanged.targetClassId == 10
        assert self.classStateChanged.targetClassCode == 0x100
        assert self.classStateChanged.eventType == "classStateChanged"
        assert self.classStateChanged.event == "class state changed"
        assert self.classStateChanged.classType == "ClassStateChanged"
        assert self.classStateChanged.className == "ClassStateChanged"
        assert self.classStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassStateChanged = ClassStateChanged(readOnly=False)
        assert defaultClassStateChanged.id == 0
        assert defaultClassStateChanged.stateName == ""
        assert defaultClassStateChanged.oldState == ""
        assert defaultClassStateChanged.newState == ""
        assert defaultClassStateChanged.targetId == 0
        assert defaultClassStateChanged.targetClassUuid == ""
        assert defaultClassStateChanged.eventType == "classStateEvent"
        assert defaultClassStateChanged.event == "class state changed"
        assert defaultClassStateChanged.classType == "ClassStateChanged"
        assert defaultClassStateChanged.className == "ClassStateChanged"
        assert defaultClassStateChanged.isConform == True

        with self.assertRaises(ClassStateChanged):
            raise defaultClassStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultClassStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultClassStateChanged
        with self.assertRaises(Event):
            raise defaultClassStateChanged

        with self.assertRaises(TypeError):
            ClassStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            ClassStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            ClassStateChanged(newState=123)
        with self.assertRaises(TypeError):
            ClassStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classStateChanged.to_dict()
        createdEvent = ClassStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassStateChanged)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "classStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classStateChanged.to_json()
        createdEvent = ClassStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassStateChanged)
        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.id == self.classStateChanged.id
        assert createdEvent.stateName == self.classStateChanged.stateName
        assert createdEvent.oldState == self.classStateChanged.oldState
        assert createdEvent.newState == self.classStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classStateChanged.to_bytes()
        createdEvent = ClassStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassStateChanged)
        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.id == self.classStateChanged.id
        assert createdEvent.stateName == self.classStateChanged.stateName
        assert createdEvent.oldState == self.classStateChanged.oldState
        assert createdEvent.newState == self.classStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateEvent_identity",
            event="class state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassStateChanged_identity",
            description="instance of class state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class state changed event_identity",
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
                ClassStateChanged.__init_from_dict__(instance.to_dict()),
                ClassStateChanged.__init_from_json__(instance.to_json()),
                ClassStateChanged.__init_from_bytes__(instance.to_bytes())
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
