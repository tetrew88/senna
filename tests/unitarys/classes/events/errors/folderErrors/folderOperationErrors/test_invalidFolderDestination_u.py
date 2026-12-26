"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.invalidFolderDestination import *

class Test_invalidFolderDestination_u(unittest.TestCase):
    """
        testing class of the InvalidFolderDestination

            attribute:
                invalidFolderDestination: class to test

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
        self.invalidFolderDestination = InvalidFolderDestination(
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
            event="invalid folder destination",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=400,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidFolderDestination",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidFolderDestination",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidFolderDestinationTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidFolderDestination, InvalidFolderDestination)
        assert isinstance(self.invalidFolderDestination, FolderOperationError)
        assert isinstance(self.invalidFolderDestination, FolderOperationEvent)
        assert isinstance(self.invalidFolderDestination, FolderError)
        assert isinstance(self.invalidFolderDestination, FolderEvent)
        assert isinstance(self.invalidFolderDestination, ClassError)
        assert isinstance(self.invalidFolderDestination, ClassEvent)
        assert isinstance(self.invalidFolderDestination, Error)
        assert isinstance(self.invalidFolderDestination, Event)
        assert isinstance(self.invalidFolderDestination, MainClass)
        assert isinstance(self.invalidFolderDestination, Exception)

        assert self.invalidFolderDestination.id == 1
        assert self.invalidFolderDestination.targetFolderPath == "data/reports"
        assert self.invalidFolderDestination.folderAction == "copy"
        assert self.invalidFolderDestination.targetId == 42
        assert self.invalidFolderDestination.eventType == "folderOperationError"
        assert self.invalidFolderDestination.event == "invalid folder destination"
        assert self.invalidFolderDestination.eventCode == 400
        assert self.invalidFolderDestination.classType == "InvalidFolderDestination"
        assert self.invalidFolderDestination.className == "InvalidFolderDestination"
        assert self.invalidFolderDestination.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidFolderDestination(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFolderPath == ""
        assert defaultErr.folderAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderOperationError"
        assert defaultErr.event == "invalid folder destination"
        assert defaultErr.eventCode == 400
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidFolderDestination"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidFolderDestination):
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
            InvalidFolderDestination(targetFolderPath=123)
        with self.assertRaises(TypeError):
            InvalidFolderDestination(folderAction=123)
        with self.assertRaises(TypeError):
            InvalidFolderDestination(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidFolderDestination.to_dict()
        createdError = InvalidFolderDestination.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidFolderDestination)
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
            InvalidFolderDestination.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidFolderDestination.__init_from_dict__({"targetFolderPath": "data/reports"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidFolderDestination.to_json()
        createdError = InvalidFolderDestination.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidFolderDestination)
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
            InvalidFolderDestination.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidFolderDestination.__init_from_json__(json.dumps({"targetFolderPath": "data/reports"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidFolderDestination.to_bytes()
        createdError = InvalidFolderDestination.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidFolderDestination)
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
            InvalidFolderDestination.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidFolderDestination.__init_from_bytes__(json.dumps({"targetFolderPath": "data/reports"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidFolderDestination.set_target_from_folder, self.invalidFolderDestination.set_target_from_instance):
            self.invalidFolderDestination.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.invalidFolderDestination.targetId == 55
            assert self.invalidFolderDestination.targetClassUuid == sourceFolder.uuid
            assert self.invalidFolderDestination.targetClassName == "CustomFolder"
            assert self.invalidFolderDestination.targetClassId == 12
            assert self.invalidFolderDestination.targetClassCode == 0x120
            assert self.invalidFolderDestination.targetFolderSize == sourceFolder.folderSize
            assert self.invalidFolderDestination.targetFolderPath == sourceFolder.folderPath
            assert self.invalidFolderDestination.targetFolderName == sourceFolder.folderName
            assert self.invalidFolderDestination.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FolderTool(id=9)) == False
            assert setTarget("not_a_folder") == False

        self.invalidFolderDestination.lock()
        assert self.invalidFolderDestination.set_target_from_folder(sourceFolder) == False
        assert self.invalidFolderDestination.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.invalidFolderDestination.to_dict()
        assert data["targetFolderSize"] == 100
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = InvalidFolderDestination(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.invalidFolderDestination.update({
            "targetFolderSize": 88,
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidFolderDestination.targetFolderSize == 88
        assert self.invalidFolderDestination.targetFolderPath == "data/updated"
        assert self.invalidFolderDestination.targetFolderName == "updated"
        assert self.invalidFolderDestination.targetFolderFileCount == 8
        assert self.invalidFolderDestination.targetId == 43
        assert self.invalidFolderDestination.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidFolderDestination(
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
            event="invalid folder destination_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="InvalidFolderDestination_identity",
            description="instance of invalid folder destination error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidFolderDestination_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid folder destination error_identity",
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
                InvalidFolderDestination.__init_from_dict__(instance.to_dict()),
                InvalidFolderDestination.__init_from_json__(instance.to_json()),
                InvalidFolderDestination.__init_from_bytes__(instance.to_bytes())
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
