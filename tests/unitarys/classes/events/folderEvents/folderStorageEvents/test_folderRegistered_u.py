"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderRegistered import *

class Test_folderRegistered_u(unittest.TestCase):
    """
        testing class of the FolderRegistered

            attribute:
                folderRegistered: class to test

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
        self.folderRegistered = FolderRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            event="folder registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderRegistered, FolderRegistered)
        assert isinstance(self.folderRegistered, FolderStorageEvent)
        assert isinstance(self.folderRegistered, ClassStorageEvent)
        assert isinstance(self.folderRegistered, FolderEvent)
        assert isinstance(self.folderRegistered, ClassEvent)
        assert isinstance(self.folderRegistered, Event)
        assert isinstance(self.folderRegistered, MainClass)
        assert isinstance(self.folderRegistered, Exception)

        assert self.folderRegistered.id == 1
        assert self.folderRegistered.storageName == "memory_registry"
        assert self.folderRegistered.storageAction == "register"
        assert self.folderRegistered.targetFolderPath == "data/reports"
        assert self.folderRegistered.targetFolderName == "reports"
        assert self.folderRegistered.targetFolderSize == 100
        assert self.folderRegistered.targetFolderFileCount == 12
        assert self.folderRegistered.targetId == 42
        assert self.folderRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.folderRegistered.eventType == "folderStorageEvent"
        assert self.folderRegistered.event == "folder registered"
        assert self.folderRegistered.classType == "FolderRegistered"
        assert self.folderRegistered.className == "FolderRegistered"
        assert self.folderRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderStorageEvent"
        assert defaultEvt.event == "folder registered"
        assert defaultEvt.classType == "FolderRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderRegistered):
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
            FolderRegistered(storageName=123)
        with self.assertRaises(TypeError):
            FolderRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            FolderRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderRegistered.to_dict()
        createdEvent = FolderRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderRegistered)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderRegistered.to_json()
        createdEvent = FolderRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderRegistered)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderRegistered.to_bytes()
        createdEvent = FolderRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderRegistered)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderRegistered.set_target_from_folder, self.folderRegistered.set_target_from_instance):
            self.folderRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderRegistered.targetId == 55
            assert self.folderRegistered.targetClassUuid == sourceFolder.uuid
            assert self.folderRegistered.targetClassName == "CustomFolder"
            assert self.folderRegistered.targetClassId == 12
            assert self.folderRegistered.targetClassCode == 0x120
            assert self.folderRegistered.targetFolderPath == sourceFolder.folderPath
            assert self.folderRegistered.targetFolderName == sourceFolder.folderName
            assert self.folderRegistered.targetFolderSize == sourceFolder.folderSize
            assert self.folderRegistered.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderRegistered.targetId == 55
            assert self.folderRegistered.targetFolderSize == sourceFolder.folderSize

        self.folderRegistered.lock()
        assert self.folderRegistered.set_target_from_folder(sourceFolder) == False
        assert self.folderRegistered.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderRegistered.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderRegistered.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderRegistered.targetFolderPath == "data/updated"
        assert self.folderRegistered.targetFolderName == "updated"
        assert self.folderRegistered.targetFolderSize == 88
        assert self.folderRegistered.targetFolderFileCount == 8
        assert self.folderRegistered.targetId == 43
        assert self.folderRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            event="folder registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderRegistered_identity",
            description="instance of folder registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder registered event_identity",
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
                FolderRegistered.__init_from_dict__(instance.to_dict()),
                FolderRegistered.__init_from_json__(instance.to_json()),
                FolderRegistered.__init_from_bytes__(instance.to_bytes())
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
