"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderModificationDenied import *

class Test_folderModificationDenied_u(unittest.TestCase):
    """
        testing class of the FolderModificationDenied

            attribute:
                folderModificationDenied: class to test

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
        self.folderModificationDenied = FolderModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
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
            eventType="folderStateEvent",
            event="folder modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FolderModificationDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderModificationDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderModificationDenied, FolderModificationDenied)
        assert isinstance(self.folderModificationDenied, FolderStateEvent)
        assert isinstance(self.folderModificationDenied, ClassStateEvent)
        assert isinstance(self.folderModificationDenied, FolderEvent)
        assert isinstance(self.folderModificationDenied, ClassEvent)
        assert isinstance(self.folderModificationDenied, Event)
        assert isinstance(self.folderModificationDenied, MainClass)
        assert isinstance(self.folderModificationDenied, Exception)

        assert self.folderModificationDenied.id == 1
        assert self.folderModificationDenied.stateName == "readOnly"
        assert self.folderModificationDenied.oldState == "True"
        assert self.folderModificationDenied.newState == "True"
        assert self.folderModificationDenied.targetFolderPath == "data/reports"
        assert self.folderModificationDenied.targetFolderName == "reports"
        assert self.folderModificationDenied.targetFolderSize == 100
        assert self.folderModificationDenied.targetFolderFileCount == 12
        assert self.folderModificationDenied.targetId == 42
        assert self.folderModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.folderModificationDenied.eventType == "folderStateEvent"
        assert self.folderModificationDenied.event == "folder modification denied"
        assert self.folderModificationDenied.classType == "FolderModificationDenied"
        assert self.folderModificationDenied.className == "FolderModificationDenied"
        assert self.folderModificationDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderModificationDenied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderStateEvent"
        assert defaultEvt.event == "folder modification denied"
        assert defaultEvt.eventLevel == 2
        assert defaultEvt.classType == "FolderModificationDenied"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderModificationDenied):
            raise defaultEvt
        with self.assertRaises(FolderStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderModificationDenied(stateName=123)
        with self.assertRaises(TypeError):
            FolderModificationDenied(oldState=123)
        with self.assertRaises(TypeError):
            FolderModificationDenied(newState=123)
        with self.assertRaises(TypeError):
            FolderModificationDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderModificationDenied.to_dict()
        createdEvent = FolderModificationDenied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderModificationDenied)
        assert isinstance(createdEvent, FolderStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.oldState == "True"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderModificationDenied.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderModificationDenied.to_json()
        createdEvent = FolderModificationDenied.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderModificationDenied)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderModificationDenied.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderModificationDenied.to_bytes()
        createdEvent = FolderModificationDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderModificationDenied)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderModificationDenied.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderModificationDenied.set_target_from_folder, self.folderModificationDenied.set_target_from_instance):
            self.folderModificationDenied.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderModificationDenied.targetId == 55
            assert self.folderModificationDenied.targetClassUuid == sourceFolder.uuid
            assert self.folderModificationDenied.targetClassName == "CustomFolder"
            assert self.folderModificationDenied.targetClassId == 12
            assert self.folderModificationDenied.targetClassCode == 0x120
            assert self.folderModificationDenied.targetFolderPath == sourceFolder.folderPath
            assert self.folderModificationDenied.targetFolderName == sourceFolder.folderName
            assert self.folderModificationDenied.targetFolderSize == sourceFolder.folderSize
            assert self.folderModificationDenied.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderModificationDenied.targetId == 55
            assert self.folderModificationDenied.targetFolderSize == sourceFolder.folderSize

        self.folderModificationDenied.lock()
        assert self.folderModificationDenied.set_target_from_folder(sourceFolder) == False
        assert self.folderModificationDenied.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderModificationDenied.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderModificationDenied.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderModificationDenied.targetFolderPath == "data/updated"
        assert self.folderModificationDenied.targetFolderName == "updated"
        assert self.folderModificationDenied.targetFolderSize == 88
        assert self.folderModificationDenied.targetFolderFileCount == 8
        assert self.folderModificationDenied.targetId == 43
        assert self.folderModificationDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderModificationDenied(
            stateName="readOnly_identity",
            oldState="True_identity",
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
            eventType="folderStateEvent_identity",
            event="folder modification denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FolderModificationDenied_identity",
            description="instance of folder modification denied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderModificationDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder modification denied event_identity",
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
                FolderModificationDenied.__init_from_dict__(instance.to_dict()),
                FolderModificationDenied.__init_from_json__(instance.to_json()),
                FolderModificationDenied.__init_from_bytes__(instance.to_bytes())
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
