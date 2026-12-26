"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderOperationEvents.folderManipulationEvents.folderDeleted import *

class Test_folderDeleted_u(unittest.TestCase):
    """
        testing class of the FolderDeleted

            attribute:
                folderDeleted: class to test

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
        self.folderDeleted = FolderDeleted(
            id=1,
            targetFolderPath="data/reports",
            folderAction="delete",
            destinationPath="",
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
            event="folder deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderDeleted, FolderDeleted)
        assert isinstance(self.folderDeleted, FolderManipulationEvent)
        assert isinstance(self.folderDeleted, FolderOperationEvent)
        assert isinstance(self.folderDeleted, FolderEvent)
        assert isinstance(self.folderDeleted, ClassEvent)
        assert isinstance(self.folderDeleted, Event)
        assert isinstance(self.folderDeleted, MainClass)
        assert isinstance(self.folderDeleted, Exception)

        assert self.folderDeleted.id == 1
        assert self.folderDeleted.targetFolderPath == "data/reports"
        assert self.folderDeleted.folderAction == "delete"
        assert self.folderDeleted.destinationPath == ""
        assert self.folderDeleted.targetFolderSize == 100
        assert self.folderDeleted.targetFolderName == "reports"
        assert self.folderDeleted.targetFolderFileCount == 12
        assert self.folderDeleted.targetId == 42
        assert self.folderDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.folderDeleted.eventType == "folderManipulationEvent"
        assert self.folderDeleted.event == "folder deleted"
        assert self.folderDeleted.classType == "FolderDeleted"
        assert self.folderDeleted.className == "FolderDeleted"
        assert self.folderDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFolderPath == ""
        assert defaultEvt.folderAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderManipulationEvent"
        assert defaultEvt.event == "folder deleted"
        assert defaultEvt.classType == "FolderDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderDeleted):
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
            FolderDeleted(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderDeleted(folderAction=123)
        with self.assertRaises(TypeError):
            FolderDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            FolderDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderDeleted.to_dict()
        createdEvent = FolderDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderDeleted)
        assert isinstance(createdEvent, FolderManipulationEvent)
        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderDeleted.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderDeleted.to_json()
        createdEvent = FolderDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderDeleted)
        assert isinstance(createdEvent, FolderManipulationEvent)
        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderDeleted.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderDeleted.to_bytes()
        createdEvent = FolderDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderDeleted)
        assert isinstance(createdEvent, FolderManipulationEvent)
        assert isinstance(createdEvent, FolderOperationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFolderPath == "data/reports"
        assert createdEvent.folderAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderDeleted.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderDeleted.set_target_from_folder, self.folderDeleted.set_target_from_instance):
            self.folderDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderDeleted.targetId == 55
            assert self.folderDeleted.targetClassUuid == sourceFolder.uuid
            assert self.folderDeleted.targetClassName == "CustomFolder"
            assert self.folderDeleted.targetClassId == 12
            assert self.folderDeleted.targetClassCode == 0x120
            assert self.folderDeleted.targetFolderSize == sourceFolder.folderSize
            assert self.folderDeleted.targetFolderPath == sourceFolder.folderPath
            assert self.folderDeleted.targetFolderName == sourceFolder.folderName
            assert self.folderDeleted.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderDeleted.lock()
        assert self.folderDeleted.set_target_from_folder(sourceFolder) == False
        assert self.folderDeleted.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderDeleted.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderDeleted.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderDeleted.targetFolderSize == 88
        assert self.folderDeleted.targetFolderPath == "data/updated"
        assert self.folderDeleted.targetFolderName == "updated"
        assert self.folderDeleted.targetFolderFileCount == 8
        assert self.folderDeleted.targetId == 43
        assert self.folderDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDeleted(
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
            event="folder deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDeleted_identity",
            description="instance of folder deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder deleted event_identity",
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
                FolderDeleted.__init_from_dict__(instance.to_dict()),
                FolderDeleted.__init_from_json__(instance.to_json()),
                FolderDeleted.__init_from_bytes__(instance.to_bytes())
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
