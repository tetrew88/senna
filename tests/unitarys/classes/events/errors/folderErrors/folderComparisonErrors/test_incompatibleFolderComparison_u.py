"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.incompatibleFolderComparison import *

class Test_incompatibleFolderComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleFolderComparison

            attribute:
                incompatibleFolderComparison: class to test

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
        self.incompatibleFolderComparison = IncompatibleFolderComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetFolder",
            comparedClassId=20,
            comparedClassCode=0x200,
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
            eventType="folderComparisonError",
            event="incompatible folder comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleFolderComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleFolderComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["incompatibleFolderComparisonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.incompatibleFolderComparison, IncompatibleFolderComparison)
        assert isinstance(self.incompatibleFolderComparison, FolderComparisonError)
        assert isinstance(self.incompatibleFolderComparison, ClassComparisonError)
        assert isinstance(self.incompatibleFolderComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleFolderComparison, ClassError)
        assert isinstance(self.incompatibleFolderComparison, FolderError)
        assert isinstance(self.incompatibleFolderComparison, FolderEvent)
        assert isinstance(self.incompatibleFolderComparison, ClassEvent)
        assert isinstance(self.incompatibleFolderComparison, Error)
        assert isinstance(self.incompatibleFolderComparison, Event)
        assert isinstance(self.incompatibleFolderComparison, MainClass)
        assert isinstance(self.incompatibleFolderComparison, Exception)

        assert self.incompatibleFolderComparison.id == 1
        assert self.incompatibleFolderComparison.comparedId == 99
        assert self.incompatibleFolderComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleFolderComparison.targetId == 42
        assert self.incompatibleFolderComparison.eventType == "folderComparisonError"
        assert self.incompatibleFolderComparison.event == "incompatible folder comparison"
        assert self.incompatibleFolderComparison.eventCode == 422
        assert self.incompatibleFolderComparison.classType == "IncompatibleFolderComparison"
        assert self.incompatibleFolderComparison.className == "IncompatibleFolderComparison"
        assert self.incompatibleFolderComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleFolderComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderComparisonError"
        assert defaultErr.event == "incompatible folder comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleFolderComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleFolderComparison):
            raise defaultErr
        with self.assertRaises(FolderComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            IncompatibleFolderComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleFolderComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleFolderComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleFolderComparison.to_dict()
        createdError = IncompatibleFolderComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleFolderComparison)
        assert isinstance(createdError, FolderComparisonError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "folderComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleFolderComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleFolderComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleFolderComparison.to_json()
        createdError = IncompatibleFolderComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleFolderComparison)
        assert isinstance(createdError, FolderComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "folderComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleFolderComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleFolderComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleFolderComparison.to_bytes()
        createdError = IncompatibleFolderComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleFolderComparison)
        assert isinstance(createdError, FolderComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "folderComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleFolderComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleFolderComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.incompatibleFolderComparison.set_target_from_folder, self.incompatibleFolderComparison.set_target_from_instance):
            self.incompatibleFolderComparison.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.incompatibleFolderComparison.targetId == 55
            assert self.incompatibleFolderComparison.targetClassUuid == sourceFolder.uuid
            assert self.incompatibleFolderComparison.targetClassName == "CustomFolder"
            assert self.incompatibleFolderComparison.targetClassId == 12
            assert self.incompatibleFolderComparison.targetClassCode == 0x120
            assert self.incompatibleFolderComparison.targetFolderPath == sourceFolder.folderPath
            assert self.incompatibleFolderComparison.targetFolderName == sourceFolder.folderName
            assert self.incompatibleFolderComparison.targetFolderSize == sourceFolder.folderSize
            assert self.incompatibleFolderComparison.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.incompatibleFolderComparison.targetId == 55
            assert self.incompatibleFolderComparison.targetFolderSize == sourceFolder.folderSize

        self.incompatibleFolderComparison.lock()
        assert self.incompatibleFolderComparison.set_target_from_folder(sourceFolder) == False
        assert self.incompatibleFolderComparison.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.incompatibleFolderComparison.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = IncompatibleFolderComparison(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.incompatibleFolderComparison.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.incompatibleFolderComparison.targetFolderPath == "data/updated"
        assert self.incompatibleFolderComparison.targetFolderName == "updated"
        assert self.incompatibleFolderComparison.targetFolderSize == 88
        assert self.incompatibleFolderComparison.targetFolderFileCount == 8
        assert self.incompatibleFolderComparison.targetId == 43
        assert self.incompatibleFolderComparison.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleFolderComparison(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="folderComparisonError_identity",
            event="incompatible folder comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleFolderComparison_identity",
            description="instance of incompatible folder comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleFolderComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible folder comparison error_identity",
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
                IncompatibleFolderComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleFolderComparison.__init_from_json__(instance.to_json()),
                IncompatibleFolderComparison.__init_from_bytes__(instance.to_bytes())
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
