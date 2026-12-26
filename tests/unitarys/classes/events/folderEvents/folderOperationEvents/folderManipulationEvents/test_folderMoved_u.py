"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderMoved import *

class Test_folderMoved_u(unittest.TestCase):
    """
        testing class of the FolderMoved

            attribute:
                folderMoved: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderMoved = FolderMoved(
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
            event="folder moved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderMoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderMoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderMovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderMoved, FolderMoved)
        assert isinstance(self.folderMoved, FolderManipulationEvent)
        assert isinstance(self.folderMoved, FolderOperationEvent)
        assert isinstance(self.folderMoved, FolderEvent)
        assert isinstance(self.folderMoved, ClassEvent)
        assert isinstance(self.folderMoved, Event)
        assert isinstance(self.folderMoved, MainClass)
        assert isinstance(self.folderMoved, Exception)

        assert self.folderMoved.id == 1
        assert self.folderMoved.targetFolderPath == "data/reports"
        assert self.folderMoved.folderAction == "move"
        assert self.folderMoved.destinationPath == "data/archive/reports"
        assert self.folderMoved.targetFolderSize == 100
        assert self.folderMoved.targetFolderName == "reports"
        assert self.folderMoved.targetFolderFileCount == 12
        assert self.folderMoved.targetId == 42
        assert self.folderMoved.targetClassUuid == "test-target-uuid-1234"
        assert self.folderMoved.eventType == "folderManipulationEvent"
        assert self.folderMoved.event == "folder moved"
        assert self.folderMoved.classType == "FolderMoved"
        assert self.folderMoved.className == "FolderMoved"
        assert self.folderMoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderMoved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFolderPath == ""
        assert defaultEvt.folderAction == "move"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderManipulationEvent"
        assert defaultEvt.event == "folder moved"
        assert defaultEvt.classType == "FolderMoved"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderMoved):
            raise defaultEvt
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
            FolderMoved(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderMoved(folderAction=123)
        with self.assertRaises(TypeError):
            FolderMoved(destinationPath=123)
        with self.assertRaises(TypeError):
            FolderMoved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderMoved.to_dict()
        createdEvent = FolderMoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderMoved)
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
            FolderMoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderMoved.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderMoved.to_json()
        createdEvent = FolderMoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderMoved)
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
            FolderMoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderMoved.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderMoved.to_bytes()
        createdEvent = FolderMoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderMoved)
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
            FolderMoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderMoved.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderMoved.set_target_from_folder, self.folderMoved.set_target_from_instance):
            self.folderMoved.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderMoved.targetId == 55
            assert self.folderMoved.targetClassUuid == sourceFolder.uuid
            assert self.folderMoved.targetClassName == "CustomFolder"
            assert self.folderMoved.targetClassId == 12
            assert self.folderMoved.targetClassCode == 0x120
            assert self.folderMoved.targetFolderSize == sourceFolder.folderSize
            assert self.folderMoved.targetFolderPath == sourceFolder.folderPath
            assert self.folderMoved.targetFolderName == sourceFolder.folderName
            assert self.folderMoved.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderMoved.lock()
        assert self.folderMoved.set_target_from_folder(sourceFolder) == False
        assert self.folderMoved.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderMoved.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderMoved.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderMoved.targetFolderSize == 88
        assert self.folderMoved.targetFolderPath == "data/updated"
        assert self.folderMoved.targetFolderName == "updated"
        assert self.folderMoved.targetFolderFileCount == 8
        assert self.folderMoved.targetId == 43
        assert self.folderMoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderMoved(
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
            event="folder moved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderMoved_identity",
            description="instance of folder moved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderMoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder moved event_identity",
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
                FolderMoved.__init_from_dict__(instance.to_dict()),
                FolderMoved.__init_from_json__(instance.to_json()),
                FolderMoved.__init_from_bytes__(instance.to_bytes())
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
