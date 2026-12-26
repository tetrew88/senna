"""extra import"""
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedDisableFolder import *

class Test_failedDisableFolder_u(unittest.TestCase):
    """
        testing class of the FailedDisableFolder

            attribute:
                failedDisableFolder: class to test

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
        self.failedDisableFolder = FailedDisableFolder(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            event="failed disable folder",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDisableFolder",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDisableFolder",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDisableFolderTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDisableFolder, FailedDisableFolder)
        assert isinstance(self.failedDisableFolder, FolderStateError)
        assert isinstance(self.failedDisableFolder, ClassStateError)
        assert isinstance(self.failedDisableFolder, ClassStateEvent)
        assert isinstance(self.failedDisableFolder, ClassError)
        assert isinstance(self.failedDisableFolder, FolderError)
        assert isinstance(self.failedDisableFolder, FolderEvent)
        assert isinstance(self.failedDisableFolder, ClassEvent)
        assert isinstance(self.failedDisableFolder, Error)
        assert isinstance(self.failedDisableFolder, Event)
        assert isinstance(self.failedDisableFolder, MainClass)
        assert isinstance(self.failedDisableFolder, Exception)

        assert self.failedDisableFolder.id == 1
        assert self.failedDisableFolder.stateName == "isActive"
        assert self.failedDisableFolder.oldState == "True"
        assert self.failedDisableFolder.newState == "False"
        assert self.failedDisableFolder.targetId == 42
        assert self.failedDisableFolder.eventType == "folderStateError"
        assert self.failedDisableFolder.event == "failed disable folder"
        assert self.failedDisableFolder.eventCode == 500
        assert self.failedDisableFolder.classType == "FailedDisableFolder"
        assert self.failedDisableFolder.className == "FailedDisableFolder"
        assert self.failedDisableFolder.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDisableFolder(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderStateError"
        assert defaultErr.event == "failed disable folder"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDisableFolder"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDisableFolder):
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
            FailedDisableFolder(stateName=123)
        with self.assertRaises(TypeError):
            FailedDisableFolder(oldState=123)
        with self.assertRaises(TypeError):
            FailedDisableFolder(newState=123)
        with self.assertRaises(TypeError):
            FailedDisableFolder(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDisableFolder.to_dict()
        createdError = FailedDisableFolder.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDisableFolder)
        assert isinstance(createdError, FolderStateError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableFolder.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableFolder.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDisableFolder.to_json()
        createdError = FailedDisableFolder.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDisableFolder)
        assert isinstance(createdError, FolderStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableFolder.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableFolder.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDisableFolder.to_bytes()
        createdError = FailedDisableFolder.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDisableFolder)
        assert isinstance(createdError, FolderStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableFolder.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableFolder.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDisableFolder.set_target_from_folder, self.failedDisableFolder.set_target_from_instance):
            self.failedDisableFolder.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.failedDisableFolder.targetId == 55
            assert self.failedDisableFolder.targetClassUuid == sourceFolder.uuid
            assert self.failedDisableFolder.targetClassName == "CustomFolder"
            assert self.failedDisableFolder.targetClassId == 12
            assert self.failedDisableFolder.targetClassCode == 0x120
            assert self.failedDisableFolder.targetFolderPath == sourceFolder.folderPath
            assert self.failedDisableFolder.targetFolderName == sourceFolder.folderName
            assert self.failedDisableFolder.targetFolderSize == sourceFolder.folderSize
            assert self.failedDisableFolder.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.failedDisableFolder.targetId == 55
            assert self.failedDisableFolder.targetFolderSize == sourceFolder.folderSize

        self.failedDisableFolder.lock()
        assert self.failedDisableFolder.set_target_from_folder(sourceFolder) == False
        assert self.failedDisableFolder.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.failedDisableFolder.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FailedDisableFolder(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.failedDisableFolder.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedDisableFolder.targetFolderPath == "data/updated"
        assert self.failedDisableFolder.targetFolderName == "updated"
        assert self.failedDisableFolder.targetFolderSize == 88
        assert self.failedDisableFolder.targetFolderFileCount == 8
        assert self.failedDisableFolder.targetId == 43
        assert self.failedDisableFolder.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDisableFolder(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="failed disable folder_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDisableFolder_identity",
            description="instance of failed disable folder error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDisableFolder_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed disable folder error_identity",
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
                FailedDisableFolder.__init_from_dict__(instance.to_dict()),
                FailedDisableFolder.__init_from_json__(instance.to_json()),
                FailedDisableFolder.__init_from_bytes__(instance.to_bytes())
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
