"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagRemoved import *

class Test_folderTagRemoved_u(unittest.TestCase):
    """
        testing class of the FolderTagRemoved

            attribute:
                folderTagRemoved: class to test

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
        self.folderTagRemoved = FolderTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="folderTagRemoved",
            event="folder tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTagRemoved, FolderTagRemoved)
        assert isinstance(self.folderTagRemoved, FolderTagsEvent)
        assert isinstance(self.folderTagRemoved, ClassTagsEvent)
        assert isinstance(self.folderTagRemoved, FolderEvent)
        assert isinstance(self.folderTagRemoved, ClassEvent)
        assert isinstance(self.folderTagRemoved, Event)
        assert isinstance(self.folderTagRemoved, MainClass)
        assert isinstance(self.folderTagRemoved, Exception)

        assert self.folderTagRemoved.id == 1
        assert self.folderTagRemoved.targetTag == "deprecated_tag"
        assert self.folderTagRemoved.tagAction == "removed"
        assert self.folderTagRemoved.targetFolderPath == "data/reports"
        assert self.folderTagRemoved.targetFolderName == "reports"
        assert self.folderTagRemoved.targetFolderSize == 100
        assert self.folderTagRemoved.targetFolderFileCount == 12
        assert self.folderTagRemoved.targetId == 42
        assert self.folderTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.folderTagRemoved.targetClassName == "TestTargetFolder"
        assert self.folderTagRemoved.targetClassId == 10
        assert self.folderTagRemoved.targetClassCode == 0x100
        assert self.folderTagRemoved.eventType == "folderTagRemoved"
        assert self.folderTagRemoved.event == "folder tag removed"
        assert self.folderTagRemoved.classType == "FolderTagRemoved"
        assert self.folderTagRemoved.className == "FolderTagRemoved"
        assert self.folderTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderTagRemoved = FolderTagRemoved(readOnly=False)
        assert defaultFolderTagRemoved.id == 0
        assert defaultFolderTagRemoved.targetTag == ""
        assert defaultFolderTagRemoved.tagAction == "removed"
        assert defaultFolderTagRemoved.targetId == 0
        assert defaultFolderTagRemoved.targetClassUuid == ""
        assert defaultFolderTagRemoved.eventType == "folderTagsEvent"
        assert defaultFolderTagRemoved.event == "folder tag removed"
        assert defaultFolderTagRemoved.classType == "FolderTagRemoved"
        assert defaultFolderTagRemoved.className == "FolderTagRemoved"
        assert defaultFolderTagRemoved.isConform == True

        with self.assertRaises(FolderTagRemoved):
            raise defaultFolderTagRemoved

        with self.assertRaises(FolderTagsEvent):
            raise defaultFolderTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFolderTagRemoved
        with self.assertRaises(FolderEvent):
            raise defaultFolderTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFolderTagRemoved

        with self.assertRaises(Event):
            raise defaultFolderTagRemoved

        with self.assertRaises(TypeError):
            FolderTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            FolderTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            FolderTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTagRemoved.to_dict()
        createdEvent = FolderTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderTagRemoved)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "folderTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            FolderTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTagRemoved.to_json()
        createdEvent = FolderTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderTagRemoved)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.id == self.folderTagRemoved.id
        assert createdEvent.targetTag == self.folderTagRemoved.targetTag
        assert createdEvent.tagAction == self.folderTagRemoved.tagAction
        assert createdEvent.targetId == self.folderTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            FolderTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTagRemoved.to_bytes()
        createdEvent = FolderTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderTagRemoved)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.id == self.folderTagRemoved.id
        assert createdEvent.targetTag == self.folderTagRemoved.targetTag
        assert createdEvent.tagAction == self.folderTagRemoved.tagAction
        assert createdEvent.targetId == self.folderTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            FolderTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderTagRemoved.set_target_from_folder, self.folderTagRemoved.set_target_from_instance):
            self.folderTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTagRemoved.targetId == 55
            assert self.folderTagRemoved.targetClassUuid == sourceFolder.uuid
            assert self.folderTagRemoved.targetClassName == "CustomFolder"
            assert self.folderTagRemoved.targetClassId == 12
            assert self.folderTagRemoved.targetClassCode == 0x120
            assert self.folderTagRemoved.targetFolderPath == sourceFolder.folderPath
            assert self.folderTagRemoved.targetFolderName == sourceFolder.folderName
            assert self.folderTagRemoved.targetFolderSize == sourceFolder.folderSize
            assert self.folderTagRemoved.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTagRemoved.targetId == 55
            assert self.folderTagRemoved.targetFolderSize == sourceFolder.folderSize

        self.folderTagRemoved.lock()
        assert self.folderTagRemoved.set_target_from_folder(sourceFolder) == False
        assert self.folderTagRemoved.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTagRemoved.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTagRemoved.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTagRemoved.targetFolderPath == "data/updated"
        assert self.folderTagRemoved.targetFolderName == "updated"
        assert self.folderTagRemoved.targetFolderSize == 88
        assert self.folderTagRemoved.targetFolderFileCount == 8
        assert self.folderTagRemoved.targetId == 43
        assert self.folderTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="folderTagsEvent_identity",
            event="folder tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTagRemoved_identity",
            description="instance of folder tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tag removed event_identity",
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
                FolderTagRemoved.__init_from_dict__(instance.to_dict()),
                FolderTagRemoved.__init_from_json__(instance.to_json()),
                FolderTagRemoved.__init_from_bytes__(instance.to_bytes())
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
