"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderManipulationEvent import *

class Test_folderManipulationEvent_u(unittest.TestCase):
    """
        testing class of the FolderManipulationEvent

            attribute:
                folderManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderManipulationEvent = FolderManipulationEvent(
            id=1,
            targetFolderPath="data/reports",
            folderAction="move",
            destinationPath="data/archive/reports",
            targetFolderSize=100,
            targetFolderName="reports",
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderManipulationEvent",
            event="folder manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderManipulationEvent, FolderManipulationEvent)
        assert isinstance(self.folderManipulationEvent, FolderOperationEvent)
        assert isinstance(self.folderManipulationEvent, FolderEvent)
        assert isinstance(self.folderManipulationEvent, ClassEvent)
        assert isinstance(self.folderManipulationEvent, Event)
        assert isinstance(self.folderManipulationEvent, MainClass)
        assert isinstance(self.folderManipulationEvent, Exception)

        assert self.folderManipulationEvent.id == 1
        assert self.folderManipulationEvent.targetFolderPath == "data/reports"
        assert self.folderManipulationEvent.folderAction == "move"
        assert self.folderManipulationEvent.destinationPath == "data/archive/reports"
        assert self.folderManipulationEvent.targetFolderSize == 100
        assert self.folderManipulationEvent.targetFolderName == "reports"
        assert self.folderManipulationEvent.targetFolderFileCount == 12
        assert self.folderManipulationEvent.targetId == 42
        assert self.folderManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderManipulationEvent.eventType == "folderManipulationEvent"
        assert self.folderManipulationEvent.event == "folder manipulation event"
        assert self.folderManipulationEvent.classType == "FolderManipulationEvent"
        assert self.folderManipulationEvent.className == "FolderManipulationEvent"
        assert self.folderManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFolderPath == ""
        assert defaultEvt.folderAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderManipulationEvent"
        assert defaultEvt.event == "folder manipulation event"
        assert defaultEvt.classType == "FolderManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FolderOperationEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderManipulationEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderManipulationEvent(folderAction=123)
        with self.assertRaises(TypeError):
            FolderManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            FolderManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderManipulationEvent.to_dict()
        createdEvent = FolderManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderManipulationEvent)
        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "move"
        assert createdEvent.destinationPath == "data/archive/reports"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderManipulationEvent.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderManipulationEvent.to_json()
        createdEvent = FolderManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderManipulationEvent)
        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "move"
        assert createdEvent.destinationPath == "data/archive/reports"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderManipulationEvent.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderManipulationEvent.to_bytes()
        createdEvent = FolderManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderManipulationEvent)
        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "move"
        assert createdEvent.destinationPath == "data/archive/reports"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderManipulationEvent.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.folderManipulationEvent.destinationPath == "data/archive/reports"

    def test_destinationPath_setter(self):
        self.folderManipulationEvent.destinationPath = "updated"
        assert self.folderManipulationEvent.destinationPath == "updated"

        self.folderManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderManipulationEvent.destinationPath = "blocked"
        self.folderManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.folderManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.folderManipulationEvent, "_destinationPath", new=123):
            assert self.folderManipulationEvent.check_destinationPath_conformity() == False
            assert self.folderManipulationEvent.check_attributes_conformity() == False
            assert self.folderManipulationEvent.to_dict() == {}
            assert str(self.folderManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.folderManipulationEvent.check_attributes_conformity() == True

        with patch.object(FolderOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderManipulationEvent.update(updateData) == True
        assert self.folderManipulationEvent.id == 99
        assert self.folderManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.folderManipulationEvent.targetId == 88

        assert self.folderManipulationEvent.update(False) == False
        assert self.folderManipulationEvent.update({"unknownOnly": 123}) == False

        self.folderManipulationEvent._readOnly = True
        assert self.folderManipulationEvent.update(updateData) == False
        self.folderManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/reports"
        assert "checksum" in data
        assert "checksum" not in self.folderManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.folderManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.folderManipulationEvent.from_dict(data) == True
        assert self.folderManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.folderManipulationEvent.from_dict(False) == False
        assert self.folderManipulationEvent.from_dict({"bad": "dict"}) == False

        self.folderManipulationEvent._readOnly = True
        assert self.folderManipulationEvent.from_dict(data) == False
        self.folderManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/reports" in strOutput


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

        for setTarget in (self.folderManipulationEvent.set_target_from_folder, self.folderManipulationEvent.set_target_from_instance):
            self.folderManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderManipulationEvent.targetId == 55
            assert self.folderManipulationEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderManipulationEvent.targetClassName == "CustomFolder"
            assert self.folderManipulationEvent.targetClassId == 12
            assert self.folderManipulationEvent.targetClassCode == 0x120
            assert self.folderManipulationEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderManipulationEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderManipulationEvent.targetFolderName == sourceFolder.folderName
            assert self.folderManipulationEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderManipulationEvent.lock()
        assert self.folderManipulationEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderManipulationEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderManipulationEvent.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderManipulationEvent.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderManipulationEvent.targetFolderSize == 88
        assert self.folderManipulationEvent.targetFolderPath == "data/updated"
        assert self.folderManipulationEvent.targetFolderName == "updated"
        assert self.folderManipulationEvent.targetFolderFileCount == 8
        assert self.folderManipulationEvent.targetId == 43
        assert self.folderManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderManipulationEvent(
            targetFolderPath="_identity",
            folderAction="_identity",
            destinationPath="_identity",
            targetFolderSize=1,
            targetFolderName="_identity",
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderManipulationEvent_identity",
            event="folder manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderManipulationEvent_identity",
            description="instance of folder manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder manipulation event_identity",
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
                FolderManipulationEvent.__init_from_dict__(instance.to_dict()),
                FolderManipulationEvent.__init_from_json__(instance.to_json()),
                FolderManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
