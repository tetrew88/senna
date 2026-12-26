"""extra import"""
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderInactiveError import *

class Test_folderInactiveError_u(unittest.TestCase):
    """
        testing class of the FolderInactiveError

            attribute:
                folderInactiveError: class to test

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
        self.folderInactiveError = FolderInactiveError(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="folderStateError",
            event="folder inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderInactiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderInactiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderInactiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderInactiveError, FolderInactiveError)
        assert isinstance(self.folderInactiveError, FolderStateError)
        assert isinstance(self.folderInactiveError, ClassStateError)
        assert isinstance(self.folderInactiveError, ClassStateEvent)
        assert isinstance(self.folderInactiveError, ClassError)
        assert isinstance(self.folderInactiveError, FolderError)
        assert isinstance(self.folderInactiveError, FolderEvent)
        assert isinstance(self.folderInactiveError, ClassEvent)
        assert isinstance(self.folderInactiveError, Error)
        assert isinstance(self.folderInactiveError, Event)
        assert isinstance(self.folderInactiveError, MainClass)
        assert isinstance(self.folderInactiveError, Exception)

        assert self.folderInactiveError.id == 1
        assert self.folderInactiveError.stateName == "isActive"
        assert self.folderInactiveError.oldState == "False"
        assert self.folderInactiveError.newState == "True"
        assert self.folderInactiveError.targetId == 42
        assert self.folderInactiveError.eventType == "folderStateError"
        assert self.folderInactiveError.event == "folder inactive error"
        assert self.folderInactiveError.eventCode == 409
        assert self.folderInactiveError.classType == "FolderInactiveError"
        assert self.folderInactiveError.className == "FolderInactiveError"
        assert self.folderInactiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderInactiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderStateError"
        assert defaultErr.event == "folder inactive error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderInactiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderInactiveError):
            raise defaultErr
        with self.assertRaises(FolderStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FolderInactiveError(stateName=123)
        with self.assertRaises(TypeError):
            FolderInactiveError(oldState=123)
        with self.assertRaises(TypeError):
            FolderInactiveError(newState=123)
        with self.assertRaises(TypeError):
            FolderInactiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderInactiveError.to_dict()
        createdError = FolderInactiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderInactiveError)
        assert isinstance(createdError, FolderStateError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderInactiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderInactiveError.to_json()
        createdError = FolderInactiveError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderInactiveError)
        assert isinstance(createdError, FolderStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderInactiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderInactiveError.to_bytes()
        createdError = FolderInactiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderInactiveError)
        assert isinstance(createdError, FolderStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderInactiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderInactiveError.set_target_from_folder, self.folderInactiveError.set_target_from_instance):
            self.folderInactiveError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderInactiveError.targetId == 55
            assert self.folderInactiveError.targetClassUuid == sourceFolder.uuid
            assert self.folderInactiveError.targetClassName == "CustomFolder"
            assert self.folderInactiveError.targetClassId == 12
            assert self.folderInactiveError.targetClassCode == 0x120
            assert self.folderInactiveError.targetFolderPath == sourceFolder.folderPath
            assert self.folderInactiveError.targetFolderName == sourceFolder.folderName
            assert self.folderInactiveError.targetFolderSize == sourceFolder.folderSize
            assert self.folderInactiveError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderInactiveError.targetId == 55
            assert self.folderInactiveError.targetFolderSize == sourceFolder.folderSize

        self.folderInactiveError.lock()
        assert self.folderInactiveError.set_target_from_folder(sourceFolder) == False
        assert self.folderInactiveError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderInactiveError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderInactiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderInactiveError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderInactiveError.targetFolderPath == "data/updated"
        assert self.folderInactiveError.targetFolderName == "updated"
        assert self.folderInactiveError.targetFolderSize == 88
        assert self.folderInactiveError.targetFolderFileCount == 8
        assert self.folderInactiveError.targetId == 43
        assert self.folderInactiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderInactiveError(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="folderStateError_identity",
            event="folder inactive error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderInactiveError_identity",
            description="instance of folder inactive error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderInactiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder inactive error_identity",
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
                FolderInactiveError.__init_from_dict__(instance.to_dict()),
                FolderInactiveError.__init_from_json__(instance.to_json()),
                FolderInactiveError.__init_from_bytes__(instance.to_bytes())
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
