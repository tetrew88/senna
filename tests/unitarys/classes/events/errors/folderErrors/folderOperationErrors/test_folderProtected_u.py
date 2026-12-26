"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderProtected import *

class Test_folderProtected_u(unittest.TestCase):
    """
        testing class of the FolderProtected

            attribute:
                folderProtected: class to test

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
        self.folderProtected = FolderProtected(
            id=1,
            targetFolderPath="data/reports",
            folderAction="copy",
            targetFolderSize=100,
            targetFolderName="reports",
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderOperationError",
            event="folder protected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderProtected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderProtected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderProtectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderProtected, FolderProtected)
        assert isinstance(self.folderProtected, FolderOperationError)
        assert isinstance(self.folderProtected, FolderOperationEvent)
        assert isinstance(self.folderProtected, FolderError)
        assert isinstance(self.folderProtected, FolderEvent)
        assert isinstance(self.folderProtected, ClassError)
        assert isinstance(self.folderProtected, ClassEvent)
        assert isinstance(self.folderProtected, Error)
        assert isinstance(self.folderProtected, Event)
        assert isinstance(self.folderProtected, MainClass)
        assert isinstance(self.folderProtected, Exception)

        assert self.folderProtected.id == 1
        assert self.folderProtected.targetFolderPath == "data/reports"
        assert self.folderProtected.folderAction == "copy"
        assert self.folderProtected.targetId == 42
        assert self.folderProtected.eventType == "folderOperationError"
        assert self.folderProtected.event == "folder protected"
        assert self.folderProtected.eventCode == 403
        assert self.folderProtected.classType == "FolderProtected"
        assert self.folderProtected.className == "FolderProtected"
        assert self.folderProtected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderProtected(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFolderPath == ""
        assert defaultErr.folderAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderOperationError"
        assert defaultErr.event == "folder protected"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderProtected"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderProtected):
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
            FolderProtected(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderProtected(folderAction=123)
        with self.assertRaises(TypeError):
            FolderProtected(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderProtected.to_dict()
        createdError = FolderProtected.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderProtected)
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
        assert createdError.folderAction == "copy"
        assert createdError.eventType == "folderOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderProtected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderProtected.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderProtected.to_json()
        createdError = FolderProtected.__init_from_json__(validJson)

        assert isinstance(createdError, FolderProtected)
        assert isinstance(createdError, FolderOperationError)
        assert isinstance(createdError, FolderOperationEvent)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, FolderEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFolderPath == "data/reports"
        assert createdError.eventType == "folderOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderProtected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderProtected.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderProtected.to_bytes()
        createdError = FolderProtected.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderProtected)
        assert isinstance(createdError, FolderOperationError)
        assert isinstance(createdError, FolderOperationEvent)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, FolderEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFolderPath == "data/reports"
        assert createdError.eventType == "folderOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderProtected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderProtected.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderProtected.set_target_from_folder, self.folderProtected.set_target_from_instance):
            self.folderProtected.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderProtected.targetId == 55
            assert self.folderProtected.targetClassUuid == sourceFolder.uuid
            assert self.folderProtected.targetClassName == "CustomFolder"
            assert self.folderProtected.targetClassId == 12
            assert self.folderProtected.targetClassCode == 0x120
            assert self.folderProtected.targetFolderSize == sourceFolder.folderSize
            assert self.folderProtected.targetFolderPath == sourceFolder.folderPath
            assert self.folderProtected.targetFolderName == sourceFolder.folderName
            assert self.folderProtected.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderProtected.lock()
        assert self.folderProtected.set_target_from_folder(sourceFolder) == False
        assert self.folderProtected.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderProtected.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderProtected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderProtected.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderProtected.targetFolderSize == 88
        assert self.folderProtected.targetFolderPath == "data/updated"
        assert self.folderProtected.targetFolderName == "updated"
        assert self.folderProtected.targetFolderFileCount == 8
        assert self.folderProtected.targetId == 43
        assert self.folderProtected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderProtected(
            targetFolderPath="_identity",
            folderAction="_identity",
            targetFolderSize=1,
            targetFolderName="_identity",
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderOperationError_identity",
            event="folder protected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderProtected_identity",
            description="instance of folder protected error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderProtected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder protected error_identity",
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
                FolderProtected.__init_from_dict__(instance.to_dict()),
                FolderProtected.__init_from_json__(instance.to_json()),
                FolderProtected.__init_from_bytes__(instance.to_bytes())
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
