"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.folderTagsError import *

class Test_folderTagsError_u(unittest.TestCase):
    """
        testing class of the FolderTagsError

            attribute:
                folderTagsError: class to test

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
        self.folderTagsError = FolderTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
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
            eventType="folderTagsError",
            event="folder tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTagsError, FolderTagsError)
        assert isinstance(self.folderTagsError, ClassTagsError)
        assert isinstance(self.folderTagsError, ClassTagsEvent)
        assert isinstance(self.folderTagsError, ClassError)
        assert isinstance(self.folderTagsError, FolderError)
        assert isinstance(self.folderTagsError, FolderEvent)
        assert isinstance(self.folderTagsError, ClassEvent)
        assert isinstance(self.folderTagsError, Error)
        assert isinstance(self.folderTagsError, Event)
        assert isinstance(self.folderTagsError, MainClass)
        assert isinstance(self.folderTagsError, Exception)

        assert self.folderTagsError.id == 1
        assert self.folderTagsError.tagAction == "add"
        assert self.folderTagsError.targetTag == "critical"
        assert self.folderTagsError.targetId == 42
        assert self.folderTagsError.eventType == "folderTagsError"
        assert self.folderTagsError.event == "folder tags error"
        assert self.folderTagsError.eventCode == 500
        assert self.folderTagsError.classType == "FolderTagsError"
        assert self.folderTagsError.className == "FolderTagsError"
        assert self.folderTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderTagsError"
        assert defaultErr.event == "folder tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            FolderTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            FolderTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            FolderTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTagsError.to_dict()
        createdError = FolderTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderTagsError)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "folderTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTagsError.to_json()
        createdError = FolderTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderTagsError)
        assert isinstance(createdError, FolderError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "folderTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTagsError.to_bytes()
        createdError = FolderTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderTagsError)
        assert isinstance(createdError, FolderError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "folderTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderTagsError.set_target_from_folder, self.folderTagsError.set_target_from_instance):
            self.folderTagsError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTagsError.targetId == 55
            assert self.folderTagsError.targetClassUuid == sourceFolder.uuid
            assert self.folderTagsError.targetClassName == "CustomFolder"
            assert self.folderTagsError.targetClassId == 12
            assert self.folderTagsError.targetClassCode == 0x120
            assert self.folderTagsError.targetFolderPath == sourceFolder.folderPath
            assert self.folderTagsError.targetFolderName == sourceFolder.folderName
            assert self.folderTagsError.targetFolderSize == sourceFolder.folderSize
            assert self.folderTagsError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTagsError.targetId == 55
            assert self.folderTagsError.targetFolderSize == sourceFolder.folderSize

        self.folderTagsError.lock()
        assert self.folderTagsError.set_target_from_folder(sourceFolder) == False
        assert self.folderTagsError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTagsError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTagsError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTagsError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTagsError.targetFolderPath == "data/updated"
        assert self.folderTagsError.targetFolderName == "updated"
        assert self.folderTagsError.targetFolderSize == 88
        assert self.folderTagsError.targetFolderFileCount == 8
        assert self.folderTagsError.targetId == 43
        assert self.folderTagsError.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderTagsError(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderTagsError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderTagsError(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderTagsError(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderTagsError, attrName, new=badValue):
                assert self.folderTagsError.check_attributes_conformity() == False
                assert self.folderTagsError.to_dict() == {}
                assert str(self.folderTagsError) == "class not conform"

        with patch.object(ClassTagsError, 'check_attributes_conformity', return_value=False):
            assert self.folderTagsError.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderTagsError)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    def test_target_folder_refusals(self):
        data = self.folderTagsError.to_dict()
        checksum = self.folderTagsError.checksum

        assert self.folderTagsError.update(False) == False
        assert self.folderTagsError.update({"unknownOnly": 123}) == False
        assert self.folderTagsError.from_dict(False) == False
        assert self.folderTagsError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassTagsError, 'from_dict', return_value=False):
            assert self.folderTagsError.from_dict(data) == False

        with patch.object(ClassTagsError, 'to_dict', return_value=False):
            assert self.folderTagsError.to_dict() == {}

        assert self.folderTagsError.checksum == checksum

        self.folderTagsError.lock()
        checksum = self.folderTagsError.checksum
        assert self.folderTagsError.update({"targetFolderSize": 999}) == False
        assert self.folderTagsError.from_dict(data) == False
        assert self.folderTagsError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTagsError(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="folderTagsError_identity",
            event="folder tags error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderTagsError_identity",
            description="instance of folder tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTagsError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all folder tags error of the core_identity",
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
                FolderTagsError.__init_from_dict__(instance.to_dict()),
                FolderTagsError.__init_from_json__(instance.to_json()),
                FolderTagsError.__init_from_bytes__(instance.to_bytes())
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
