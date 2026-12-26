"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classMetadataEvent import *

class Test_classMetadataEvent_u(unittest.TestCase):
    """
        testing class of the ClassMetadataEvent

            attribute:
                classMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.classMetadataEvent = ClassMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.classMetadataEvent, ClassEvent)
        assert isinstance(self.classMetadataEvent, Event)
        assert isinstance(self.classMetadataEvent, MainClass)
        assert isinstance(self.classMetadataEvent, Exception)

        assert self.classMetadataEvent.id == 1
        assert self.classMetadataEvent.metadataField == "extraData"
        assert self.classMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.classMetadataEvent.targetId == 42
        assert self.classMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classMetadataEvent.eventType == "classMetadataEvent"
        assert self.classMetadataEvent.classType == "ClassMetadataEvent"
        assert self.classMetadataEvent.className == "ClassMetadataEvent"
        assert self.classMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classMetadataEvent"
        assert defaultEvent.event == "class metadata event"
        assert defaultEvent.classType == "ClassMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            ClassMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classMetadataEvent.to_dict()
        createdEvent = ClassMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classMetadataEvent.to_json()
        createdEvent = ClassMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == self.classMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.classMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classMetadataEvent.to_bytes()
        createdEvent = ClassMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == self.classMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.classMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.classMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.classMetadataEvent.metadataField = "description"
        assert self.classMetadataEvent.metadataField == "description"

        self.classMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classMetadataEvent.metadataField = "blocked"
        self.classMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.classMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.classMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.classMetadataEvent.modifiedKeys == ["host", "port"]

        self.classMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classMetadataEvent.modifiedKeys = ["blocked"]
        self.classMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.classMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.classMetadataEvent, "_metadataField", new=123):
            assert self.classMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.classMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.classMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.classMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.classMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.classMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classMetadataEvent.update(updateData) == True
        assert self.classMetadataEvent.id == 99
        assert self.classMetadataEvent.metadataField == "sourceName"
        assert self.classMetadataEvent.modifiedKeys == ["origin"]
        assert self.classMetadataEvent.targetId == 88

        assert self.classMetadataEvent.update(False) == False
        assert self.classMetadataEvent.update({"unknownOnly": 123}) == False

        self.classMetadataEvent._readOnly = True
        assert self.classMetadataEvent.update(updateData) == False
        self.classMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classMetadataEvent, 'check_conformity', return_value=False):
            assert self.classMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.classMetadataEvent.from_dict(data) == True
        assert self.classMetadataEvent.metadataField == "description"
        assert self.classMetadataEvent.modifiedKeys == ["summary"]

        assert self.classMetadataEvent.from_dict(False) == False
        assert self.classMetadataEvent.from_dict({"bad": "dict"}) == False

        self.classMetadataEvent._readOnly = True
        assert self.classMetadataEvent.from_dict(data) == False
        self.classMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.classMetadataEvent) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classMetadataEvent_identity",
            event="class metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassMetadataEvent_identity",
            description="instance of class metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class metadata event_identity",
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
                ClassMetadataEvent.__init_from_dict__(instance.to_dict()),
                ClassMetadataEvent.__init_from_json__(instance.to_json()),
                ClassMetadataEvent.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = ClassMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys
