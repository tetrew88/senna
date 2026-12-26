"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderStateEvent import *

class Test_folderStateEvent_u(unittest.TestCase):
    """
        testing class of the FolderStateEvent

            attribute:
                folderStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderStateEvent = FolderStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderStateEvent",
            event="folder state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderStateEvent, FolderStateEvent)
        assert isinstance(self.folderStateEvent, ClassStateEvent)
        assert isinstance(self.folderStateEvent, FolderEvent)
        assert isinstance(self.folderStateEvent, ClassEvent)
        assert isinstance(self.folderStateEvent, Event)
        assert isinstance(self.folderStateEvent, MainClass)
        assert isinstance(self.folderStateEvent, Exception)

        assert self.folderStateEvent.id == 1
        assert self.folderStateEvent.stateName == "isActive"
        assert self.folderStateEvent.oldState == "False"
        assert self.folderStateEvent.newState == "True"
        assert self.folderStateEvent.targetFolderPath == "data/reports"
        assert self.folderStateEvent.targetFolderName == "reports"
        assert self.folderStateEvent.targetFolderSize == 100
        assert self.folderStateEvent.targetFolderFileCount == 12
        assert self.folderStateEvent.targetId == 42
        assert self.folderStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderStateEvent.eventType == "folderStateEvent"
        assert self.folderStateEvent.classType == "FolderStateEvent"
        assert self.folderStateEvent.className == "FolderStateEvent"
        assert self.folderStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "folderStateEvent"
        assert defaultEvent.event == "folder state event"
        assert defaultEvent.classType == "FolderStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            FolderStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            FolderStateEvent(newState=123)
        with self.assertRaises(TypeError):
            FolderStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderStateEvent.to_dict()
        createdEvent = FolderStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderStateEvent.to_json()
        createdEvent = FolderStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.stateName == self.folderStateEvent.stateName
        assert createdEvent.oldState == self.folderStateEvent.oldState
        assert createdEvent.newState == self.folderStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderStateEvent.to_bytes()
        createdEvent = FolderStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.stateName == self.folderStateEvent.stateName
        assert createdEvent.oldState == self.folderStateEvent.oldState
        assert createdEvent.newState == self.folderStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.folderStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.folderStateEvent.stateName = "readOnly"
        assert self.folderStateEvent.stateName == "readOnly"

        self.folderStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderStateEvent.stateName = "blocked"
        self.folderStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderStateEvent.stateName = 123

    def test_oldState(self):
        assert self.folderStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.folderStateEvent.oldState = "1"
        assert self.folderStateEvent.oldState == "1"

        self.folderStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderStateEvent.oldState = "blocked"
        self.folderStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderStateEvent.oldState = 123

    def test_newState(self):
        assert self.folderStateEvent.newState == "True"

    def test_newState_setter(self):
        self.folderStateEvent.newState = "3"
        assert self.folderStateEvent.newState == "3"

        self.folderStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderStateEvent.newState = "blocked"
        self.folderStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.folderStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.folderStateEvent, "_stateName", new=123):
            assert self.folderStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.folderStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.folderStateEvent, "_oldState", new=123):
            assert self.folderStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.folderStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.folderStateEvent, "_newState", new=123):
            assert self.folderStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderStateEvent.check_attributes_conformity() == False

        with patch.object(self.folderStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.folderStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderStateEvent.update(updateData) == True
        assert self.folderStateEvent.id == 99
        assert self.folderStateEvent.stateName == "classLevel"
        assert self.folderStateEvent.oldState == "1"
        assert self.folderStateEvent.newState == "3"
        assert self.folderStateEvent.targetId == 88

        assert self.folderStateEvent.update(False) == False
        assert self.folderStateEvent.update({"unknownOnly": 123}) == False

        self.folderStateEvent._readOnly = True
        assert self.folderStateEvent.update(updateData) == False
        self.folderStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.folderStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderStateEvent, 'check_conformity', return_value=False):
            assert self.folderStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.folderStateEvent.from_dict(data) == True
        assert self.folderStateEvent.stateName == "priority"
        assert self.folderStateEvent.oldState == "0"
        assert self.folderStateEvent.newState == "2"

        assert self.folderStateEvent.from_dict(False) == False
        assert self.folderStateEvent.from_dict({"bad": "dict"}) == False

        self.folderStateEvent._readOnly = True
        assert self.folderStateEvent.from_dict(data) == False
        self.folderStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderStateEvent, 'check_conformity', return_value=False):
            assert str(self.folderStateEvent) == "class not conform"


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.folderStateEvent.set_target_from_folder, self.folderStateEvent.set_target_from_instance):
            self.folderStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderStateEvent.targetId == 55
            assert self.folderStateEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderStateEvent.targetClassName == "CustomFolder"
            assert self.folderStateEvent.targetClassId == 12
            assert self.folderStateEvent.targetClassCode == 0x120
            assert self.folderStateEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderStateEvent.targetFolderName == sourceFolder.folderName
            assert self.folderStateEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderStateEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderStateEvent.targetId == 55
            assert self.folderStateEvent.targetFolderSize == sourceFolder.folderSize

        self.folderStateEvent.lock()
        assert self.folderStateEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderStateEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderStateEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderStateEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderStateEvent.targetFolderPath == "data/updated"
        assert self.folderStateEvent.targetFolderName == "updated"
        assert self.folderStateEvent.targetFolderSize == 88
        assert self.folderStateEvent.targetFolderFileCount == 8
        assert self.folderStateEvent.targetId == 43
        assert self.folderStateEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderStateEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderStateEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderStateEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderStateEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderStateEvent, attrName, new=badValue):
                assert self.folderStateEvent.check_attributes_conformity() == False
                assert self.folderStateEvent.to_dict() == {}
                assert str(self.folderStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderStateEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderStateEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderStateEvent_identity",
            event="folder state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderStateEvent_identity",
            description="instance of folder state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder state event_identity",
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
                FolderStateEvent.__init_from_dict__(instance.to_dict()),
                FolderStateEvent.__init_from_json__(instance.to_json()),
                FolderStateEvent.__init_from_bytes__(instance.to_bytes())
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
