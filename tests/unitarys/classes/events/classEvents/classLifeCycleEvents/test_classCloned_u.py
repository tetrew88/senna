"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classCloned import *

class Test_classCloned_u(unittest.TestCase):
    """
        testing class of the ClassCloned

            attribute:
                classCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
        self.classCloned = ClassCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classCloned, ClassCloned)
        assert isinstance(self.classCloned, ClassLifeCycleEvent)
        assert isinstance(self.classCloned, ClassEvent)
        assert isinstance(self.classCloned, Event)
        assert isinstance(self.classCloned, MainClass)
        assert isinstance(self.classCloned, Exception)

        assert self.classCloned.id == 1
        assert self.classCloned.cloneId == 99
        assert self.classCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.classCloned.targetId == 42
        assert self.classCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.classCloned.targetClassName == "TestTargetClass"
        assert self.classCloned.targetClassId == 10
        assert self.classCloned.targetClassCode == 0x100
        assert self.classCloned.eventType == "classLifeCycleEvent"
        assert self.classCloned.event == "class cloned"
        assert self.classCloned.classType == "ClassCloned"
        assert self.classCloned.className == "ClassCloned"
        assert self.classCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassCloned = ClassCloned(readOnly=False)
        assert defaultClassCloned.id == 0
        assert defaultClassCloned.cloneId == 0
        assert defaultClassCloned.cloneUuid == ""
        assert defaultClassCloned.targetId == 0
        assert defaultClassCloned.targetClassUuid == ""
        assert defaultClassCloned.eventType == "classLifeCycleEvent"
        assert defaultClassCloned.event == "class cloned"
        assert defaultClassCloned.classType == "ClassCloned"
        assert defaultClassCloned.className == "ClassCloned"
        assert defaultClassCloned.isConform == True

        with self.assertRaises(ClassCloned):
            raise defaultClassCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultClassCloned
        with self.assertRaises(ClassEvent):
            raise defaultClassCloned
        with self.assertRaises(Event):
            raise defaultClassCloned

        with self.assertRaises(TypeError):
            ClassCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            ClassCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            ClassCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classCloned.to_dict()
        createdEvent = ClassCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassCloned)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "classLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classCloned.to_json()
        createdEvent = ClassCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassCloned)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classCloned.id
        assert createdEvent.cloneId == self.classCloned.cloneId
        assert createdEvent.cloneUuid == self.classCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classCloned.to_bytes()
        createdEvent = ClassCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassCloned)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classCloned.id
        assert createdEvent.cloneId == self.classCloned.cloneId
        assert createdEvent.cloneUuid == self.classCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.classCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.classCloned.cloneId = 150
        assert self.classCloned.cloneId == 150

        self.classCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.classCloned.cloneId = 200
        self.classCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.classCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.classCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.classCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.classCloned.cloneUuid == "new-clone-uuid-9999"

        self.classCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.classCloned.cloneUuid = "blocked"
        self.classCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.classCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.classCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.classCloned, "_cloneId", new="bad"):
            assert self.classCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.classCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.classCloned, "_cloneUuid", new=123):
            assert self.classCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classCloned.check_attributes_conformity() == True

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.classCloned.check_attributes_conformity() == False

        with patch.object(self.classCloned, 'check_cloneId_conformity', return_value=False):
            assert self.classCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = MainClass(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.classCloned.set_clone_from_instance(clonedObj) == True
        assert self.classCloned.cloneId == 202
        assert self.classCloned.cloneUuid == clonedObj.uuid

        assert self.classCloned.set_clone_from_instance("not_a_mainclass") == False

        self.classCloned._readOnly = True
        assert self.classCloned.set_clone_from_instance(clonedObj) == False
        self.classCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classCloned.update(updateData) == True
        assert self.classCloned.id == 99
        assert self.classCloned.cloneId == 303
        assert self.classCloned.cloneUuid == "updated-clone-uuid"
        assert self.classCloned.targetId == 88

        assert self.classCloned.update(False) == False
        assert self.classCloned.update({"unknownOnly": 123}) == False

        self.classCloned._readOnly = True
        assert self.classCloned.update(updateData) == False
        self.classCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.classCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classCloned, 'check_conformity', return_value=False):
            assert self.classCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.classCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.classCloned.from_dict(data) == True
        assert self.classCloned.cloneId == 404
        assert self.classCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.classCloned.from_dict(False) == False
        assert self.classCloned.from_dict({"bad": "dict"}) == False

        self.classCloned._readOnly = True
        assert self.classCloned.from_dict(data) == False
        self.classCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classCloned, 'check_conformity', return_value=False):
            assert str(self.classCloned) == "class not conform"