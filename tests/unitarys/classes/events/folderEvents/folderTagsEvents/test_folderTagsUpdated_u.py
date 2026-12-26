"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsUpdated import *

class Test_folderTagsUpdated_u(unittest.TestCase):
    """
        testing class of the FolderTagsUpdated

            attribute:
                folderTagsUpdated: class to test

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
        self.folderTagsUpdated = FolderTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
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
            eventType="folderTagsEvent",
            event="folder tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTagsUpdated, FolderTagsUpdated)
        assert isinstance(self.folderTagsUpdated, FolderTagsEvent)
        assert isinstance(self.folderTagsUpdated, ClassTagsEvent)
        assert isinstance(self.folderTagsUpdated, FolderEvent)
        assert isinstance(self.folderTagsUpdated, ClassEvent)
        assert isinstance(self.folderTagsUpdated, Event)
        assert isinstance(self.folderTagsUpdated, MainClass)
        assert isinstance(self.folderTagsUpdated, Exception)

        assert self.folderTagsUpdated.id == 1
        assert self.folderTagsUpdated.tagAction == "updated"
        assert self.folderTagsUpdated.targetTag == "production"
        assert self.folderTagsUpdated.targetFolderPath == "data/reports"
        assert self.folderTagsUpdated.targetFolderName == "reports"
        assert self.folderTagsUpdated.targetFolderSize == 100
        assert self.folderTagsUpdated.targetFolderFileCount == 12
        assert self.folderTagsUpdated.targetId == 42
        assert self.folderTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderTagsUpdated.eventType == "folderTagsEvent"
        assert self.folderTagsUpdated.event == "folder tags updated"
        assert self.folderTagsUpdated.classType == "FolderTagsUpdated"
        assert self.folderTagsUpdated.className == "FolderTagsUpdated"
        assert self.folderTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderTagsEvent"
        assert defaultEvt.event == "folder tags updated"
        assert defaultEvt.classType == "FolderTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderTagsUpdated):
            raise defaultEvt
        with self.assertRaises(FolderTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            FolderTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            FolderTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTagsUpdated.to_dict()
        createdEvent = FolderTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderTagsUpdated)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTagsUpdated.to_json()
        createdEvent = FolderTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderTagsUpdated)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTagsUpdated.to_bytes()
        createdEvent = FolderTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderTagsUpdated)
        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderTagsUpdated.set_target_from_folder, self.folderTagsUpdated.set_target_from_instance):
            self.folderTagsUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTagsUpdated.targetId == 55
            assert self.folderTagsUpdated.targetClassUuid == sourceFolder.uuid
            assert self.folderTagsUpdated.targetClassName == "CustomFolder"
            assert self.folderTagsUpdated.targetClassId == 12
            assert self.folderTagsUpdated.targetClassCode == 0x120
            assert self.folderTagsUpdated.targetFolderPath == sourceFolder.folderPath
            assert self.folderTagsUpdated.targetFolderName == sourceFolder.folderName
            assert self.folderTagsUpdated.targetFolderSize == sourceFolder.folderSize
            assert self.folderTagsUpdated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTagsUpdated.targetId == 55
            assert self.folderTagsUpdated.targetFolderSize == sourceFolder.folderSize

        self.folderTagsUpdated.lock()
        assert self.folderTagsUpdated.set_target_from_folder(sourceFolder) == False
        assert self.folderTagsUpdated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTagsUpdated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTagsUpdated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTagsUpdated.targetFolderPath == "data/updated"
        assert self.folderTagsUpdated.targetFolderName == "updated"
        assert self.folderTagsUpdated.targetFolderSize == 88
        assert self.folderTagsUpdated.targetFolderFileCount == 8
        assert self.folderTagsUpdated.targetId == 43
        assert self.folderTagsUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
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
            event="folder tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTagsUpdated_identity",
            description="instance of folder tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tags updated event_identity",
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
                FolderTagsUpdated.__init_from_dict__(instance.to_dict()),
                FolderTagsUpdated.__init_from_json__(instance.to_json()),
                FolderTagsUpdated.__init_from_bytes__(instance.to_bytes())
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
