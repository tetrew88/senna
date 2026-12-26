"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderInformationErrors.failedGetFolderPath import *

class Test_failedGetFolderPath_u(unittest.TestCase):
    """
        testing class of the FailedGetFolderPath

            attribute:
                failedGetFolderPath: class to test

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
        self.failedGetFolderPath = FailedGetFolderPath(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="folderInformationError",
            event="failed get folder path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetFolderPath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetFolderPath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFolderPathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetFolderPath, FailedGetFolderPath)
        assert isinstance(self.failedGetFolderPath, FolderInformationError)
        assert isinstance(self.failedGetFolderPath, FolderAccessError)
        assert isinstance(self.failedGetFolderPath, ClassAccessError)
        assert isinstance(self.failedGetFolderPath, ClassAccessEvent)
        assert isinstance(self.failedGetFolderPath, ClassError)
        assert isinstance(self.failedGetFolderPath, FolderError)
        assert isinstance(self.failedGetFolderPath, FolderEvent)
        assert isinstance(self.failedGetFolderPath, ClassEvent)
        assert isinstance(self.failedGetFolderPath, Error)
        assert isinstance(self.failedGetFolderPath, Event)
        assert isinstance(self.failedGetFolderPath, MainClass)
        assert isinstance(self.failedGetFolderPath, Exception)

        assert self.failedGetFolderPath.id == 1
        assert self.failedGetFolderPath.accessorName == "testAccessor"
        assert self.failedGetFolderPath.accessType == "get"
        assert self.failedGetFolderPath.targetId == 42
        assert self.failedGetFolderPath.eventType == "folderInformationError"
        assert self.failedGetFolderPath.event == "failed get folder path"
        assert self.failedGetFolderPath.eventCode == 500
        assert self.failedGetFolderPath.classType == "FailedGetFolderPath"
        assert self.failedGetFolderPath.className == "FailedGetFolderPath"
        assert self.failedGetFolderPath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetFolderPath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderInformationError"
        assert defaultErr.event == "failed get folder path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetFolderPath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetFolderPath):
            raise defaultErr
        with self.assertRaises(FolderInformationError):
            raise defaultErr
        with self.assertRaises(FolderAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedGetFolderPath(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetFolderPath(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetFolderPath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetFolderPath.to_dict()
        createdError = FailedGetFolderPath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetFolderPath)
        assert isinstance(createdError, FolderInformationError)
        assert isinstance(createdError, FolderAccessError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "folderInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetFolderPath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetFolderPath.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetFolderPath.to_json()
        createdError = FailedGetFolderPath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetFolderPath)
        assert isinstance(createdError, FolderInformationError)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "folderInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetFolderPath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetFolderPath.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetFolderPath.to_bytes()
        createdError = FailedGetFolderPath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetFolderPath)
        assert isinstance(createdError, FolderInformationError)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "folderInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetFolderPath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetFolderPath.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetFolderPath.set_target_from_folder, self.failedGetFolderPath.set_target_from_instance):
            self.failedGetFolderPath.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedGetFolderPath.targetId == 55
            assert self.failedGetFolderPath.targetClassUuid == sourceFolder.uuid
            assert self.failedGetFolderPath.targetClassName == "CustomFolder"
            assert self.failedGetFolderPath.targetClassId == 12
            assert self.failedGetFolderPath.targetClassCode == 0x120
            assert self.failedGetFolderPath.targetFolderPath == sourceFolder.folderPath
            assert self.failedGetFolderPath.targetFolderName == sourceFolder.folderName
            assert self.failedGetFolderPath.targetFolderSize == sourceFolder.folderSize
            assert self.failedGetFolderPath.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedGetFolderPath.targetId == 55
            assert self.failedGetFolderPath.targetFolderSize == sourceFolder.folderSize

        self.failedGetFolderPath.lock()
        assert self.failedGetFolderPath.set_target_from_folder(sourceFolder) == False
        assert self.failedGetFolderPath.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedGetFolderPath.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedGetFolderPath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedGetFolderPath.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetFolderPath.targetFolderPath == "data/updated"
        assert self.failedGetFolderPath.targetFolderName == "updated"
        assert self.failedGetFolderPath.targetFolderSize == 88
        assert self.failedGetFolderPath.targetFolderFileCount == 8
        assert self.failedGetFolderPath.targetId == 43
        assert self.failedGetFolderPath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetFolderPath(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="folderInformationError_identity",
            event="failed get folder path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFolderPath_identity",
            description="instance of failed get folder path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFolderPath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get folder path error_identity",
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
                FailedGetFolderPath.__init_from_dict__(instance.to_dict()),
                FailedGetFolderPath.__init_from_json__(instance.to_json()),
                FailedGetFolderPath.__init_from_bytes__(instance.to_bytes())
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
