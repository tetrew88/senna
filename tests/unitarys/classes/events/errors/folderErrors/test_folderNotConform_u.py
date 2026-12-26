"""extra import"""
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderNotConform import *

class Test_folderNotConform_u(unittest.TestCase):
    """
        testing class of the FolderNotConform

            attribute:
                folderNotConform: class to test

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
        self.folderNotConform = FolderNotConform(
            id=1,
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
            event="folder not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="FolderNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderNotConform, FolderNotConform)
        assert isinstance(self.folderNotConform, ClassNotConform)
        assert isinstance(self.folderNotConform, FolderError)
        assert isinstance(self.folderNotConform, FolderEvent)
        assert isinstance(self.folderNotConform, ClassError)
        assert isinstance(self.folderNotConform, ClassEvent)
        assert isinstance(self.folderNotConform, Error)
        assert isinstance(self.folderNotConform, Event)
        assert isinstance(self.folderNotConform, MainClass)
        assert isinstance(self.folderNotConform, Exception)

        assert self.folderNotConform.id == 1
        assert self.folderNotConform.targetId == 42
        assert self.folderNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.folderNotConform.eventType == "folderError"
        assert self.folderNotConform.event == "folder not conform"
        assert self.folderNotConform.eventCode == 422
        assert self.folderNotConform.classType == "FolderNotConform"
        assert self.folderNotConform.className == "FolderNotConform"
        assert self.folderNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderError"
        assert defaultErr.event == "folder not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "FolderNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderNotConform):
            raise defaultErr
        with self.assertRaises(ClassNotConform):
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
            FolderNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            FolderNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            FolderNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderNotConform.to_dict()
        createdError = FolderNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, FolderEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "folderError"
        assert createdError.event == "folder not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderNotConform.to_json()
        createdError = FolderNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, FolderNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, FolderError)
        assert createdError.eventType == "folderError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderNotConform.to_bytes()
        createdError = FolderNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderNotConform)
        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, FolderError)
        assert createdError.eventType == "folderError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderNotConform.set_target_from_folder, self.folderNotConform.set_target_from_instance):
            self.folderNotConform.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderNotConform.targetId == 55
            assert self.folderNotConform.targetClassUuid == sourceFolder.uuid
            assert self.folderNotConform.targetClassName == "CustomFolder"
            assert self.folderNotConform.targetClassId == 12
            assert self.folderNotConform.targetClassCode == 0x120
            assert self.folderNotConform.targetFolderPath == sourceFolder.folderPath
            assert self.folderNotConform.targetFolderName == sourceFolder.folderName
            assert self.folderNotConform.targetFolderSize == sourceFolder.folderSize
            assert self.folderNotConform.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderNotConform.targetId == 55
            assert self.folderNotConform.targetFolderSize == sourceFolder.folderSize

        self.folderNotConform.lock()
        assert self.folderNotConform.set_target_from_folder(sourceFolder) == False
        assert self.folderNotConform.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderNotConform.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderNotConform(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderNotConform.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderNotConform.targetFolderPath == "data/updated"
        assert self.folderNotConform.targetFolderName == "updated"
        assert self.folderNotConform.targetFolderSize == 88
        assert self.folderNotConform.targetFolderFileCount == 8
        assert self.folderNotConform.targetId == 43
        assert self.folderNotConform.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderNotConform(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderNotConform(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderNotConform(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderNotConform(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderNotConform, attrName, new=badValue):
                assert self.folderNotConform.check_attributes_conformity() == False
                assert self.folderNotConform.to_dict() == {}
                assert str(self.folderNotConform) == "class not conform"

        with patch.object(ClassNotConform, 'check_attributes_conformity', return_value=False):
            assert self.folderNotConform.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderNotConform)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    def test_target_folder_refusals(self):
        data = self.folderNotConform.to_dict()
        checksum = self.folderNotConform.checksum

        assert self.folderNotConform.update(False) == False
        assert self.folderNotConform.update({"unknownOnly": 123}) == False
        assert self.folderNotConform.from_dict(False) == False
        assert self.folderNotConform.from_dict({"bad": "dict"}) == False

        with patch.object(ClassNotConform, 'from_dict', return_value=False):
            assert self.folderNotConform.from_dict(data) == False

        with patch.object(ClassNotConform, 'to_dict', return_value=False):
            assert self.folderNotConform.to_dict() == {}

        assert self.folderNotConform.checksum == checksum

        self.folderNotConform.lock()
        checksum = self.folderNotConform.checksum
        assert self.folderNotConform.update({"targetFolderSize": 999}) == False
        assert self.folderNotConform.from_dict(data) == False
        assert self.folderNotConform.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderNotConform(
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
            event="folder not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FolderNotConform_identity",
            description="instance of folder not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder not conform error_identity",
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
                FolderNotConform.__init_from_dict__(instance.to_dict()),
                FolderNotConform.__init_from_json__(instance.to_json()),
                FolderNotConform.__init_from_bytes__(instance.to_bytes())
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
