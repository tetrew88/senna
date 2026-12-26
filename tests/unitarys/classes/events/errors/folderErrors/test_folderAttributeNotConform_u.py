"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAttributeNotConform import *

class Test_folderAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the FolderAttributeNotConform

            attribute:
                folderAttributeNotConform: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_attributeName_conformity
                        check_expectedType_conformity
                        check_attributes_conformity
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderAttributeNotConform = FolderAttributeNotConform(
            id=1,
            attributeName="priority",
            expectedType="int",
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
            eventType="folderError",
            event="folder attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderAttributeNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderAttributeNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderAttributeNotConform, FolderAttributeNotConform)
        assert isinstance(self.folderAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.folderAttributeNotConform, FolderError)
        assert isinstance(self.folderAttributeNotConform, FolderEvent)
        assert isinstance(self.folderAttributeNotConform, ClassError)
        assert isinstance(self.folderAttributeNotConform, ClassEvent)
        assert isinstance(self.folderAttributeNotConform, Error)
        assert isinstance(self.folderAttributeNotConform, Event)
        assert isinstance(self.folderAttributeNotConform, MainClass)
        assert isinstance(self.folderAttributeNotConform, Exception)

        assert self.folderAttributeNotConform.attributeName == "priority"
        assert self.folderAttributeNotConform.expectedType == "int"
        assert self.folderAttributeNotConform.eventType == "folderError"
        assert self.folderAttributeNotConform.eventCode == 422
        assert self.folderAttributeNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderAttributeNotConform(readOnly=False)
        assert defaultErr.attributeName == ""
        assert defaultErr.expectedType == ""
        assert defaultErr.eventType == "folderError"
        assert defaultErr.event == "folder attribute not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.isConform == True

        with self.assertRaises(FolderAttributeNotConform):
            raise defaultErr
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultErr
        with self.assertRaises(FolderError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            FolderAttributeNotConform(attributeName=123)
        with self.assertRaises(TypeError):
            FolderAttributeNotConform(expectedType=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.folderAttributeNotConform.attributeName = "timeToLive"
        assert self.folderAttributeNotConform.attributeName == "timeToLive"
        with self.assertRaises(TypeError):
            self.folderAttributeNotConform.attributeName = 123

        self.folderAttributeNotConform.expectedType = "str"
        assert self.folderAttributeNotConform.expectedType == "str"
        with self.assertRaises(TypeError):
            self.folderAttributeNotConform.expectedType = 123

        self.folderAttributeNotConform.lock()
        with self.assertRaises(PermissionError):
            self.folderAttributeNotConform.attributeName = "id"
        with self.assertRaises(PermissionError):
            self.folderAttributeNotConform.expectedType = "bool"

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderAttributeNotConform.to_dict()
        createdError = FolderAttributeNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderAttributeNotConform)
        assert isinstance(createdError, ClassAttributeNotConform)
        assert isinstance(createdError, FolderError)
        assert createdError.attributeName == "priority"
        assert createdError.expectedType == "int"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderAttributeNotConform.__init_from_dict__({"attributeName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = FolderAttributeNotConform.__init_from_json__(self.folderAttributeNotConform.to_json())
        assert isinstance(createdError, FolderAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            FolderAttributeNotConform.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = FolderAttributeNotConform.__init_from_bytes__(self.folderAttributeNotConform.to_bytes())
        assert isinstance(createdError, FolderAttributeNotConform)
        assert createdError.attributeName == "priority"
        with self.assertRaises(TypeError):
            FolderAttributeNotConform.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_update_serialization_and_str(self):
        assert self.folderAttributeNotConform.check_attributeName_conformity() == True
        assert self.folderAttributeNotConform.check_expectedType_conformity() == True
        assert self.folderAttributeNotConform.check_attributes_conformity() == True

        assert self.folderAttributeNotConform.update({"attributeName": "tags", "expectedType": "list"}) == True
        assert self.folderAttributeNotConform.attributeName == "tags"
        assert self.folderAttributeNotConform.expectedType == "list"

        assert self.folderAttributeNotConform.update({"subEvent": "parentUpdated"}) == True
        assert self.folderAttributeNotConform.subEvent == "parentUpdated"

        exported = self.folderAttributeNotConform.to_dict()
        assert exported["attributeName"] == "tags"
        assert exported["expectedType"] == "list"

        rebuilt = FolderAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.folderAttributeNotConform
        assert rebuilt.from_dict({"attributeName": "only_one_key"}) == False

        assert "attributeName: tags" in str(self.folderAttributeNotConform)
        self.folderAttributeNotConform._attributeName = 123
        assert self.folderAttributeNotConform.check_attributeName_conformity() == False
        assert self.folderAttributeNotConform.check_attributes_conformity() == False
        assert str(self.folderAttributeNotConform) == "class not conform"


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

        for setTarget in (self.folderAttributeNotConform.set_target_from_folder, self.folderAttributeNotConform.set_target_from_instance):
            self.folderAttributeNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderAttributeNotConform.targetId == 55
            assert self.folderAttributeNotConform.targetClassUuid == sourceFolder.uuid
            assert self.folderAttributeNotConform.targetClassName == "CustomFolder"
            assert self.folderAttributeNotConform.targetClassId == 12
            assert self.folderAttributeNotConform.targetClassCode == 0x120
            assert self.folderAttributeNotConform.targetFolderPath == sourceFolder.folderPath
            assert self.folderAttributeNotConform.targetFolderName == sourceFolder.folderName
            assert self.folderAttributeNotConform.targetFolderSize == sourceFolder.folderSize
            assert self.folderAttributeNotConform.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderAttributeNotConform.targetId == 55
            assert self.folderAttributeNotConform.targetFolderSize == sourceFolder.folderSize

        self.folderAttributeNotConform.lock()
        assert self.folderAttributeNotConform.set_target_from_folder(sourceFolder) == False
        assert self.folderAttributeNotConform.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderAttributeNotConform.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderAttributeNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderAttributeNotConform.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderAttributeNotConform.targetFolderPath == "data/updated"
        assert self.folderAttributeNotConform.targetFolderName == "updated"
        assert self.folderAttributeNotConform.targetFolderSize == 88
        assert self.folderAttributeNotConform.targetFolderFileCount == 8
        assert self.folderAttributeNotConform.targetId == 43
        assert self.folderAttributeNotConform.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderAttributeNotConform(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderAttributeNotConform(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderAttributeNotConform(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderAttributeNotConform(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderAttributeNotConform, attrName, new=badValue):
                assert self.folderAttributeNotConform.check_attributes_conformity() == False
                assert self.folderAttributeNotConform.to_dict() == {}
                assert str(self.folderAttributeNotConform) == "class not conform"

        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.folderAttributeNotConform.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderAttributeNotConform)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ClassAttributeNotConform, 'check_attributes_conformity', return_value=False):
            assert self.folderAttributeNotConform.check_attributes_conformity() == False

        for attrName in ("attributeName", "expectedType"):
            with patch.object(self.folderAttributeNotConform, f"_{attrName}", new=123):
                assert getattr(self.folderAttributeNotConform, f"check_{attrName}_conformity")() == False
                assert self.folderAttributeNotConform.check_attributes_conformity() == False
                assert self.folderAttributeNotConform.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.folderAttributeNotConform.to_dict()
        checksum = self.folderAttributeNotConform.checksum

        assert self.folderAttributeNotConform.update(False) == False
        assert self.folderAttributeNotConform.update({"unknownOnly": 123}) == False
        assert self.folderAttributeNotConform.from_dict(False) == False

        with patch.object(ClassAttributeNotConform, 'from_dict', return_value=False):
            assert self.folderAttributeNotConform.from_dict(data) == False

        with patch.object(ClassAttributeNotConform, 'to_dict', return_value=False):
            assert self.folderAttributeNotConform.to_dict() == {}

        assert self.folderAttributeNotConform.checksum == checksum

        self.folderAttributeNotConform.lock()
        checksum = self.folderAttributeNotConform.checksum
        assert self.folderAttributeNotConform.update({"attributeName": "forged"}) == False
        assert self.folderAttributeNotConform.from_dict(data) == False
        assert self.folderAttributeNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderAttributeNotConform(
            attributeName="_identity",
            expectedType="_identity",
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
            eventType="folderError_identity",
            event="folder attribute not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderAttributeNotConform_identity",
            description="instance of folder attribute not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderAttributeNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder attribute not conform error_identity",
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
                FolderAttributeNotConform.__init_from_dict__(instance.to_dict()),
                FolderAttributeNotConform.__init_from_json__(instance.to_json()),
                FolderAttributeNotConform.__init_from_bytes__(instance.to_bytes())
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
