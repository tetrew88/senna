"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classAccessEvents.classAccessEvent import *

class Test_classAccessEvent_u(unittest.TestCase):
    """
        testing class of the ClassAccessEvent

            attribute:
                classAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.classAccessEvent = ClassAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessEvent",
            event="class access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classAccessEvent, ClassAccessEvent)
        assert isinstance(self.classAccessEvent, ClassEvent)
        assert isinstance(self.classAccessEvent, Event)
        assert isinstance(self.classAccessEvent, MainClass)
        assert isinstance(self.classAccessEvent, Exception)

        assert self.classAccessEvent.id == 1
        assert self.classAccessEvent.accessorName == "audit_service"
        assert self.classAccessEvent.accessType == "inspect"
        assert self.classAccessEvent.targetId == 42
        assert self.classAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classAccessEvent.eventType == "classAccessEvent"
        assert self.classAccessEvent.classType == "ClassAccessEvent"
        assert self.classAccessEvent.className == "ClassAccessEvent"
        assert self.classAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classAccessEvent"
        assert defaultEvent.event == "class access event"
        assert defaultEvent.classType == "ClassAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            ClassAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            ClassAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classAccessEvent.to_dict()
        createdEvent = ClassAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classAccessEvent.to_json()
        createdEvent = ClassAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassAccessEvent)
        assert createdEvent.accessorName == self.classAccessEvent.accessorName
        assert createdEvent.accessType == self.classAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classAccessEvent.to_bytes()
        createdEvent = ClassAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassAccessEvent)
        assert createdEvent.accessorName == self.classAccessEvent.accessorName
        assert createdEvent.accessType == self.classAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.classAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.classAccessEvent.accessorName = "monitor_node"
        assert self.classAccessEvent.accessorName == "monitor_node"

        self.classAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classAccessEvent.accessorName = "blocked"
        self.classAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.classAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.classAccessEvent.accessType = "verify"
        assert self.classAccessEvent.accessType == "verify"

        self.classAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classAccessEvent.accessType = "blocked"
        self.classAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.classAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.classAccessEvent, "_accessorName", new=123):
            assert self.classAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.classAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.classAccessEvent, "_accessType", new=123):
            assert self.classAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classAccessEvent.check_attributes_conformity() == False

        with patch.object(self.classAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.classAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classAccessEvent.update(updateData) == True
        assert self.classAccessEvent.id == 99
        assert self.classAccessEvent.accessorName == "security_daemon"
        assert self.classAccessEvent.accessType == "verify"
        assert self.classAccessEvent.targetId == 88

        assert self.classAccessEvent.update(False) == False
        assert self.classAccessEvent.update({"unknownOnly": 123}) == False

        self.classAccessEvent._readOnly = True
        assert self.classAccessEvent.update(updateData) == False
        self.classAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classAccessEvent, 'check_conformity', return_value=False):
            assert self.classAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.classAccessEvent.from_dict(data) == True
        assert self.classAccessEvent.accessorName == "cli_inspector"
        assert self.classAccessEvent.accessType == "read"

        assert self.classAccessEvent.from_dict(False) == False
        assert self.classAccessEvent.from_dict({"bad": "dict"}) == False

        self.classAccessEvent._readOnly = True
        assert self.classAccessEvent.from_dict(data) == False
        self.classAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classAccessEvent, 'check_conformity', return_value=False):
            assert str(self.classAccessEvent) == "class not conform"