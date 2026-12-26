"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveUpdated import *

class Test_classTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the ClassTimeToLiveUpdated

            attribute:
                classTimeToLiveUpdated: class to test

            test list:
                class conformity
                creation

                properties:
                    oldTimeToLive
                    newTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_oldTimeToLive_conformity
                        check_newTimeToLive_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classTimeToLiveUpdated = ClassTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTimeToLiveUpdated, ClassTimeToLiveUpdated)
        assert isinstance(self.classTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.classTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.classTimeToLiveUpdated, Event)
        assert isinstance(self.classTimeToLiveUpdated, MainClass)
        assert isinstance(self.classTimeToLiveUpdated, Exception)

        assert self.classTimeToLiveUpdated.id == 1
        assert self.classTimeToLiveUpdated.oldTimeToLive == 60
        assert self.classTimeToLiveUpdated.newTimeToLive == 300
        assert self.classTimeToLiveUpdated.targetId == 42
        assert self.classTimeToLiveUpdated.eventType == "classLifeCycleEvent"
        assert self.classTimeToLiveUpdated.classType == "ClassTimeToLiveUpdated"
        assert self.classTimeToLiveUpdated.className == "ClassTimeToLiveUpdated"
        assert self.classTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classLifeCycleEvent"
        assert defaultEvt.event == "class time to live updated"
        assert defaultEvt.classType == "ClassTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTimeToLiveUpdated.to_dict()
        createdEvent = ClassTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTimeToLiveUpdated.to_json()
        createdEvent = ClassTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTimeToLiveUpdated.to_bytes()
        createdEvent = ClassTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.classTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.classTimeToLiveUpdated.oldTimeToLive = 120
        assert self.classTimeToLiveUpdated.oldTimeToLive == 120

        self.classTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.classTimeToLiveUpdated.oldTimeToLive = 240
        self.classTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.classTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.classTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.classTimeToLiveUpdated.newTimeToLive = 600
        assert self.classTimeToLiveUpdated.newTimeToLive == 600

        self.classTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.classTimeToLiveUpdated.newTimeToLive = 900
        self.classTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.classTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.classTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.classTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.classTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.classTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.classTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.classTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.classTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.classTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.classTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classTimeToLiveUpdated.update(updateData) == True
        assert self.classTimeToLiveUpdated.id == 99
        assert self.classTimeToLiveUpdated.oldTimeToLive == 100
        assert self.classTimeToLiveUpdated.newTimeToLive == 500
        assert self.classTimeToLiveUpdated.targetId == 88

        assert self.classTimeToLiveUpdated.update(False) == False
        assert self.classTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.classTimeToLiveUpdated._readOnly = True
        assert self.classTimeToLiveUpdated.update(updateData) == False
        self.classTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.classTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.classTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.classTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.classTimeToLiveUpdated.from_dict(data) == True
        assert self.classTimeToLiveUpdated.oldTimeToLive == 180
        assert self.classTimeToLiveUpdated.newTimeToLive == 720

        assert self.classTimeToLiveUpdated.from_dict(False) == False
        assert self.classTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.classTimeToLiveUpdated._readOnly = True
        assert self.classTimeToLiveUpdated.from_dict(data) == False
        self.classTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.classTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.classTimeToLiveUpdated) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classLifeCycleEvent_identity",
            event="class time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTimeToLiveUpdated_identity",
            description="instance of class time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class time to live updated event_identity",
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
                ClassTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                ClassTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                ClassTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
