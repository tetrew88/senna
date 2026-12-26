"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderLifeCycleErrors.failedUpdateFolder import *

class Test_failedUpdateFolder_u(unittest.TestCase):
    """
        testing class of the FailedUpdateFolder

            attribute:
                failedUpdateFolder: class to test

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
        self.failedUpdateFolder = FailedUpdateFolder(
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
            event="failed update folder",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateFolder",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateFolder",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFolderTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateFolder, FailedUpdateFolder)
        assert isinstance(self.failedUpdateFolder, FolderLifeCycleError)
        assert isinstance(self.failedUpdateFolder, ClassLifeCycleError)
        assert isinstance(self.failedUpdateFolder, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateFolder, ClassError)
        assert isinstance(self.failedUpdateFolder, FolderError)
        assert isinstance(self.failedUpdateFolder, FolderEvent)
        assert isinstance(self.failedUpdateFolder, ClassEvent)
        assert isinstance(self.failedUpdateFolder, Error)
        assert isinstance(self.failedUpdateFolder, Event)
        assert isinstance(self.failedUpdateFolder, MainClass)
        assert isinstance(self.failedUpdateFolder, Exception)

        assert self.failedUpdateFolder.id == 1
        assert self.failedUpdateFolder.targetId == 42
        assert self.failedUpdateFolder.eventType == "folderLifeCycleError"
        assert self.failedUpdateFolder.event == "failed update folder"
        assert self.failedUpdateFolder.eventCode == 500
        assert self.failedUpdateFolder.classType == "FailedUpdateFolder"
        assert self.failedUpdateFolder.className == "FailedUpdateFolder"
        assert self.failedUpdateFolder.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateFolder(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderLifeCycleError"
        assert defaultErr.event == "failed update folder"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateFolder"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateFolder):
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
            FailedUpdateFolder(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateFolder(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateFolder.to_dict()
        createdError = FailedUpdateFolder.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateFolder)
        assert isinstance(createdError, FolderLifeCycleError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "folderLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFolder.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFolder.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateFolder.to_json()
        createdError = FailedUpdateFolder.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateFolder)
        assert isinstance(createdError, FolderLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "folderLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFolder.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFolder.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateFolder.to_bytes()
        createdError = FailedUpdateFolder.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateFolder)
        assert isinstance(createdError, FolderLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "folderLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFolder.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFolder.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateFolder.set_target_from_folder, self.failedUpdateFolder.set_target_from_instance):
            self.failedUpdateFolder.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedUpdateFolder.targetId == 55
            assert self.failedUpdateFolder.targetClassUuid == sourceFolder.uuid
            assert self.failedUpdateFolder.targetClassName == "CustomFolder"
            assert self.failedUpdateFolder.targetClassId == 12
            assert self.failedUpdateFolder.targetClassCode == 0x120
            assert self.failedUpdateFolder.targetFolderPath == sourceFolder.folderPath
            assert self.failedUpdateFolder.targetFolderName == sourceFolder.folderName
            assert self.failedUpdateFolder.targetFolderSize == sourceFolder.folderSize
            assert self.failedUpdateFolder.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedUpdateFolder.targetId == 55
            assert self.failedUpdateFolder.targetFolderSize == sourceFolder.folderSize

        self.failedUpdateFolder.lock()
        assert self.failedUpdateFolder.set_target_from_folder(sourceFolder) == False
        assert self.failedUpdateFolder.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedUpdateFolder.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedUpdateFolder(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedUpdateFolder.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateFolder.targetFolderPath == "data/updated"
        assert self.failedUpdateFolder.targetFolderName == "updated"
        assert self.failedUpdateFolder.targetFolderSize == 88
        assert self.failedUpdateFolder.targetFolderFileCount == 8
        assert self.failedUpdateFolder.targetId == 43
        assert self.failedUpdateFolder.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateFolder(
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
            event="failed update folder_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFolder_identity",
            description="instance of failed update folder error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFolder_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update folder error_identity",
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
                FailedUpdateFolder.__init_from_dict__(instance.to_dict()),
                FailedUpdateFolder.__init_from_json__(instance.to_json()),
                FailedUpdateFolder.__init_from_bytes__(instance.to_bytes())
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
