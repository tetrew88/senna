"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagAdded import *

class Test_folderTagAdded_u(unittest.TestCase):
    """
        testing class of the FolderTagAdded

            attribute:
                folderTagAdded: class to test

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
        self.folderTagAdded = FolderTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="folderTagAdded",
            event="folder tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTagAdded, FolderTagAdded)
        assert isinstance(self.folderTagAdded, FolderTagsEvent)
        assert isinstance(self.folderTagAdded, ClassTagsEvent)
        assert isinstance(self.folderTagAdded, FolderEvent)
        assert isinstance(self.folderTagAdded, ClassEvent)
        assert isinstance(self.folderTagAdded, Event)
        assert isinstance(self.folderTagAdded, MainClass)
        assert isinstance(self.folderTagAdded, Exception)

        assert self.folderTagAdded.id == 1
        assert self.folderTagAdded.targetTag == "production_ready"
        assert self.folderTagAdded.tagAction == "added"
        assert self.folderTagAdded.targetFolderPath == "data/reports"
        assert self.folderTagAdded.targetFolderName == "reports"
        assert self.folderTagAdded.targetFolderSize == 100
        assert self.folderTagAdded.targetFolderFileCount == 12
        assert self.folderTagAdded.targetId == 42
        assert self.folderTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.folderTagAdded.targetClassName == "TestTargetFolder"
        assert self.folderTagAdded.targetClassId == 10
        assert self.folderTagAdded.targetClassCode == 0x100
        assert self.folderTagAdded.eventType == "folderTagAdded"
        assert self.folderTagAdded.event == "folder tag added"
        assert self.folderTagAdded.classType == "FolderTagAdded"
        assert self.folderTagAdded.className == "FolderTagAdded"
        assert self.folderTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderTagAdded = FolderTagAdded(readOnly=False)
        assert defaultFolderTagAdded.id == 0
        assert defaultFolderTagAdded.targetTag == ""
        assert defaultFolderTagAdded.tagAction == "added"
        assert defaultFolderTagAdded.targetId == 0
        assert defaultFolderTagAdded.targetClassUuid == ""
        assert defaultFolderTagAdded.eventType == "folderTagsEvent"
        assert defaultFolderTagAdded.event == "folder tag added"
        assert defaultFolderTagAdded.classType == "FolderTagAdded"
        assert defaultFolderTagAdded.className == "FolderTagAdded"
        assert defaultFolderTagAdded.isConform == True

        with self.assertRaises(FolderTagAdded):
            raise defaultFolderTagAdded

        with self.assertRaises(FolderTagsEvent):
            raise defaultFolderTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFolderTagAdded
        with self.assertRaises(FolderEvent):
            raise defaultFolderTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFolderTagAdded

        with self.assertRaises(Event):
            raise defaultFolderTagAdded

        with self.assertRaises(TypeError):
            FolderTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            FolderTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            FolderTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTagAdded.to_dict()
        createdEvent = FolderTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderTagAdded)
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
        assert createdEvent.eventType == "folderTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            FolderTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTagAdded.to_json()
        createdEvent = FolderTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderTagAdded)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.id == self.folderTagAdded.id
        assert createdEvent.targetTag == self.folderTagAdded.targetTag
        assert createdEvent.tagAction == self.folderTagAdded.tagAction
        assert createdEvent.targetId == self.folderTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            FolderTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTagAdded.to_bytes()
        createdEvent = FolderTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderTagAdded)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.id == self.folderTagAdded.id
        assert createdEvent.targetTag == self.folderTagAdded.targetTag
        assert createdEvent.tagAction == self.folderTagAdded.tagAction
        assert createdEvent.targetId == self.folderTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            FolderTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderTagAdded.set_target_from_folder, self.folderTagAdded.set_target_from_instance):
            self.folderTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTagAdded.targetId == 55
            assert self.folderTagAdded.targetClassUuid == sourceFolder.uuid
            assert self.folderTagAdded.targetClassName == "CustomFolder"
            assert self.folderTagAdded.targetClassId == 12
            assert self.folderTagAdded.targetClassCode == 0x120
            assert self.folderTagAdded.targetFolderPath == sourceFolder.folderPath
            assert self.folderTagAdded.targetFolderName == sourceFolder.folderName
            assert self.folderTagAdded.targetFolderSize == sourceFolder.folderSize
            assert self.folderTagAdded.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTagAdded.targetId == 55
            assert self.folderTagAdded.targetFolderSize == sourceFolder.folderSize

        self.folderTagAdded.lock()
        assert self.folderTagAdded.set_target_from_folder(sourceFolder) == False
        assert self.folderTagAdded.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTagAdded.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTagAdded.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTagAdded.targetFolderPath == "data/updated"
        assert self.folderTagAdded.targetFolderName == "updated"
        assert self.folderTagAdded.targetFolderSize == 88
        assert self.folderTagAdded.targetFolderFileCount == 8
        assert self.folderTagAdded.targetId == 43
        assert self.folderTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="folder tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTagAdded_identity",
            description="instance of folder tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tag added event_identity",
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
                FolderTagAdded.__init_from_dict__(instance.to_dict()),
                FolderTagAdded.__init_from_json__(instance.to_json()),
                FolderTagAdded.__init_from_bytes__(instance.to_bytes())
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
