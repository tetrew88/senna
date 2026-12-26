"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.failedCreateFolderOnDisk import *

class Test_failedCreateFolderOnDisk_u(unittest.TestCase):
    """
        testing class of the FailedCreateFolderOnDisk

            attribute:
                failedCreateFolderOnDisk: class to test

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
        self.failedCreateFolderOnDisk = FailedCreateFolderOnDisk(
            id=1,
            targetFolderPath="data/reports",
            folderAction="create",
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
            eventType="folderManipulationError",
            event="failed create folder on disk",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCreateFolderOnDisk",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCreateFolderOnDisk",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCreateFolderOnDiskTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCreateFolderOnDisk, FailedCreateFolderOnDisk)
        assert isinstance(self.failedCreateFolderOnDisk, FolderManipulationError)
        assert isinstance(self.failedCreateFolderOnDisk, FolderManipulationEvent)
        assert isinstance(self.failedCreateFolderOnDisk, FolderOperationError)
        assert isinstance(self.failedCreateFolderOnDisk, FolderOperationEvent)
        assert isinstance(self.failedCreateFolderOnDisk, FolderError)
        assert isinstance(self.failedCreateFolderOnDisk, FolderEvent)
        assert isinstance(self.failedCreateFolderOnDisk, ClassError)
        assert isinstance(self.failedCreateFolderOnDisk, ClassEvent)
        assert isinstance(self.failedCreateFolderOnDisk, Error)
        assert isinstance(self.failedCreateFolderOnDisk, Event)
        assert isinstance(self.failedCreateFolderOnDisk, MainClass)
        assert isinstance(self.failedCreateFolderOnDisk, Exception)

        assert self.failedCreateFolderOnDisk.id == 1
        assert self.failedCreateFolderOnDisk.targetFolderPath == "data/reports"
        assert self.failedCreateFolderOnDisk.folderAction == "create"
        assert self.failedCreateFolderOnDisk.destinationPath == ""
        assert self.failedCreateFolderOnDisk.targetId == 42
        assert self.failedCreateFolderOnDisk.eventType == "folderManipulationError"
        assert self.failedCreateFolderOnDisk.event == "failed create folder on disk"
        assert self.failedCreateFolderOnDisk.eventCode == 500
        assert self.failedCreateFolderOnDisk.classType == "FailedCreateFolderOnDisk"
        assert self.failedCreateFolderOnDisk.className == "FailedCreateFolderOnDisk"
        assert self.failedCreateFolderOnDisk.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCreateFolderOnDisk(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFolderPath == ""
        assert defaultErr.folderAction == "create"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderManipulationError"
        assert defaultErr.event == "failed create folder on disk"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCreateFolderOnDisk"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCreateFolderOnDisk):
            raise defaultErr
        with self.assertRaises(FolderManipulationError):
            raise defaultErr
        with self.assertRaises(FolderManipulationEvent):
            raise defaultErr
        with self.assertRaises(FolderOperationError):
            raise defaultErr
        with self.assertRaises(FolderOperationEvent):
            raise defaultErr
        with self.assertRaises(FolderError):
            raise defaultErr
        with self.assertRaises(FolderEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk(folderAction=123)
        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCreateFolderOnDisk.to_dict()
        createdError = FailedCreateFolderOnDisk.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCreateFolderOnDisk)
        assert isinstance(createdError, FolderManipulationError)
        assert isinstance(createdError, FolderManipulationEvent)
        assert isinstance(createdError, FolderOperationError)
        assert isinstance(createdError, FolderOperationEvent)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, FolderEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFolderPath == "data/reports"
        assert createdError.folderAction == "create"
        assert createdError.destinationPath == ""
        assert createdError.eventType == "folderManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateFolderOnDisk.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCreateFolderOnDisk.to_json()
        createdError = FailedCreateFolderOnDisk.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCreateFolderOnDisk)
        assert isinstance(createdError, FolderManipulationError)
        assert isinstance(createdError, FolderManipulationEvent)
        assert isinstance(createdError, FolderOperationError)
        assert isinstance(createdError, FolderOperationEvent)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, FolderEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFolderPath == "data/reports"
        assert createdError.eventType == "folderManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateFolderOnDisk.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCreateFolderOnDisk.to_bytes()
        createdError = FailedCreateFolderOnDisk.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCreateFolderOnDisk)
        assert isinstance(createdError, FolderManipulationError)
        assert isinstance(createdError, FolderManipulationEvent)
        assert isinstance(createdError, FolderOperationError)
        assert isinstance(createdError, FolderOperationEvent)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, FolderEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFolderPath == "data/reports"
        assert createdError.eventType == "folderManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateFolderOnDisk.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateFolderOnDisk.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCreateFolderOnDisk.set_target_from_folder, self.failedCreateFolderOnDisk.set_target_from_instance):
            self.failedCreateFolderOnDisk.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedCreateFolderOnDisk.targetId == 55
            assert self.failedCreateFolderOnDisk.targetClassUuid == sourceFolder.uuid
            assert self.failedCreateFolderOnDisk.targetClassName == "CustomFolder"
            assert self.failedCreateFolderOnDisk.targetClassId == 12
            assert self.failedCreateFolderOnDisk.targetClassCode == 0x120
            assert self.failedCreateFolderOnDisk.targetFolderSize == sourceFolder.folderSize
            assert self.failedCreateFolderOnDisk.targetFolderPath == sourceFolder.folderPath
            assert self.failedCreateFolderOnDisk.targetFolderName == sourceFolder.folderName
            assert self.failedCreateFolderOnDisk.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.failedCreateFolderOnDisk.lock()
        assert self.failedCreateFolderOnDisk.set_target_from_folder(sourceFolder) == False
        assert self.failedCreateFolderOnDisk.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedCreateFolderOnDisk.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedCreateFolderOnDisk(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedCreateFolderOnDisk.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCreateFolderOnDisk.targetFolderSize == 88
        assert self.failedCreateFolderOnDisk.targetFolderPath == "data/updated"
        assert self.failedCreateFolderOnDisk.targetFolderName == "updated"
        assert self.failedCreateFolderOnDisk.targetFolderFileCount == 8
        assert self.failedCreateFolderOnDisk.targetId == 43
        assert self.failedCreateFolderOnDisk.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCreateFolderOnDisk(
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
            eventType="folderManipulationError_identity",
            event="failed create folder on disk_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCreateFolderOnDisk_identity",
            description="instance of failed create folder on disk error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCreateFolderOnDisk_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed create folder on disk error_identity",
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
                FailedCreateFolderOnDisk.__init_from_dict__(instance.to_dict()),
                FailedCreateFolderOnDisk.__init_from_json__(instance.to_json()),
                FailedCreateFolderOnDisk.__init_from_bytes__(instance.to_bytes())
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
