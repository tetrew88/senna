"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classEqualityChecked import *

class Test_classEqualityChecked_u(unittest.TestCase):
    """
        testing class of the ClassEqualityChecked

            attribute:
                classEqualityChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        check_equality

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
        self.classEqualityChecked = ClassEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedClass",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classComparisonEvent",
            event="class equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassEqualityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassEqualityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classEqualityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classEqualityChecked, ClassEqualityChecked)
        assert isinstance(self.classEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.classEqualityChecked, ClassEvent)
        assert isinstance(self.classEqualityChecked, Event)
        assert isinstance(self.classEqualityChecked, MainClass)
        assert isinstance(self.classEqualityChecked, Exception)

        assert self.classEqualityChecked.id == 1
        assert self.classEqualityChecked.isEqual == False
        assert self.classEqualityChecked.comparedId == 99
        assert self.classEqualityChecked.targetId == 42
        assert self.classEqualityChecked.eventType == "classComparisonEvent"
        assert self.classEqualityChecked.classType == "ClassEqualityChecked"
        assert self.classEqualityChecked.className == "ClassEqualityChecked"
        assert self.classEqualityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassEqualityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classComparisonEvent"
        assert defaultEvt.event == "class equality checked"
        assert defaultEvt.classType == "ClassEqualityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassEqualityChecked):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassEqualityChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            ClassEqualityChecked(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ClassEqualityChecked(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classEqualityChecked.to_dict()
        createdEvent = ClassEqualityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassEqualityChecked)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassEqualityChecked.__init_from_dict__({"isEqual": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classEqualityChecked.to_json()
        createdEvent = ClassEqualityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassEqualityChecked)
        assert createdEvent.isEqual == self.classEqualityChecked.isEqual
        assert createdEvent.comparedId == self.classEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassEqualityChecked.__init_from_json__(json.dumps({"isEqual": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classEqualityChecked.to_bytes()
        createdEvent = ClassEqualityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassEqualityChecked)
        assert createdEvent.isEqual == self.classEqualityChecked.isEqual
        assert createdEvent.comparedId == self.classEqualityChecked.comparedId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassEqualityChecked.__init_from_bytes__(json.dumps({"isEqual": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isEqual(self):
        assert self.classEqualityChecked.isEqual == False

    def test_isEqual_setter(self):
        self.classEqualityChecked.isEqual = True
        assert self.classEqualityChecked.isEqual == True

        self.classEqualityChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.classEqualityChecked.isEqual = False
        self.classEqualityChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.classEqualityChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_isEqual_conformity(self):
        assert self.classEqualityChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.classEqualityChecked, "_isEqual", new="bad"):
            assert self.classEqualityChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classEqualityChecked.check_attributes_conformity() == True

        with patch.object(ClassComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.classEqualityChecked.check_attributes_conformity() == False

        with patch.object(self.classEqualityChecked, 'check_isEqual_conformity', return_value=False):
            assert self.classEqualityChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_check_equality(self):
        inst1 = MainClass(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = MainClass(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.classEqualityChecked.check_equality(inst1, inst2) == True
        assert self.classEqualityChecked.targetId == 10
        assert self.classEqualityChecked.comparedId == 20
        assert self.classEqualityChecked.isEqual == False

        assert self.classEqualityChecked.check_equality("not_a_mainclass", inst2) == False
        assert self.classEqualityChecked.check_equality(inst1, "not_a_mainclass") == False

        self.classEqualityChecked._readOnly = True
        assert self.classEqualityChecked.check_equality(inst1, inst2) == False
        self.classEqualityChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.classEqualityChecked.update(updateData) == True
        assert self.classEqualityChecked.id == 99
        assert self.classEqualityChecked.isEqual == True
        assert self.classEqualityChecked.comparedId == 88

        assert self.classEqualityChecked.update(False) == False
        assert self.classEqualityChecked.update({"unknownOnly": 123}) == False

        self.classEqualityChecked._readOnly = True
        assert self.classEqualityChecked.update(updateData) == False
        self.classEqualityChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classEqualityChecked.to_dict()
        assert data["id"] == 1
        assert data["isEqual"] == False
        assert data["comparedId"] == 99
        assert "checksum" in data

        dataNoChecksum = self.classEqualityChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classEqualityChecked, 'check_conformity', return_value=False):
            assert self.classEqualityChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.classEqualityChecked.to_dict()
        data["isEqual"] = True
        assert self.classEqualityChecked.from_dict(data) == True
        assert self.classEqualityChecked.isEqual == True

        assert self.classEqualityChecked.from_dict(False) == False
        assert self.classEqualityChecked.from_dict({"bad": "dict"}) == False

        self.classEqualityChecked._readOnly = True
        assert self.classEqualityChecked.from_dict(data) == False
        self.classEqualityChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classEqualityChecked)
        assert "id: 1" in strOutput
        assert "isEqual: False" in strOutput
        assert "comparedId: 99" in strOutput

        with patch.object(self.classEqualityChecked, 'check_conformity', return_value=False):
            assert str(self.classEqualityChecked) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassEqualityChecked(
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classComparisonEvent_identity",
            event="class equality checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassEqualityChecked_identity",
            description="instance of class equality checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassEqualityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class equality checked event_identity",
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
                ClassEqualityChecked.__init_from_dict__(instance.to_dict()),
                ClassEqualityChecked.__init_from_json__(instance.to_json()),
                ClassEqualityChecked.__init_from_bytes__(instance.to_bytes())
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
