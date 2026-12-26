"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedCloneFolder import *

class Test_failedCloneFolder_u(unittest.TestCase):
    """
        testing class of the FailedCloneFolder

            attribute:
                failedCloneFolder: class to test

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
        self.failedCloneFolder = FailedCloneFolder(
            id=1,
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
            eventType="folderLifeCycleError",
            event="failed clone folder",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCloneFolder",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCloneFolder",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCloneFolderTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCloneFolder, FailedCloneFolder)
        assert isinstance(self.failedCloneFolder, FolderLifeCycleError)
        assert isinstance(self.failedCloneFolder, ClassLifeCycleError)
        assert isinstance(self.failedCloneFolder, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneFolder, ClassError)
        assert isinstance(self.failedCloneFolder, FolderError)
        assert isinstance(self.failedCloneFolder, FolderEvent)
        assert isinstance(self.failedCloneFolder, ClassEvent)
        assert isinstance(self.failedCloneFolder, Error)
        assert isinstance(self.failedCloneFolder, Event)
        assert isinstance(self.failedCloneFolder, MainClass)
        assert isinstance(self.failedCloneFolder, Exception)

        assert self.failedCloneFolder.id == 1
        assert self.failedCloneFolder.targetId == 42
        assert self.failedCloneFolder.eventType == "folderLifeCycleError"
        assert self.failedCloneFolder.event == "failed clone folder"
        assert self.failedCloneFolder.eventCode == 500
        assert self.failedCloneFolder.classType == "FailedCloneFolder"
        assert self.failedCloneFolder.className == "FailedCloneFolder"
        assert self.failedCloneFolder.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCloneFolder(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderLifeCycleError"
        assert defaultErr.event == "failed clone folder"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCloneFolder"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCloneFolder):
            raise defaultErr
        with self.assertRaises(FolderLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedCloneFolder(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCloneFolder(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCloneFolder.to_dict()
        createdError = FailedCloneFolder.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCloneFolder)
        assert isinstance(createdError, FolderLifeCycleError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "folderLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneFolder.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneFolder.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCloneFolder.to_json()
        createdError = FailedCloneFolder.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCloneFolder)
        assert isinstance(createdError, FolderLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "folderLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneFolder.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneFolder.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCloneFolder.to_bytes()
        createdError = FailedCloneFolder.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCloneFolder)
        assert isinstance(createdError, FolderLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "folderLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneFolder.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneFolder.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCloneFolder.set_target_from_folder, self.failedCloneFolder.set_target_from_instance):
            self.failedCloneFolder.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedCloneFolder.targetId == 55
            assert self.failedCloneFolder.targetClassUuid == sourceFolder.uuid
            assert self.failedCloneFolder.targetClassName == "CustomFolder"
            assert self.failedCloneFolder.targetClassId == 12
            assert self.failedCloneFolder.targetClassCode == 0x120
            assert self.failedCloneFolder.targetFolderPath == sourceFolder.folderPath
            assert self.failedCloneFolder.targetFolderName == sourceFolder.folderName
            assert self.failedCloneFolder.targetFolderSize == sourceFolder.folderSize
            assert self.failedCloneFolder.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedCloneFolder.targetId == 55
            assert self.failedCloneFolder.targetFolderSize == sourceFolder.folderSize

        self.failedCloneFolder.lock()
        assert self.failedCloneFolder.set_target_from_folder(sourceFolder) == False
        assert self.failedCloneFolder.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedCloneFolder.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedCloneFolder(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedCloneFolder.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCloneFolder.targetFolderPath == "data/updated"
        assert self.failedCloneFolder.targetFolderName == "updated"
        assert self.failedCloneFolder.targetFolderSize == 88
        assert self.failedCloneFolder.targetFolderFileCount == 8
        assert self.failedCloneFolder.targetId == 43
        assert self.failedCloneFolder.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCloneFolder(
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
            eventType="folderLifeCycleError_identity",
            event="failed clone folder_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCloneFolder_identity",
            description="instance of failed clone folder error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCloneFolder_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed clone folder error_identity",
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
                FailedCloneFolder.__init_from_dict__(instance.to_dict()),
                FailedCloneFolder.__init_from_json__(instance.to_json()),
                FailedCloneFolder.__init_from_bytes__(instance.to_bytes())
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
