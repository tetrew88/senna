"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderMetadataErrors.folderMetadataError import *

class Test_folderMetadataError_u(unittest.TestCase):
    """
        testing class of the FolderMetadataError

            attribute:
                folderMetadataError: class to test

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
        self.folderMetadataError = FolderMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="folderMetadataError",
            event="folder metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderMetadataError, FolderMetadataError)
        assert isinstance(self.folderMetadataError, ClassMetadataError)
        assert isinstance(self.folderMetadataError, ClassMetadataEvent)
        assert isinstance(self.folderMetadataError, ClassError)
        assert isinstance(self.folderMetadataError, FolderError)
        assert isinstance(self.folderMetadataError, FolderEvent)
        assert isinstance(self.folderMetadataError, ClassEvent)
        assert isinstance(self.folderMetadataError, Error)
        assert isinstance(self.folderMetadataError, Event)
        assert isinstance(self.folderMetadataError, MainClass)
        assert isinstance(self.folderMetadataError, Exception)

        assert self.folderMetadataError.id == 1
        assert self.folderMetadataError.metadataField == "description"
        assert self.folderMetadataError.modifiedKeys == ["description"]
        assert self.folderMetadataError.targetId == 42
        assert self.folderMetadataError.eventType == "folderMetadataError"
        assert self.folderMetadataError.event == "folder metadata error"
        assert self.folderMetadataError.eventCode == 500
        assert self.folderMetadataError.classType == "FolderMetadataError"
        assert self.folderMetadataError.className == "FolderMetadataError"
        assert self.folderMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderMetadataError"
        assert defaultErr.event == "folder metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FolderMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FolderMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            FolderMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FolderMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderMetadataError.to_dict()
        createdError = FolderMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "folderMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderMetadataError.to_json()
        createdError = FolderMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, FolderMetadataError)
        assert isinstance(createdError, FolderError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "folderMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderMetadataError.to_bytes()
        createdError = FolderMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderMetadataError)
        assert isinstance(createdError, FolderError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "folderMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderMetadataError.set_target_from_folder, self.folderMetadataError.set_target_from_instance):
            self.folderMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderMetadataError.targetId == 55
            assert self.folderMetadataError.targetClassUuid == sourceFolder.uuid
            assert self.folderMetadataError.targetClassName == "CustomFolder"
            assert self.folderMetadataError.targetClassId == 12
            assert self.folderMetadataError.targetClassCode == 0x120
            assert self.folderMetadataError.targetFolderPath == sourceFolder.folderPath
            assert self.folderMetadataError.targetFolderName == sourceFolder.folderName
            assert self.folderMetadataError.targetFolderSize == sourceFolder.folderSize
            assert self.folderMetadataError.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderMetadataError.targetId == 55
            assert self.folderMetadataError.targetFolderSize == sourceFolder.folderSize

        self.folderMetadataError.lock()
        assert self.folderMetadataError.set_target_from_folder(sourceFolder) == False
        assert self.folderMetadataError.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderMetadataError.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderMetadataError.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderMetadataError.targetFolderPath == "data/updated"
        assert self.folderMetadataError.targetFolderName == "updated"
        assert self.folderMetadataError.targetFolderSize == 88
        assert self.folderMetadataError.targetFolderFileCount == 8
        assert self.folderMetadataError.targetId == 43
        assert self.folderMetadataError.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderMetadataError(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderMetadataError(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderMetadataError(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderMetadataError(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderMetadataError, attrName, new=badValue):
                assert self.folderMetadataError.check_attributes_conformity() == False
                assert self.folderMetadataError.to_dict() == {}
                assert str(self.folderMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.folderMetadataError.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderMetadataError)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    def test_target_folder_refusals(self):
        data = self.folderMetadataError.to_dict()
        checksum = self.folderMetadataError.checksum

        assert self.folderMetadataError.update(False) == False
        assert self.folderMetadataError.update({"unknownOnly": 123}) == False
        assert self.folderMetadataError.from_dict(False) == False
        assert self.folderMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassMetadataError, 'from_dict', return_value=False):
            assert self.folderMetadataError.from_dict(data) == False

        with patch.object(ClassMetadataError, 'to_dict', return_value=False):
            assert self.folderMetadataError.to_dict() == {}

        assert self.folderMetadataError.checksum == checksum

        self.folderMetadataError.lock()
        checksum = self.folderMetadataError.checksum
        assert self.folderMetadataError.update({"targetFolderSize": 999}) == False
        assert self.folderMetadataError.from_dict(data) == False
        assert self.folderMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="folderMetadataError_identity",
            event="folder metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderMetadataError_identity",
            description="instance of folder metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all folder metadata error of the core_identity",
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
                FolderMetadataError.__init_from_dict__(instance.to_dict()),
                FolderMetadataError.__init_from_json__(instance.to_json()),
                FolderMetadataError.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
