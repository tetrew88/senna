"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classComparisonEvent import *

class Test_classComparisonEvent_u(unittest.TestCase):
    """
        testing class of the ClassComparisonEvent

            attribute:
                classComparisonEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    comparedId
                    comparedClassUuid
                    comparedClassName
                    comparedClassId
                    comparedClassCode

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_comparedId_conformity
                        check_comparedClassUuid_conformity
                        check_comparedClassName_conformity
                        check_comparedClassId_conformity
                        check_comparedClassCode_conformity
                        check_attributes_conformity

                    set methods:
                        set_compared_from_instance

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
        self.classComparisonEvent = ClassComparisonEvent(
            id=1,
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
            event="class comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassComparisonEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassComparisonEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classComparisonEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.classComparisonEvent, ClassEvent)
        assert isinstance(self.classComparisonEvent, Event)
        assert isinstance(self.classComparisonEvent, MainClass)
        assert isinstance(self.classComparisonEvent, Exception)

        assert self.classComparisonEvent.id == 1
        assert self.classComparisonEvent.comparedId == 99
        assert self.classComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"
        assert self.classComparisonEvent.comparedClassName == "TestComparedClass"
        assert self.classComparisonEvent.comparedClassId == 11
        assert self.classComparisonEvent.comparedClassCode == 0x101
        assert self.classComparisonEvent.targetId == 42
        assert self.classComparisonEvent.eventType == "classComparisonEvent"
        assert self.classComparisonEvent.classType == "ClassComparisonEvent"
        assert self.classComparisonEvent.className == "ClassComparisonEvent"
        assert self.classComparisonEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassComparisonEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.comparedId == 0
        assert defaultEvent.comparedClassUuid == ""
        assert defaultEvent.comparedClassName == ""
        assert defaultEvent.comparedClassId == 0
        assert defaultEvent.comparedClassCode == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classComparisonEvent"
        assert defaultEvent.event == "class comparison event"
        assert defaultEvent.classType == "ClassComparisonEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassComparisonEvent(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ClassComparisonEvent(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            ClassComparisonEvent(comparedClassName=123)
        with self.assertRaises(TypeError):
            ClassComparisonEvent(comparedClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassComparisonEvent(comparedClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classComparisonEvent.to_dict()
        createdEvent = ClassComparisonEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.comparedClassUuid == validDict["comparedClassUuid"]
        assert createdEvent.comparedClassName == validDict["comparedClassName"]
        assert createdEvent.comparedClassId == validDict["comparedClassId"]
        assert createdEvent.comparedClassCode == validDict["comparedClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassComparisonEvent.__init_from_dict__({"comparedId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classComparisonEvent.to_json()
        createdEvent = ClassComparisonEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassComparisonEvent)
        assert createdEvent.comparedId == self.classComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.classComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassComparisonEvent.__init_from_json__(json.dumps({"comparedId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classComparisonEvent.to_bytes()
        createdEvent = ClassComparisonEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassComparisonEvent)
        assert createdEvent.comparedId == self.classComparisonEvent.comparedId
        assert createdEvent.comparedClassUuid == self.classComparisonEvent.comparedClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassComparisonEvent.__init_from_bytes__(json.dumps({"comparedId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_comparedId(self):
        assert self.classComparisonEvent.comparedId == 99

    def test_comparedId_setter(self):
        self.classComparisonEvent.comparedId = 150
        assert self.classComparisonEvent.comparedId == 150

        self.classComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classComparisonEvent.comparedId = 200
        self.classComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classComparisonEvent.comparedId = "invalid"

    def test_comparedClassUuid(self):
        assert self.classComparisonEvent.comparedClassUuid == "test-compared-uuid-5678"

    def test_comparedClassUuid_setter(self):
        self.classComparisonEvent.comparedClassUuid = "new-compared-uuid"
        assert self.classComparisonEvent.comparedClassUuid == "new-compared-uuid"

        self.classComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classComparisonEvent.comparedClassUuid = "blocked"
        self.classComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classComparisonEvent.comparedClassUuid = 123

    def test_comparedClassName(self):
        assert self.classComparisonEvent.comparedClassName == "TestComparedClass"

    def test_comparedClassName_setter(self):
        self.classComparisonEvent.comparedClassName = "NewComparedClass"
        assert self.classComparisonEvent.comparedClassName == "NewComparedClass"

        self.classComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classComparisonEvent.comparedClassName = "blocked"
        self.classComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classComparisonEvent.comparedClassName = 123

    def test_comparedClassId(self):
        assert self.classComparisonEvent.comparedClassId == 11

    def test_comparedClassId_setter(self):
        self.classComparisonEvent.comparedClassId = 22
        assert self.classComparisonEvent.comparedClassId == 22

        self.classComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classComparisonEvent.comparedClassId = 33
        self.classComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classComparisonEvent.comparedClassId = "invalid"

    def test_comparedClassCode(self):
        assert self.classComparisonEvent.comparedClassCode == 0x101

    def test_comparedClassCode_setter(self):
        self.classComparisonEvent.comparedClassCode = 0x202
        assert self.classComparisonEvent.comparedClassCode == 0x202

        self.classComparisonEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classComparisonEvent.comparedClassCode = 0x303
        self.classComparisonEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classComparisonEvent.comparedClassCode = "invalid"


    """check methods"""
    def test_check_compared_conformity(self):
        assert self.classComparisonEvent.check_comparedId_conformity() == True
        assert self.classComparisonEvent.check_comparedClassUuid_conformity() == True
        assert self.classComparisonEvent.check_comparedClassName_conformity() == True
        assert self.classComparisonEvent.check_comparedClassId_conformity() == True
        assert self.classComparisonEvent.check_comparedClassCode_conformity() == True

        with mock.patch.object(self.classComparisonEvent, "_comparedId", new="bad"):
            assert self.classComparisonEvent.check_comparedId_conformity() == False
        with mock.patch.object(self.classComparisonEvent, "_comparedClassUuid", new=123):
            assert self.classComparisonEvent.check_comparedClassUuid_conformity() == False
        with mock.patch.object(self.classComparisonEvent, "_comparedClassName", new=123):
            assert self.classComparisonEvent.check_comparedClassName_conformity() == False
        with mock.patch.object(self.classComparisonEvent, "_comparedClassId", new="bad"):
            assert self.classComparisonEvent.check_comparedClassId_conformity() == False
        with mock.patch.object(self.classComparisonEvent, "_comparedClassCode", new="bad"):
            assert self.classComparisonEvent.check_comparedClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classComparisonEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classComparisonEvent.check_attributes_conformity() == False

        with patch.object(self.classComparisonEvent, 'check_comparedId_conformity', return_value=False):
            assert self.classComparisonEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_compared_from_instance(self):
        comparedObj = MainClass(id=202, className="ComparedSensor", classId=15, classCode=0x150)
        assert self.classComparisonEvent.set_compared_from_instance(comparedObj) == True
        assert self.classComparisonEvent.comparedId == 202
        assert self.classComparisonEvent.comparedClassUuid == comparedObj.uuid
        assert self.classComparisonEvent.comparedClassName == "ComparedSensor"
        assert self.classComparisonEvent.comparedClassId == 15
        assert self.classComparisonEvent.comparedClassCode == 0x150

        assert self.classComparisonEvent.set_compared_from_instance("not_a_mainclass") == False

        self.classComparisonEvent._readOnly = True
        assert self.classComparisonEvent.set_compared_from_instance(comparedObj) == False
        self.classComparisonEvent._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "comparedId": 303,
            "comparedClassUuid": "updated-compared-uuid",
            "comparedClassName": "UpdatedComparedClass",
            "comparedClassId": 25,
            "comparedClassCode": 0x250,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classComparisonEvent.update(updateData) == True
        assert self.classComparisonEvent.id == 99
        assert self.classComparisonEvent.comparedId == 303
        assert self.classComparisonEvent.comparedClassUuid == "updated-compared-uuid"
        assert self.classComparisonEvent.comparedClassName == "UpdatedComparedClass"
        assert self.classComparisonEvent.comparedClassId == 25
        assert self.classComparisonEvent.comparedClassCode == 0x250
        assert self.classComparisonEvent.targetId == 88

        assert self.classComparisonEvent.update(False) == False
        assert self.classComparisonEvent.update({"unknownOnly": 123}) == False

        self.classComparisonEvent._readOnly = True
        assert self.classComparisonEvent.update(updateData) == False
        self.classComparisonEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classComparisonEvent.to_dict()
        assert data["id"] == 1
        assert data["comparedId"] == 99
        assert data["comparedClassUuid"] == "test-compared-uuid-5678"
        assert data["comparedClassName"] == "TestComparedClass"
        assert data["comparedClassId"] == 11
        assert data["comparedClassCode"] == 0x101
        assert "checksum" in data

        dataNoChecksum = self.classComparisonEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classComparisonEvent, 'check_conformity', return_value=False):
            assert self.classComparisonEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classComparisonEvent.to_dict()
        data["comparedId"] = 404
        data["comparedClassUuid"] = "from-dict-compared-uuid"
        data["comparedClassName"] = "FromDictComparedClass"
        data["comparedClassId"] = 44
        data["comparedClassCode"] = 0x440
        assert self.classComparisonEvent.from_dict(data) == True
        assert self.classComparisonEvent.comparedId == 404
        assert self.classComparisonEvent.comparedClassUuid == "from-dict-compared-uuid"
        assert self.classComparisonEvent.comparedClassName == "FromDictComparedClass"
        assert self.classComparisonEvent.comparedClassId == 44
        assert self.classComparisonEvent.comparedClassCode == 0x440

        assert self.classComparisonEvent.from_dict(False) == False
        assert self.classComparisonEvent.from_dict({"bad": "dict"}) == False

        self.classComparisonEvent._readOnly = True
        assert self.classComparisonEvent.from_dict(data) == False
        self.classComparisonEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classComparisonEvent)
        assert "id: 1" in strOutput
        assert "comparedId: 99" in strOutput
        assert "comparedClassUuid: test-compared-uuid-5678" in strOutput
        assert "comparedClassName: TestComparedClass" in strOutput
        assert "comparedClassId: 11" in strOutput
        assert "comparedClassCode: 257" in strOutput

        with patch.object(self.classComparisonEvent, 'check_conformity', return_value=False):
            assert str(self.classComparisonEvent) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassComparisonEvent(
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
            event="class comparison event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassComparisonEvent_identity",
            description="instance of class comparison event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassComparisonEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class comparison event_identity",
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
                ClassComparisonEvent.__init_from_dict__(instance.to_dict()),
                ClassComparisonEvent.__init_from_json__(instance.to_json()),
                ClassComparisonEvent.__init_from_bytes__(instance.to_bytes())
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
