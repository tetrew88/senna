"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.failedUpdateFolderPath import *

class Test_failedUpdateFolderPath_u(unittest.TestCase):
    """
        testing class of the FailedUpdateFolderPath

            attribute:
                failedUpdateFolderPath: class to test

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
        self.failedUpdateFolderPath = FailedUpdateFolderPath(
            id=1,
            metadataField="folderPath",
            modifiedKeys=["folderPath"],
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
            eventType="folderMetadataError",
            event="failed update folder path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateFolderPath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateFolderPath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFolderPathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateFolderPath, FailedUpdateFolderPath)
        assert isinstance(self.failedUpdateFolderPath, FolderMetadataError)
        assert isinstance(self.failedUpdateFolderPath, ClassMetadataError)
        assert isinstance(self.failedUpdateFolderPath, ClassMetadataEvent)
        assert isinstance(self.failedUpdateFolderPath, ClassError)
        assert isinstance(self.failedUpdateFolderPath, FolderError)
        assert isinstance(self.failedUpdateFolderPath, FolderEvent)
        assert isinstance(self.failedUpdateFolderPath, ClassEvent)
        assert isinstance(self.failedUpdateFolderPath, Error)
        assert isinstance(self.failedUpdateFolderPath, Event)
        assert isinstance(self.failedUpdateFolderPath, MainClass)
        assert isinstance(self.failedUpdateFolderPath, Exception)

        assert self.failedUpdateFolderPath.id == 1
        assert self.failedUpdateFolderPath.metadataField == "folderPath"
        assert self.failedUpdateFolderPath.modifiedKeys == ["folderPath"]
        assert self.failedUpdateFolderPath.targetId == 42
        assert self.failedUpdateFolderPath.eventType == "folderMetadataError"
        assert self.failedUpdateFolderPath.event == "failed update folder path"
        assert self.failedUpdateFolderPath.eventCode == 500
        assert self.failedUpdateFolderPath.classType == "FailedUpdateFolderPath"
        assert self.failedUpdateFolderPath.className == "FailedUpdateFolderPath"
        assert self.failedUpdateFolderPath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateFolderPath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "folderPath"
        assert defaultErr.modifiedKeys == ["folderPath"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderMetadataError"
        assert defaultErr.event == "failed update folder path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateFolderPath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateFolderPath):
            raise defaultErr
        with self.assertRaises(FolderMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateFolderPath(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateFolderPath(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateFolderPath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateFolderPath.to_dict()
        createdError = FailedUpdateFolderPath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateFolderPath)
        assert isinstance(createdError, FolderMetadataError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "folderPath"
        assert createdError.modifiedKeys == ["folderPath"]
        assert createdError.eventType == "folderMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFolderPath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFolderPath.__init_from_dict__({"metadataField": "folderPath"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateFolderPath.to_json()
        createdError = FailedUpdateFolderPath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateFolderPath)
        assert isinstance(createdError, FolderMetadataError)
        assert createdError.metadataField == "folderPath"
        assert createdError.eventType == "folderMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFolderPath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFolderPath.__init_from_json__(json.dumps({"metadataField": "folderPath"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateFolderPath.to_bytes()
        createdError = FailedUpdateFolderPath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateFolderPath)
        assert isinstance(createdError, FolderMetadataError)
        assert createdError.metadataField == "folderPath"
        assert createdError.eventType == "folderMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFolderPath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFolderPath.__init_from_bytes__(json.dumps({"metadataField": "folderPath"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateFolderPath.set_target_from_folder, self.failedUpdateFolderPath.set_target_from_instance):
            self.failedUpdateFolderPath.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedUpdateFolderPath.targetId == 55
            assert self.failedUpdateFolderPath.targetClassUuid == sourceFolder.uuid
            assert self.failedUpdateFolderPath.targetClassName == "CustomFolder"
            assert self.failedUpdateFolderPath.targetClassId == 12
            assert self.failedUpdateFolderPath.targetClassCode == 0x120
            assert self.failedUpdateFolderPath.targetFolderPath == sourceFolder.folderPath
            assert self.failedUpdateFolderPath.targetFolderName == sourceFolder.folderName
            assert self.failedUpdateFolderPath.targetFolderSize == sourceFolder.folderSize
            assert self.failedUpdateFolderPath.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedUpdateFolderPath.targetId == 55
            assert self.failedUpdateFolderPath.targetFolderSize == sourceFolder.folderSize

        self.failedUpdateFolderPath.lock()
        assert self.failedUpdateFolderPath.set_target_from_folder(sourceFolder) == False
        assert self.failedUpdateFolderPath.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedUpdateFolderPath.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedUpdateFolderPath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedUpdateFolderPath.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateFolderPath.targetFolderPath == "data/updated"
        assert self.failedUpdateFolderPath.targetFolderName == "updated"
        assert self.failedUpdateFolderPath.targetFolderSize == 88
        assert self.failedUpdateFolderPath.targetFolderFileCount == 8
        assert self.failedUpdateFolderPath.targetId == 43
        assert self.failedUpdateFolderPath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateFolderPath(
            metadataField="folderPath_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="folderMetadataError_identity",
            event="failed update folder path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFolderPath_identity",
            description="instance of failed update folder path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFolderPath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update folder path error_identity",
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
                FailedUpdateFolderPath.__init_from_dict__(instance.to_dict()),
                FailedUpdateFolderPath.__init_from_json__(instance.to_json()),
                FailedUpdateFolderPath.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
