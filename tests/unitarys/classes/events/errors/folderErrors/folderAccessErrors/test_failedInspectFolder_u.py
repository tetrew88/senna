"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.failedInspectFolder import *

class Test_failedInspectFolder_u(unittest.TestCase):
    """
        testing class of the FailedInspectFolder

            attribute:
                failedInspectFolder: class to test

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
        self.failedInspectFolder = FailedInspectFolder(
            id=1,
            accessorName="testInspector",
            accessType="inspect",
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
            eventType="folderAccessError",
            event="failed inspect folder",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedInspectFolder",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedInspectFolder",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInspectFolderTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedInspectFolder, FailedInspectFolder)
        assert isinstance(self.failedInspectFolder, FolderAccessError)
        assert isinstance(self.failedInspectFolder, ClassAccessError)
        assert isinstance(self.failedInspectFolder, ClassAccessEvent)
        assert isinstance(self.failedInspectFolder, ClassError)
        assert isinstance(self.failedInspectFolder, FolderError)
        assert isinstance(self.failedInspectFolder, FolderEvent)
        assert isinstance(self.failedInspectFolder, ClassEvent)
        assert isinstance(self.failedInspectFolder, Error)
        assert isinstance(self.failedInspectFolder, Event)
        assert isinstance(self.failedInspectFolder, MainClass)
        assert isinstance(self.failedInspectFolder, Exception)

        assert self.failedInspectFolder.id == 1
        assert self.failedInspectFolder.accessorName == "testInspector"
        assert self.failedInspectFolder.accessType == "inspect"
        assert self.failedInspectFolder.targetId == 42
        assert self.failedInspectFolder.eventType == "folderAccessError"
        assert self.failedInspectFolder.event == "failed inspect folder"
        assert self.failedInspectFolder.eventCode == 500
        assert self.failedInspectFolder.classType == "FailedInspectFolder"
        assert self.failedInspectFolder.className == "FailedInspectFolder"
        assert self.failedInspectFolder.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedInspectFolder(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "inspect"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderAccessError"
        assert defaultErr.event == "failed inspect folder"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedInspectFolder"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedInspectFolder):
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
            FailedInspectFolder(accessorName=123)
        with self.assertRaises(TypeError):
            FailedInspectFolder(accessType=123)
        with self.assertRaises(TypeError):
            FailedInspectFolder(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedInspectFolder.to_dict()
        createdError = FailedInspectFolder.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedInspectFolder)
        assert isinstance(createdError, FolderAccessError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectFolder.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectFolder.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedInspectFolder.to_json()
        createdError = FailedInspectFolder.__init_from_json__(validJson)

        assert isinstance(createdError, FailedInspectFolder)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectFolder.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectFolder.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedInspectFolder.to_bytes()
        createdError = FailedInspectFolder.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedInspectFolder)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInspectFolder.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectFolder.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedInspectFolder.set_target_from_folder, self.failedInspectFolder.set_target_from_instance):
            self.failedInspectFolder.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedInspectFolder.targetId == 55
            assert self.failedInspectFolder.targetClassUuid == sourceFolder.uuid
            assert self.failedInspectFolder.targetClassName == "CustomFolder"
            assert self.failedInspectFolder.targetClassId == 12
            assert self.failedInspectFolder.targetClassCode == 0x120
            assert self.failedInspectFolder.targetFolderPath == sourceFolder.folderPath
            assert self.failedInspectFolder.targetFolderName == sourceFolder.folderName
            assert self.failedInspectFolder.targetFolderSize == sourceFolder.folderSize
            assert self.failedInspectFolder.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedInspectFolder.targetId == 55
            assert self.failedInspectFolder.targetFolderSize == sourceFolder.folderSize

        self.failedInspectFolder.lock()
        assert self.failedInspectFolder.set_target_from_folder(sourceFolder) == False
        assert self.failedInspectFolder.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedInspectFolder.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedInspectFolder(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedInspectFolder.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedInspectFolder.targetFolderPath == "data/updated"
        assert self.failedInspectFolder.targetFolderName == "updated"
        assert self.failedInspectFolder.targetFolderSize == 88
        assert self.failedInspectFolder.targetFolderFileCount == 8
        assert self.failedInspectFolder.targetId == 43
        assert self.failedInspectFolder.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedInspectFolder(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="folderAccessError_identity",
            event="failed inspect folder_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectFolder_identity",
            description="instance of failed inspect folder error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFolder_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed inspect folder error_identity",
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
                FailedInspectFolder.__init_from_dict__(instance.to_dict()),
                FailedInspectFolder.__init_from_json__(instance.to_json()),
                FailedInspectFolder.__init_from_bytes__(instance.to_bytes())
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
