"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderOperationError import *

class Test_folderOperationError_u(unittest.TestCase):
    """
        testing class of the FolderOperationError

            attribute:
                folderOperationError: class to test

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
        self.folderOperationError = FolderOperationError(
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
            event="folder operation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderOperationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderOperationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderOperationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderOperationError, FolderOperationError)
        assert isinstance(self.folderOperationError, FolderOperationEvent)
        assert isinstance(self.folderOperationError, FolderError)
        assert isinstance(self.folderOperationError, FolderEvent)
        assert isinstance(self.folderOperationError, ClassError)
        assert isinstance(self.folderOperationError, ClassEvent)
        assert isinstance(self.folderOperationError, Error)
        assert isinstance(self.folderOperationError, Event)
        assert isinstance(self.folderOperationError, MainClass)
        assert isinstance(self.folderOperationError, Exception)

        assert self.folderOperationError.id == 1
        assert self.folderOperationError.targetFolderPath == "data/reports"
        assert self.folderOperationError.folderAction == "copy"
        assert self.folderOperationError.targetId == 42
        assert self.folderOperationError.eventType == "folderOperationError"
        assert self.folderOperationError.event == "folder operation error"
        assert self.folderOperationError.eventCode == 500
        assert self.folderOperationError.classType == "FolderOperationError"
        assert self.folderOperationError.className == "FolderOperationError"
        assert self.folderOperationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderOperationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFolderPath == ""
        assert defaultErr.folderAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderOperationError"
        assert defaultErr.event == "folder operation error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "FolderOperationError"
        assert defaultErr.isConform == True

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
            FolderOperationError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderOperationError(folderAction=123)
        with self.assertRaises(TypeError):
            FolderOperationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderOperationError.to_dict()
        createdError = FolderOperationError.__init_from_dict__(validDict)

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
            FolderOperationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderOperationError.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderOperationError.to_json()
        createdError = FolderOperationError.__init_from_json__(validJson)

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
            FolderOperationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderOperationError.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderOperationError.to_bytes()
        createdError = FolderOperationError.__init_from_bytes__(validBytes)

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
            FolderOperationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderOperationError.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderOperationError.set_target_from_folder, self.folderOperationError.set_target_from_instance):
            self.folderOperationError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderOperationError.targetId == 55
            assert self.folderOperationError.targetClassUuid == sourceFolder.uuid
            assert self.folderOperationError.targetClassName == "CustomFolder"
            assert self.folderOperationError.targetClassId == 12
            assert self.folderOperationError.targetClassCode == 0x120
            assert self.folderOperationError.targetFolderSize == sourceFolder.folderSize
            assert self.folderOperationError.targetFolderPath == sourceFolder.folderPath
            assert self.folderOperationError.targetFolderName == sourceFolder.folderName
            assert self.folderOperationError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderOperationError.lock()
        assert self.folderOperationError.set_target_from_folder(sourceFolder) == False
        assert self.folderOperationError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderOperationError.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderOperationError.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderOperationError.targetFolderSize == 88
        assert self.folderOperationError.targetFolderPath == "data/updated"
        assert self.folderOperationError.targetFolderName == "updated"
        assert self.folderOperationError.targetFolderFileCount == 8
        assert self.folderOperationError.targetId == 43
        assert self.folderOperationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderOperationError(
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
            event="folder operation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderOperationError_identity",
            description="instance of folder operation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderOperationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder operation error_identity",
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
                FolderOperationError.__init_from_dict__(instance.to_dict()),
                FolderOperationError.__init_from_json__(instance.to_json()),
                FolderOperationError.__init_from_bytes__(instance.to_bytes())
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
