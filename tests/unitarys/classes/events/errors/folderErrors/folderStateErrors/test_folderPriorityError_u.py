"""extra import"""
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderPriorityError import *

class Test_folderPriorityError_u(unittest.TestCase):
    """
        testing class of the FolderPriorityError

            attribute:
                folderPriorityError: class to test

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
        self.folderPriorityError = FolderPriorityError(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="folder priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderPriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderPriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderPriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderPriorityError, FolderPriorityError)
        assert isinstance(self.folderPriorityError, FolderStateError)
        assert isinstance(self.folderPriorityError, ClassStateError)
        assert isinstance(self.folderPriorityError, ClassStateEvent)
        assert isinstance(self.folderPriorityError, ClassError)
        assert isinstance(self.folderPriorityError, FolderError)
        assert isinstance(self.folderPriorityError, FolderEvent)
        assert isinstance(self.folderPriorityError, ClassEvent)
        assert isinstance(self.folderPriorityError, Error)
        assert isinstance(self.folderPriorityError, Event)
        assert isinstance(self.folderPriorityError, MainClass)
        assert isinstance(self.folderPriorityError, Exception)

        assert self.folderPriorityError.id == 1
        assert self.folderPriorityError.stateName == "priority"
        assert self.folderPriorityError.oldState == "1"
        assert self.folderPriorityError.newState == "3"
        assert self.folderPriorityError.targetId == 42
        assert self.folderPriorityError.eventType == "folderStateError"
        assert self.folderPriorityError.event == "folder priority error"
        assert self.folderPriorityError.eventCode == 403
        assert self.folderPriorityError.classType == "FolderPriorityError"
        assert self.folderPriorityError.className == "FolderPriorityError"
        assert self.folderPriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderPriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderStateError"
        assert defaultErr.event == "folder priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderPriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderPriorityError):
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
            FolderPriorityError(stateName=123)
        with self.assertRaises(TypeError):
            FolderPriorityError(oldState=123)
        with self.assertRaises(TypeError):
            FolderPriorityError(newState=123)
        with self.assertRaises(TypeError):
            FolderPriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderPriorityError.to_dict()
        createdError = FolderPriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderPriorityError)
        assert isinstance(createdError, FolderStateError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderPriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderPriorityError.to_json()
        createdError = FolderPriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderPriorityError)
        assert isinstance(createdError, FolderStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderPriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderPriorityError.to_bytes()
        createdError = FolderPriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderPriorityError)
        assert isinstance(createdError, FolderStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderPriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderPriorityError.set_target_from_folder, self.folderPriorityError.set_target_from_instance):
            self.folderPriorityError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderPriorityError.targetId == 55
            assert self.folderPriorityError.targetClassUuid == sourceFolder.uuid
            assert self.folderPriorityError.targetClassName == "CustomFolder"
            assert self.folderPriorityError.targetClassId == 12
            assert self.folderPriorityError.targetClassCode == 0x120
            assert self.folderPriorityError.targetFolderPath == sourceFolder.folderPath
            assert self.folderPriorityError.targetFolderName == sourceFolder.folderName
            assert self.folderPriorityError.targetFolderSize == sourceFolder.folderSize
            assert self.folderPriorityError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderPriorityError.targetId == 55
            assert self.folderPriorityError.targetFolderSize == sourceFolder.folderSize

        self.folderPriorityError.lock()
        assert self.folderPriorityError.set_target_from_folder(sourceFolder) == False
        assert self.folderPriorityError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderPriorityError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderPriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderPriorityError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderPriorityError.targetFolderPath == "data/updated"
        assert self.folderPriorityError.targetFolderName == "updated"
        assert self.folderPriorityError.targetFolderSize == 88
        assert self.folderPriorityError.targetFolderFileCount == 8
        assert self.folderPriorityError.targetId == 43
        assert self.folderPriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderPriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="folder priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderPriorityError_identity",
            description="instance of folder priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderPriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder priority error_identity",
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
                FolderPriorityError.__init_from_dict__(instance.to_dict()),
                FolderPriorityError.__init_from_json__(instance.to_json()),
                FolderPriorityError.__init_from_bytes__(instance.to_bytes())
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
