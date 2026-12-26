"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStorageEvents.folderUnregistered import *

class Test_folderUnregistered_u(unittest.TestCase):
    """
        testing class of the FolderUnregistered

            attribute:
                folderUnregistered: class to test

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
        self.folderUnregistered = FolderUnregistered(
            id=1,
            storageName="memory_registry",
            storageAction="unregister",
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
            event="folder unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderUnregistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderUnregistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderUnregisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderUnregistered, FolderUnregistered)
        assert isinstance(self.folderUnregistered, FolderStorageEvent)
        assert isinstance(self.folderUnregistered, ClassStorageEvent)
        assert isinstance(self.folderUnregistered, FolderEvent)
        assert isinstance(self.folderUnregistered, ClassEvent)
        assert isinstance(self.folderUnregistered, Event)
        assert isinstance(self.folderUnregistered, MainClass)
        assert isinstance(self.folderUnregistered, Exception)

        assert self.folderUnregistered.id == 1
        assert self.folderUnregistered.storageName == "memory_registry"
        assert self.folderUnregistered.storageAction == "unregister"
        assert self.folderUnregistered.targetFolderPath == "data/reports"
        assert self.folderUnregistered.targetFolderName == "reports"
        assert self.folderUnregistered.targetFolderSize == 100
        assert self.folderUnregistered.targetFolderFileCount == 12
        assert self.folderUnregistered.targetId == 42
        assert self.folderUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.folderUnregistered.eventType == "folderStorageEvent"
        assert self.folderUnregistered.event == "folder unregistered"
        assert self.folderUnregistered.classType == "FolderUnregistered"
        assert self.folderUnregistered.className == "FolderUnregistered"
        assert self.folderUnregistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderUnregistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "unregister"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderStorageEvent"
        assert defaultEvt.event == "folder unregistered"
        assert defaultEvt.classType == "FolderUnregistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderUnregistered):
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
            FolderUnregistered(storageName=123)
        with self.assertRaises(TypeError):
            FolderUnregistered(storageAction=123)
        with self.assertRaises(TypeError):
            FolderUnregistered(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderUnregistered.to_dict()
        createdEvent = FolderUnregistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderUnregistered)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderUnregistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderUnregistered.to_json()
        createdEvent = FolderUnregistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderUnregistered)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderUnregistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderUnregistered.to_bytes()
        createdEvent = FolderUnregistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderUnregistered)
        assert isinstance(createdEvent, FolderStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderUnregistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderUnregistered.set_target_from_folder, self.folderUnregistered.set_target_from_instance):
            self.folderUnregistered.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderUnregistered.targetId == 55
            assert self.folderUnregistered.targetClassUuid == sourceFolder.uuid
            assert self.folderUnregistered.targetClassName == "CustomFolder"
            assert self.folderUnregistered.targetClassId == 12
            assert self.folderUnregistered.targetClassCode == 0x120
            assert self.folderUnregistered.targetFolderPath == sourceFolder.folderPath
            assert self.folderUnregistered.targetFolderName == sourceFolder.folderName
            assert self.folderUnregistered.targetFolderSize == sourceFolder.folderSize
            assert self.folderUnregistered.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderUnregistered.targetId == 55
            assert self.folderUnregistered.targetFolderSize == sourceFolder.folderSize

        self.folderUnregistered.lock()
        assert self.folderUnregistered.set_target_from_folder(sourceFolder) == False
        assert self.folderUnregistered.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderUnregistered.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderUnregistered.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderUnregistered.targetFolderPath == "data/updated"
        assert self.folderUnregistered.targetFolderName == "updated"
        assert self.folderUnregistered.targetFolderSize == 88
        assert self.folderUnregistered.targetFolderFileCount == 8
        assert self.folderUnregistered.targetId == 43
        assert self.folderUnregistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderUnregistered(
            storageName="_identity",
            storageAction="unregister_identity",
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
            event="folder unregistered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderUnregistered_identity",
            description="instance of folder unregistered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderUnregistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder unregistered event_identity",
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
                FolderUnregistered.__init_from_dict__(instance.to_dict()),
                FolderUnregistered.__init_from_json__(instance.to_json()),
                FolderUnregistered.__init_from_bytes__(instance.to_bytes())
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
