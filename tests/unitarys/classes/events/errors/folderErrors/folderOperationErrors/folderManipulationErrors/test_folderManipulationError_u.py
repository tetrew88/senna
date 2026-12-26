"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderManipulationErrors.folderManipulationError import *

class Test_folderManipulationError_u(unittest.TestCase):
    """
        testing class of the FolderManipulationError

            attribute:
                folderManipulationError: class to test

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
        self.folderManipulationError = FolderManipulationError(
            id=1,
            targetFolderPath="data/reports",
            folderAction="move",
            destinationPath="data/archive/reports",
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
            event="folder manipulation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderManipulationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderManipulationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderManipulationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderManipulationError, FolderManipulationError)
        assert isinstance(self.folderManipulationError, FolderManipulationEvent)
        assert isinstance(self.folderManipulationError, FolderOperationError)
        assert isinstance(self.folderManipulationError, FolderOperationEvent)
        assert isinstance(self.folderManipulationError, FolderError)
        assert isinstance(self.folderManipulationError, FolderEvent)
        assert isinstance(self.folderManipulationError, ClassError)
        assert isinstance(self.folderManipulationError, ClassEvent)
        assert isinstance(self.folderManipulationError, Error)
        assert isinstance(self.folderManipulationError, Event)
        assert isinstance(self.folderManipulationError, MainClass)
        assert isinstance(self.folderManipulationError, Exception)

        assert self.folderManipulationError.id == 1
        assert self.folderManipulationError.targetFolderPath == "data/reports"
        assert self.folderManipulationError.folderAction == "move"
        assert self.folderManipulationError.destinationPath == "data/archive/reports"
        assert self.folderManipulationError.targetId == 42
        assert self.folderManipulationError.eventType == "folderManipulationError"
        assert self.folderManipulationError.event == "folder manipulation error"
        assert self.folderManipulationError.eventCode == 500
        assert self.folderManipulationError.classType == "FolderManipulationError"
        assert self.folderManipulationError.className == "FolderManipulationError"
        assert self.folderManipulationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderManipulationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFolderPath == ""
        assert defaultErr.folderAction == ""
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderManipulationError"
        assert defaultErr.event == "folder manipulation error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderManipulationError"
        assert defaultErr.isConform == True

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
            FolderManipulationError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderManipulationError(folderAction=123)
        with self.assertRaises(TypeError):
            FolderManipulationError(destinationPath=123)
        with self.assertRaises(TypeError):
            FolderManipulationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderManipulationError.to_dict()
        createdError = FolderManipulationError.__init_from_dict__(validDict)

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
        assert createdError.folderAction == "move"
        assert createdError.destinationPath == "data/archive/reports"
        assert createdError.eventType == "folderManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderManipulationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderManipulationError.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderManipulationError.to_json()
        createdError = FolderManipulationError.__init_from_json__(validJson)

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
            FolderManipulationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderManipulationError.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderManipulationError.to_bytes()
        createdError = FolderManipulationError.__init_from_bytes__(validBytes)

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
            FolderManipulationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderManipulationError.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderManipulationError.set_target_from_folder, self.folderManipulationError.set_target_from_instance):
            self.folderManipulationError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderManipulationError.targetId == 55
            assert self.folderManipulationError.targetClassUuid == sourceFolder.uuid
            assert self.folderManipulationError.targetClassName == "CustomFolder"
            assert self.folderManipulationError.targetClassId == 12
            assert self.folderManipulationError.targetClassCode == 0x120
            assert self.folderManipulationError.targetFolderSize == sourceFolder.folderSize
            assert self.folderManipulationError.targetFolderPath == sourceFolder.folderPath
            assert self.folderManipulationError.targetFolderName == sourceFolder.folderName
            assert self.folderManipulationError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.folderManipulationError.lock()
        assert self.folderManipulationError.set_target_from_folder(sourceFolder) == False
        assert self.folderManipulationError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderManipulationError.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderManipulationError.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderManipulationError.targetFolderSize == 88
        assert self.folderManipulationError.targetFolderPath == "data/updated"
        assert self.folderManipulationError.targetFolderName == "updated"
        assert self.folderManipulationError.targetFolderFileCount == 8
        assert self.folderManipulationError.targetId == 43
        assert self.folderManipulationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderManipulationError(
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
            event="folder manipulation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderManipulationError_identity",
            description="instance of folder manipulation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderManipulationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder manipulation error_identity",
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
                FolderManipulationError.__init_from_dict__(instance.to_dict()),
                FolderManipulationError.__init_from_json__(instance.to_json()),
                FolderManipulationError.__init_from_bytes__(instance.to_bytes())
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
