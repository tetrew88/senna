"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classEvent import *

class Test_classEvent_u(unittest.TestCase):
    """
        testing class of the ClassEvent

            attribute:
                classEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetId
                    targetClassUuid
                    targetClassName
                    targetClassId
                    targetClassCode

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetId_conformity
                        check_targetClassUuid_conformity
                        check_targetClassName_conformity
                        check_targetClassId_conformity
                        check_targetClassCode_conformity
                        check_attributes_conformity

                    set methods:
                        set_target_from_instance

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
        self.classEvent = ClassEvent(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classEvent",
            event="class event message",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classEvent, ClassEvent)
        assert isinstance(self.classEvent, Event)
        assert isinstance(self.classEvent, MainClass)
        assert isinstance(self.classEvent, Exception)

        assert self.classEvent.id == 1
        assert self.classEvent.targetId == 42
        assert self.classEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classEvent.targetClassName == "TestTargetClass"
        assert self.classEvent.targetClassId == 10
        assert self.classEvent.targetClassCode == 0x100
        assert self.classEvent.eventType == "classEvent"
        assert self.classEvent.classType == "ClassEvent"
        assert self.classEvent.className == "ClassEvent"
        assert self.classEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassEvent = ClassEvent(readOnly=False)
        assert defaultClassEvent.id == 0
        assert defaultClassEvent.targetId == 0
        assert defaultClassEvent.targetClassUuid == ""
        assert defaultClassEvent.targetClassName == ""
        assert defaultClassEvent.targetClassId == 0
        assert defaultClassEvent.targetClassCode == 0
        assert defaultClassEvent.eventType == "classEvent"
        assert defaultClassEvent.event == "class event"
        assert defaultClassEvent.classType == "ClassEvent"
        assert defaultClassEvent.className == "ClassEvent"
        assert defaultClassEvent.isConform == True

        with self.assertRaises(ClassEvent):
            raise defaultClassEvent

        with self.assertRaises(Event):
            raise defaultClassEvent

        with self.assertRaises(TypeError):
            ClassEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassEvent(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassEvent(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassEvent(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassEvent(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classEvent.to_dict()
        createdEvent = ClassEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classEvent.to_json()
        createdEvent = ClassEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classEvent.id
        assert createdEvent.targetId == self.classEvent.targetId
        assert createdEvent.targetClassUuid == self.classEvent.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classEvent.to_bytes()
        createdEvent = ClassEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classEvent.id
        assert createdEvent.targetId == self.classEvent.targetId
        assert createdEvent.targetClassUuid == self.classEvent.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetId(self):
        assert self.classEvent.targetId == 42

    def test_targetId_setter(self):
        self.classEvent.targetId = 99
        assert self.classEvent.targetId == 99

        self.classEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classEvent.targetId = 100
        self.classEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classEvent.targetId = "invalid"

    def test_targetClassUuid(self):
        assert self.classEvent.targetClassUuid == "test-target-uuid-1234"

    def test_targetClassUuid_setter(self):
        self.classEvent.targetClassUuid = "updated-uuid-5678"
        assert self.classEvent.targetClassUuid == "updated-uuid-5678"

        self.classEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classEvent.targetClassUuid = "blocked"
        self.classEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classEvent.targetClassUuid = 123

    def test_targetClassName(self):
        assert self.classEvent.targetClassName == "TestTargetClass"

    def test_targetClassName_setter(self):
        self.classEvent.targetClassName = "UpdatedTargetClass"
        assert self.classEvent.targetClassName == "UpdatedTargetClass"

        self.classEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classEvent.targetClassName = "blocked"
        self.classEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classEvent.targetClassName = 123


    def test_targetClassId(self):
        assert self.classEvent.targetClassId == 10

    def test_targetClassId_setter(self):
        self.classEvent.targetClassId = 20
        assert self.classEvent.targetClassId == 20

        self.classEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classEvent.targetClassId = 30
        self.classEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classEvent.targetClassId = "invalid"

    def test_targetClassCode(self):
        assert self.classEvent.targetClassCode == 0x100

    def test_targetClassCode_setter(self):
        self.classEvent.targetClassCode = 0x200
        assert self.classEvent.targetClassCode == 0x200

        self.classEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classEvent.targetClassCode = 0x300
        self.classEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classEvent.targetClassCode = "invalid"


    ###methods###
    """check methods"""
    def test_check_targetId_conformity(self):
        assert self.classEvent.check_targetId_conformity() == True
        with mock.patch.object(self.classEvent, "_targetId", new="bad"):
            assert self.classEvent.check_targetId_conformity() == False

    def test_check_targetClassUuid_conformity(self):
        assert self.classEvent.check_targetClassUuid_conformity() == True
        with mock.patch.object(self.classEvent, "_targetClassUuid", new=123):
            assert self.classEvent.check_targetClassUuid_conformity() == False

    def test_check_targetClassName_conformity(self):
        assert self.classEvent.check_targetClassName_conformity() == True
        with mock.patch.object(self.classEvent, "_targetClassName", new=123):
            assert self.classEvent.check_targetClassName_conformity() == False

    def test_check_targetClassId_conformity(self):
        assert self.classEvent.check_targetClassId_conformity() == True
        with mock.patch.object(self.classEvent, "_targetClassId", new="bad"):
            assert self.classEvent.check_targetClassId_conformity() == False

    def test_check_targetClassCode_conformity(self):
        assert self.classEvent.check_targetClassCode_conformity() == True
        with mock.patch.object(self.classEvent, "_targetClassCode", new="bad"):
            assert self.classEvent.check_targetClassCode_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classEvent.check_attributes_conformity() == True

        with patch.object(Event, 'check_attributes_conformity', return_value=False):
            assert self.classEvent.check_attributes_conformity() == False

        with patch.object(self.classEvent, 'check_targetId_conformity', return_value=False):
            assert self.classEvent.check_attributes_conformity() == False

    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = MainClass(
            id=77,
            className="SensorDevice",
            classId=12,
            classCode=0x120
        )

        assert self.classEvent.set_target_from_instance(targetObj) == True
        assert self.classEvent.targetId == 77
        assert self.classEvent.targetClassUuid == targetObj.uuid
        assert self.classEvent.targetClassName == "SensorDevice"
        assert self.classEvent.targetClassId == 12
        assert self.classEvent.targetClassCode == 0x120

        assert self.classEvent.set_target_from_instance("not_a_mainclass") == False

        with patch.object(targetObj, 'check_conformity', return_value=False):
            assert self.classEvent.set_target_from_instance(targetObj) == False

        self.classEvent._readOnly = True
        assert self.classEvent.set_target_from_instance(targetObj) == False
        self.classEvent._readOnly = False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetId": 88,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTargetClass",
            "targetClassId": 33,
            "targetClassCode": 0x330,
            "unknownKey": "ignored"
        }

        assert self.classEvent.update(updateData) == True
        assert self.classEvent.id == 99
        assert self.classEvent.targetId == 88
        assert self.classEvent.targetClassUuid == "new-target-uuid"
        assert self.classEvent.targetClassName == "NewTargetClass"
        assert self.classEvent.targetClassId == 33
        assert self.classEvent.targetClassCode == 0x330

        assert self.classEvent.update(False) == False
        assert self.classEvent.update({"unknownOnly": 123}) == False

        self.classEvent._readOnly = True
        assert self.classEvent.update(updateData) == False
        self.classEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classEvent.to_dict()
        assert data["id"] == 1
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTargetClass"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 0x100
        assert "checksum" in data

        dataNoChecksum = self.classEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classEvent, 'check_conformity', return_value=False):
            assert self.classEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classEvent.to_dict()
        data["targetId"] = 55
        data["targetClassName"] = "FromDictTarget"
        assert self.classEvent.from_dict(data) == True
        assert self.classEvent.targetId == 55
        assert self.classEvent.targetClassName == "FromDictTarget"

        assert self.classEvent.from_dict(False) == False
        assert self.classEvent.from_dict({"bad": "dict"}) == False

        self.classEvent._readOnly = True
        assert self.classEvent.from_dict(data) == False
        self.classEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classEvent)
        assert "id: 1" in strOutput
        assert "targetId: 42" in strOutput
        assert "targetClassUuid: test-target-uuid-1234" in strOutput
        assert "targetClassName: TestTargetClass" in strOutput

        with patch.object(self.classEvent, 'check_conformity', return_value=False):
            assert str(self.classEvent) == "class not conform"
