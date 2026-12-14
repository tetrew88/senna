"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classStorageEvent import *

class Test_classStorageEvent_u(unittest.TestCase):
    """
        testing class of the ClassStorageEvent

            attribute:
                classStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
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
        self.classStorageEvent = ClassStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classStorageEvent, ClassStorageEvent)
        assert isinstance(self.classStorageEvent, ClassEvent)
        assert isinstance(self.classStorageEvent, Event)
        assert isinstance(self.classStorageEvent, MainClass)
        assert isinstance(self.classStorageEvent, Exception)

        assert self.classStorageEvent.id == 1
        assert self.classStorageEvent.storageName == "memory_registry"
        assert self.classStorageEvent.storageAction == "register"
        assert self.classStorageEvent.targetId == 42
        assert self.classStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classStorageEvent.eventType == "classStorageEvent"
        assert self.classStorageEvent.classType == "ClassStorageEvent"
        assert self.classStorageEvent.className == "ClassStorageEvent"
        assert self.classStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classStorageEvent"
        assert defaultEvent.event == "class storage event"
        assert defaultEvent.classType == "ClassStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            ClassStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            ClassStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classStorageEvent.to_dict()
        createdEvent = ClassStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classStorageEvent.to_json()
        createdEvent = ClassStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == self.classStorageEvent.storageName
        assert createdEvent.storageAction == self.classStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classStorageEvent.to_bytes()
        createdEvent = ClassStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == self.classStorageEvent.storageName
        assert createdEvent.storageAction == self.classStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.classStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.classStorageEvent.storageName = "sqlite_db"
        assert self.classStorageEvent.storageName == "sqlite_db"

        self.classStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStorageEvent.storageName = "blocked"
        self.classStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.classStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.classStorageEvent.storageAction = "save"
        assert self.classStorageEvent.storageAction == "save"

        self.classStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStorageEvent.storageAction = "blocked"
        self.classStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.classStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.classStorageEvent, "_storageName", new=123):
            assert self.classStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.classStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.classStorageEvent, "_storageAction", new=123):
            assert self.classStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classStorageEvent.check_attributes_conformity() == False

        with patch.object(self.classStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.classStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classStorageEvent.update(updateData) == True
        assert self.classStorageEvent.id == 99
        assert self.classStorageEvent.storageName == "redis_cache"
        assert self.classStorageEvent.storageAction == "load"
        assert self.classStorageEvent.targetId == 88

        assert self.classStorageEvent.update(False) == False
        assert self.classStorageEvent.update({"unknownOnly": 123}) == False

        self.classStorageEvent._readOnly = True
        assert self.classStorageEvent.update(updateData) == False
        self.classStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classStorageEvent, 'check_conformity', return_value=False):
            assert self.classStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.classStorageEvent.from_dict(data) == True
        assert self.classStorageEvent.storageName == "file_store"
        assert self.classStorageEvent.storageAction == "save"

        assert self.classStorageEvent.from_dict(False) == False
        assert self.classStorageEvent.from_dict({"bad": "dict"}) == False

        self.classStorageEvent._readOnly = True
        assert self.classStorageEvent.from_dict(data) == False
        self.classStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classStorageEvent, 'check_conformity', return_value=False):
            assert str(self.classStorageEvent) == "class not conform"