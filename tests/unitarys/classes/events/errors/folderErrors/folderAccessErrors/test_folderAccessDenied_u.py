"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.folderErrors.folderAccessErrors.folderAccessDenied import *

class Test_folderAccessDenied_u(unittest.TestCase):
    """
        testing class of the FolderAccessDenied

            attribute:
                folderAccessDenied: class to test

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
        self.folderAccessDenied = FolderAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="list",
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
            eventType="folderAccessError",
            event="folder access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="FolderAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderAccessDenied, FolderAccessDenied)
        assert isinstance(self.folderAccessDenied, FolderAccessError)
        assert isinstance(self.folderAccessDenied, ClassAccessError)
        assert isinstance(self.folderAccessDenied, ClassAccessEvent)
        assert isinstance(self.folderAccessDenied, ClassError)
        assert isinstance(self.folderAccessDenied, FolderError)
        assert isinstance(self.folderAccessDenied, FolderEvent)
        assert isinstance(self.folderAccessDenied, ClassEvent)
        assert isinstance(self.folderAccessDenied, Error)
        assert isinstance(self.folderAccessDenied, Event)
        assert isinstance(self.folderAccessDenied, MainClass)
        assert isinstance(self.folderAccessDenied, Exception)

        assert self.folderAccessDenied.id == 1
        assert self.folderAccessDenied.accessorName == "unauthorizedActor"
        assert self.folderAccessDenied.accessType == "list"
        assert self.folderAccessDenied.targetId == 42
        assert self.folderAccessDenied.eventType == "folderAccessError"
        assert self.folderAccessDenied.event == "folder access denied"
        assert self.folderAccessDenied.eventCode == 403
        assert self.folderAccessDenied.eventLevel == 3
        assert self.folderAccessDenied.classType == "FolderAccessDenied"
        assert self.folderAccessDenied.className == "FolderAccessDenied"
        assert self.folderAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FolderAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "list"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "folderAccessError"
        assert defaultErr.event == "folder access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "FolderAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(FolderAccessDenied):
            raise defaultErr
        with self.assertRaises(FolderAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FolderAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            FolderAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            FolderAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderAccessDenied.to_dict()
        createdError = FolderAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, FolderAccessDenied)
        assert isinstance(createdError, FolderAccessError)
        assert isinstance(createdError, FolderError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "list"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderAccessDenied.to_json()
        createdError = FolderAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, FolderAccessDenied)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderAccessDenied.to_bytes()
        createdError = FolderAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FolderAccessDenied)
        assert isinstance(createdError, FolderAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "folderAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FolderAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderAccessDenied.set_target_from_folder, self.folderAccessDenied.set_target_from_instance):
            self.folderAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderAccessDenied.targetId == 55
            assert self.folderAccessDenied.targetClassUuid == sourceFolder.uuid
            assert self.folderAccessDenied.targetClassName == "CustomFolder"
            assert self.folderAccessDenied.targetClassId == 12
            assert self.folderAccessDenied.targetClassCode == 0x120
            assert self.folderAccessDenied.targetFolderPath == sourceFolder.folderPath
            assert self.folderAccessDenied.targetFolderName == sourceFolder.folderName
            assert self.folderAccessDenied.targetFolderSize == sourceFolder.folderSize
            assert self.folderAccessDenied.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderAccessDenied.targetId == 55
            assert self.folderAccessDenied.targetFolderSize == sourceFolder.folderSize

        self.folderAccessDenied.lock()
        assert self.folderAccessDenied.set_target_from_folder(sourceFolder) == False
        assert self.folderAccessDenied.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderAccessDenied.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderAccessDenied.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderAccessDenied.targetFolderPath == "data/updated"
        assert self.folderAccessDenied.targetFolderName == "updated"
        assert self.folderAccessDenied.targetFolderSize == 88
        assert self.folderAccessDenied.targetFolderFileCount == 8
        assert self.folderAccessDenied.targetId == 43
        assert self.folderAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="folderAccessError_identity",
            event="folder access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FolderAccessDenied_identity",
            description="instance of folder access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder access denied error_identity",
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
                FolderAccessDenied.__init_from_dict__(instance.to_dict()),
                FolderAccessDenied.__init_from_json__(instance.to_json()),
                FolderAccessDenied.__init_from_bytes__(instance.to_bytes())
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
