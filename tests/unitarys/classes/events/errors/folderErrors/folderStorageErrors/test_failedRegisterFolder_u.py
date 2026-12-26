"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedRegisterFolder import *

class Test_failedRegisterFolder_u(unittest.TestCase):
    """
        testing class of the FailedRegisterFolder

            attribute:
                failedRegisterFolder: class to test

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
        self.failedRegisterFolder = FailedRegisterFolder(
            id=1,
            storageName="core_registry",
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
            eventType="folderStorageError",
            event="failed register folder",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRegisterFolder",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRegisterFolder",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRegisterFolderTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRegisterFolder, FailedRegisterFolder)
        assert isinstance(self.failedRegisterFolder, FolderStorageError)
        assert isinstance(self.failedRegisterFolder, ClassStorageError)
        assert isinstance(self.failedRegisterFolder, ClassStorageEvent)
        assert isinstance(self.failedRegisterFolder, ClassError)
        assert isinstance(self.failedRegisterFolder, FolderError)
        assert isinstance(self.failedRegisterFolder, FolderEvent)
        assert isinstance(self.failedRegisterFolder, ClassEvent)
        assert isinstance(self.failedRegisterFolder, Error)
        assert isinstance(self.failedRegisterFolder, Event)
        assert isinstance(self.failedRegisterFolder, MainClass)
        assert isinstance(self.failedRegisterFolder, Exception)

        assert self.failedRegisterFolder.id == 1
        assert self.failedRegisterFolder.storageName == "core_registry"
        assert self.failedRegisterFolder.storageAction == "register"
        assert self.failedRegisterFolder.targetId == 42
        assert self.failedRegisterFolder.eventType == "folderStorageError"
        assert self.failedRegisterFolder.event == "failed register folder"
        assert self.failedRegisterFolder.eventCode == 500
        assert self.failedRegisterFolder.classType == "FailedRegisterFolder"
        assert self.failedRegisterFolder.className == "FailedRegisterFolder"
        assert self.failedRegisterFolder.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRegisterFolder(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "register"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderStorageError"
        assert defaultErr.event == "failed register folder"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRegisterFolder"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRegisterFolder):
            raise defaultErr
        with self.assertRaises(FolderStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(FolderError):
            raise defaultErr
        with self.assertRaises(FolderEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedRegisterFolder(storageName=123)
        with self.assertRaises(TypeError):
            FailedRegisterFolder(storageAction=123)
        with self.assertRaises(TypeError):
            FailedRegisterFolder(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRegisterFolder.to_dict()
        createdError = FailedRegisterFolder.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRegisterFolder)
        assert isinstance(createdError, FolderStorageError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "register"
        assert createdError.eventType == "folderStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterFolder.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterFolder.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRegisterFolder.to_json()
        createdError = FailedRegisterFolder.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRegisterFolder)
        assert isinstance(createdError, FolderStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "folderStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterFolder.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterFolder.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRegisterFolder.to_bytes()
        createdError = FailedRegisterFolder.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRegisterFolder)
        assert isinstance(createdError, FolderStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "folderStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterFolder.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterFolder.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRegisterFolder.set_target_from_folder, self.failedRegisterFolder.set_target_from_instance):
            self.failedRegisterFolder.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedRegisterFolder.targetId == 55
            assert self.failedRegisterFolder.targetClassUuid == sourceFolder.uuid
            assert self.failedRegisterFolder.targetClassName == "CustomFolder"
            assert self.failedRegisterFolder.targetClassId == 12
            assert self.failedRegisterFolder.targetClassCode == 0x120
            assert self.failedRegisterFolder.targetFolderPath == sourceFolder.folderPath
            assert self.failedRegisterFolder.targetFolderName == sourceFolder.folderName
            assert self.failedRegisterFolder.targetFolderSize == sourceFolder.folderSize
            assert self.failedRegisterFolder.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedRegisterFolder.targetId == 55
            assert self.failedRegisterFolder.targetFolderSize == sourceFolder.folderSize

        self.failedRegisterFolder.lock()
        assert self.failedRegisterFolder.set_target_from_folder(sourceFolder) == False
        assert self.failedRegisterFolder.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedRegisterFolder.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedRegisterFolder(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedRegisterFolder.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRegisterFolder.targetFolderPath == "data/updated"
        assert self.failedRegisterFolder.targetFolderName == "updated"
        assert self.failedRegisterFolder.targetFolderSize == 88
        assert self.failedRegisterFolder.targetFolderFileCount == 8
        assert self.failedRegisterFolder.targetId == 43
        assert self.failedRegisterFolder.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRegisterFolder(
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
            eventType="folderStorageError_identity",
            event="failed register folder_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRegisterFolder_identity",
            description="instance of failed register folder error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRegisterFolder_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed register folder error_identity",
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
                FailedRegisterFolder.__init_from_dict__(instance.to_dict()),
                FailedRegisterFolder.__init_from_json__(instance.to_json()),
                FailedRegisterFolder.__init_from_bytes__(instance.to_bytes())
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
