"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderNotFound import *

class Test_folderNotFound_u(unittest.TestCase):
    """
        testing class of the FolderNotFound

            attribute:
                folderNotFound: class to test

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
        self.folderNotFound = FolderNotFound(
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
            event="folder not found",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderNotFound",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderNotFound",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderNotFoundTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderNotFound, FolderNotFound)
        assert isinstance(self.folderNotFound, FolderOperationError)
        assert isinstance(self.folderNotFound, FolderOperationEvent)
        assert isinstance(self.folderNotFound, FolderError)
        assert isinstance(self.folderNotFound, FolderEvent)
        assert isinstance(self.folderNotFound, ClassError)
        assert isinstance(self.folderNotFound, ClassEvent)
        assert isinstance(self.folderNotFound, Error)
        assert isinstance(self.folderNotFound, Event)
        assert isinstance(self.folderNotFound, MainClass)
        assert isinstance(self.folderNotFound, Exception)

        assert self.folderNotFound.id == 1
        assert self.folderNotFound.targetFolderPath == "data/reports"
        assert self.folderNotFound.folderAction == "copy"
        assert self.folderNotFound.targetId == 42
        assert self.folderNotFound.eventType == "folderOperationError"
        assert self.folderNotFound.event == "folder not found"
        assert self.folderNotFound.eventCode == 404
        assert self.folderNotFound.classType == "FolderNotFound"
        assert self.folderNotFound.className == "FolderNotFound"
        assert self.folderNotFound.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderNotFound(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFolderPath == ""
        assert defaultErr.folderAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderOperationError"
        assert defaultErr.event == "folder not found"
        assert defaultErr.eventCode == 404
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderNotFound"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderNotFound):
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
            FolderNotFound(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderNotFound(folderAction=123)
        with self.assertRaises(TypeError):
            FolderNotFound(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderNotFound.to_dict()
        createdError = FolderNotFound.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderNotFound)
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
            FolderNotFound.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderNotFound.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderNotFound.to_json()
        createdError = FolderNotFound.__init_from_json__(validJson)

        assert isinstance(createdError, FolderNotFound)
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
            FolderNotFound.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderNotFound.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderNotFound.to_bytes()
        createdError = FolderNotFound.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderNotFound)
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
            FolderNotFound.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderNotFound.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderNotFound.set_target_from_folder, self.folderNotFound.set_target_from_instance):
            self.folderNotFound.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderNotFound.targetId == 55
            assert self.folderNotFound.targetClassUuid == sourceFolder.uuid
            assert self.folderNotFound.targetClassName == "CustomFolder"
            assert self.folderNotFound.targetClassId == 12
            assert self.folderNotFound.targetClassCode == 0x120
            assert self.folderNotFound.targetFolderSize == sourceFolder.folderSize
            assert self.folderNotFound.targetFolderPath == sourceFolder.folderPath
            assert self.folderNotFound.targetFolderName == sourceFolder.folderName
            assert self.folderNotFound.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderNotFound.lock()
        assert self.folderNotFound.set_target_from_folder(sourceFolder) == False
        assert self.folderNotFound.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderNotFound.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderNotFound(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderNotFound.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderNotFound.targetFolderSize == 88
        assert self.folderNotFound.targetFolderPath == "data/updated"
        assert self.folderNotFound.targetFolderName == "updated"
        assert self.folderNotFound.targetFolderFileCount == 8
        assert self.folderNotFound.targetId == 43
        assert self.folderNotFound.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderNotFound(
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
            event="folder not found_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderNotFound_identity",
            description="instance of folder not found error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderNotFound_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder not found error_identity",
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
                FolderNotFound.__init_from_dict__(instance.to_dict()),
                FolderNotFound.__init_from_json__(instance.to_json()),
                FolderNotFound.__init_from_bytes__(instance.to_bytes())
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
