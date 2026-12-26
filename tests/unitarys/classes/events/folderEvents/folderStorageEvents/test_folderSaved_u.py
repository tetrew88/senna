"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderSaved import *

class Test_folderSaved_u(unittest.TestCase):
    """
        testing class of the FolderSaved

            attribute:
                folderSaved: class to test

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
        self.folderSaved = FolderSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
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
            eventType="folderStorageEvent",
            event="folder saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderSaved, FolderSaved)
        assert isinstance(self.folderSaved, FolderStorageEvent)
        assert isinstance(self.folderSaved, ClassStorageEvent)
        assert isinstance(self.folderSaved, FolderEvent)
        assert isinstance(self.folderSaved, ClassEvent)
        assert isinstance(self.folderSaved, Event)
        assert isinstance(self.folderSaved, MainClass)
        assert isinstance(self.folderSaved, Exception)

        assert self.folderSaved.id == 1
        assert self.folderSaved.storageName == "sqlite_store"
        assert self.folderSaved.storageAction == "save"
        assert self.folderSaved.targetFolderPath == "data/reports"
        assert self.folderSaved.targetFolderName == "reports"
        assert self.folderSaved.targetFolderSize == 100
        assert self.folderSaved.targetFolderFileCount == 12
        assert self.folderSaved.targetId == 42
        assert self.folderSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.folderSaved.eventType == "folderStorageEvent"
        assert self.folderSaved.event == "folder saved"
        assert self.folderSaved.classType == "FolderSaved"
        assert self.folderSaved.className == "FolderSaved"
        assert self.folderSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderStorageEvent"
        assert defaultEvt.event == "folder saved"
        assert defaultEvt.classType == "FolderSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderSaved):
            raise defaultEvt
        with self.assertRaises(FolderStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderSaved(storageName=123)
        with self.assertRaises(TypeError):
            FolderSaved(storageAction=123)
        with self.assertRaises(TypeError):
            FolderSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderSaved.to_dict()
        createdEvent = FolderSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderSaved)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderSaved.to_json()
        createdEvent = FolderSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderSaved)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderSaved.to_bytes()
        createdEvent = FolderSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderSaved)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderSaved.set_target_from_folder, self.folderSaved.set_target_from_instance):
            self.folderSaved.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderSaved.targetId == 55
            assert self.folderSaved.targetClassUuid == sourceFolder.uuid
            assert self.folderSaved.targetClassName == "CustomFolder"
            assert self.folderSaved.targetClassId == 12
            assert self.folderSaved.targetClassCode == 0x120
            assert self.folderSaved.targetFolderPath == sourceFolder.folderPath
            assert self.folderSaved.targetFolderName == sourceFolder.folderName
            assert self.folderSaved.targetFolderSize == sourceFolder.folderSize
            assert self.folderSaved.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderSaved.targetId == 55
            assert self.folderSaved.targetFolderSize == sourceFolder.folderSize

        self.folderSaved.lock()
        assert self.folderSaved.set_target_from_folder(sourceFolder) == False
        assert self.folderSaved.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderSaved.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderSaved.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderSaved.targetFolderPath == "data/updated"
        assert self.folderSaved.targetFolderName == "updated"
        assert self.folderSaved.targetFolderSize == 88
        assert self.folderSaved.targetFolderFileCount == 8
        assert self.folderSaved.targetId == 43
        assert self.folderSaved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderSaved(
            storageName="_identity",
            storageAction="save_identity",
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
            eventType="folderStorageEvent_identity",
            event="folder saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderSaved_identity",
            description="instance of folder saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder saved event_identity",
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
                FolderSaved.__init_from_dict__(instance.to_dict()),
                FolderSaved.__init_from_json__(instance.to_json()),
                FolderSaved.__init_from_bytes__(instance.to_bytes())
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
