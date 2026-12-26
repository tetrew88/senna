"""extra import"""
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderStateError import *

class Test_folderStateError_u(unittest.TestCase):
    """
        testing class of the FolderStateError

            attribute:
                folderStateError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderStateError = FolderStateError(
            id=1,
            stateName="readOnly",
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
            event="folder state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="FolderStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderStateError, FolderStateError)
        assert isinstance(self.folderStateError, ClassStateError)
        assert isinstance(self.folderStateError, ClassStateEvent)
        assert isinstance(self.folderStateError, ClassError)
        assert isinstance(self.folderStateError, FolderError)
        assert isinstance(self.folderStateError, FolderEvent)
        assert isinstance(self.folderStateError, ClassEvent)
        assert isinstance(self.folderStateError, Error)
        assert isinstance(self.folderStateError, Event)
        assert isinstance(self.folderStateError, MainClass)
        assert isinstance(self.folderStateError, Exception)

        assert self.folderStateError.id == 1
        assert self.folderStateError.stateName == "readOnly"
        assert self.folderStateError.oldState == "True"
        assert self.folderStateError.newState == "False"
        assert self.folderStateError.targetId == 42
        assert self.folderStateError.eventType == "folderStateError"
        assert self.folderStateError.event == "folder state error"
        assert self.folderStateError.classType == "FolderStateError"
        assert self.folderStateError.className == "FolderStateError"
        assert self.folderStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderStateError"
        assert defaultErr.event == "folder state error"
        assert defaultErr.classType == "FolderStateError"
        assert defaultErr.isConform == True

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
            FolderStateError(stateName=123)
        with self.assertRaises(TypeError):
            FolderStateError(oldState=123)
        with self.assertRaises(TypeError):
            FolderStateError(newState=123)
        with self.assertRaises(TypeError):
            FolderStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderStateError.to_dict()
        createdError = FolderStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderStateError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderStateError.to_json()
        createdError = FolderStateError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderStateError)
        assert isinstance(createdError, FolderError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderStateError.to_bytes()
        createdError = FolderStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderStateError)
        assert isinstance(createdError, FolderError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "folderStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderStateError.set_target_from_folder, self.folderStateError.set_target_from_instance):
            self.folderStateError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderStateError.targetId == 55
            assert self.folderStateError.targetClassUuid == sourceFolder.uuid
            assert self.folderStateError.targetClassName == "CustomFolder"
            assert self.folderStateError.targetClassId == 12
            assert self.folderStateError.targetClassCode == 0x120
            assert self.folderStateError.targetFolderPath == sourceFolder.folderPath
            assert self.folderStateError.targetFolderName == sourceFolder.folderName
            assert self.folderStateError.targetFolderSize == sourceFolder.folderSize
            assert self.folderStateError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderStateError.targetId == 55
            assert self.folderStateError.targetFolderSize == sourceFolder.folderSize

        self.folderStateError.lock()
        assert self.folderStateError.set_target_from_folder(sourceFolder) == False
        assert self.folderStateError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderStateError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderStateError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderStateError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderStateError.targetFolderPath == "data/updated"
        assert self.folderStateError.targetFolderName == "updated"
        assert self.folderStateError.targetFolderSize == 88
        assert self.folderStateError.targetFolderFileCount == 8
        assert self.folderStateError.targetId == 43
        assert self.folderStateError.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderStateError(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderStateError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderStateError(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderStateError(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderStateError, attrName, new=badValue):
                assert self.folderStateError.check_attributes_conformity() == False
                assert self.folderStateError.to_dict() == {}
                assert str(self.folderStateError) == "class not conform"

        with patch.object(ClassStateError, 'check_attributes_conformity', return_value=False):
            assert self.folderStateError.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderStateError)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    def test_target_folder_refusals(self):
        data = self.folderStateError.to_dict()
        checksum = self.folderStateError.checksum

        assert self.folderStateError.update(False) == False
        assert self.folderStateError.update({"unknownOnly": 123}) == False
        assert self.folderStateError.from_dict(False) == False
        assert self.folderStateError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassStateError, 'from_dict', return_value=False):
            assert self.folderStateError.from_dict(data) == False

        with patch.object(ClassStateError, 'to_dict', return_value=False):
            assert self.folderStateError.to_dict() == {}

        assert self.folderStateError.checksum == checksum

        self.folderStateError.lock()
        checksum = self.folderStateError.checksum
        assert self.folderStateError.update({"targetFolderSize": 999}) == False
        assert self.folderStateError.from_dict(data) == False
        assert self.folderStateError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderStateError(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="folder state error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderStateError_identity",
            description="instance of folder state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderStateError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all folder state error of the core_identity",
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
                FolderStateError.__init_from_dict__(instance.to_dict()),
                FolderStateError.__init_from_json__(instance.to_json()),
                FolderStateError.__init_from_bytes__(instance.to_bytes())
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
