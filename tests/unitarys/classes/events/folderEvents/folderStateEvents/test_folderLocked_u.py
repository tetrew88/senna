"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderLocked import *

class Test_folderLocked_u(unittest.TestCase):
    """
        testing class of the FolderLocked

            attribute:
                folderLocked: class to test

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
        self.folderLocked = FolderLocked(
            id=1,
            stateName="readOnly",
            oldState="False",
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
            eventType="folderLocked",
            event="folder locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderLocked, FolderLocked)
        assert isinstance(self.folderLocked, FolderStateChanged)
        assert isinstance(self.folderLocked, FolderStateEvent)
        assert isinstance(self.folderLocked, ClassStateEvent)
        assert isinstance(self.folderLocked, FolderEvent)
        assert isinstance(self.folderLocked, ClassEvent)
        assert isinstance(self.folderLocked, Event)
        assert isinstance(self.folderLocked, MainClass)
        assert isinstance(self.folderLocked, Exception)

        assert self.folderLocked.id == 1
        assert self.folderLocked.stateName == "readOnly"
        assert self.folderLocked.oldState == "False"
        assert self.folderLocked.newState == "True"
        assert self.folderLocked.targetFolderPath == "data/reports"
        assert self.folderLocked.targetFolderName == "reports"
        assert self.folderLocked.targetFolderSize == 100
        assert self.folderLocked.targetFolderFileCount == 12
        assert self.folderLocked.targetId == 42
        assert self.folderLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.folderLocked.targetClassName == "TestTargetFolder"
        assert self.folderLocked.targetClassId == 10
        assert self.folderLocked.targetClassCode == 0x100
        assert self.folderLocked.eventType == "folderLocked"
        assert self.folderLocked.event == "folder locked"
        assert self.folderLocked.classType == "FolderLocked"
        assert self.folderLocked.className == "FolderLocked"
        assert self.folderLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderLocked = FolderLocked(readOnly=False)
        assert defaultFolderLocked.id == 0
        assert defaultFolderLocked.stateName == "readOnly"
        assert defaultFolderLocked.oldState == "False"
        assert defaultFolderLocked.newState == "True"
        assert defaultFolderLocked.targetId == 0
        assert defaultFolderLocked.targetClassUuid == ""
        assert defaultFolderLocked.eventType == "folderStateEvent"
        assert defaultFolderLocked.event == "folder locked"
        assert defaultFolderLocked.classType == "FolderLocked"
        assert defaultFolderLocked.className == "FolderLocked"
        assert defaultFolderLocked.isConform == True

        with self.assertRaises(FolderLocked):
            raise defaultFolderLocked
        with self.assertRaises(FolderStateChanged):
            raise defaultFolderLocked
        with self.assertRaises(FolderStateEvent):
            raise defaultFolderLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFolderLocked
        with self.assertRaises(FolderEvent):
            raise defaultFolderLocked
        with self.assertRaises(ClassEvent):
            raise defaultFolderLocked
        with self.assertRaises(Event):
            raise defaultFolderLocked

        with self.assertRaises(TypeError):
            FolderLocked(stateName=123)
        with self.assertRaises(TypeError):
            FolderLocked(oldState=123)
        with self.assertRaises(TypeError):
            FolderLocked(newState=123)
        with self.assertRaises(TypeError):
            FolderLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderLocked.to_dict()
        createdEvent = FolderLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderLocked)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "folderLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderLocked.to_json()
        createdEvent = FolderLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderLocked)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderLocked.id
        assert createdEvent.stateName == self.folderLocked.stateName
        assert createdEvent.oldState == self.folderLocked.oldState
        assert createdEvent.newState == self.folderLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderLocked.to_bytes()
        createdEvent = FolderLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderLocked)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderLocked.id
        assert createdEvent.stateName == self.folderLocked.stateName
        assert createdEvent.oldState == self.folderLocked.oldState
        assert createdEvent.newState == self.folderLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderLocked.set_target_from_folder, self.folderLocked.set_target_from_instance):
            self.folderLocked.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderLocked.targetId == 55
            assert self.folderLocked.targetClassUuid == sourceFolder.uuid
            assert self.folderLocked.targetClassName == "CustomFolder"
            assert self.folderLocked.targetClassId == 12
            assert self.folderLocked.targetClassCode == 0x120
            assert self.folderLocked.targetFolderPath == sourceFolder.folderPath
            assert self.folderLocked.targetFolderName == sourceFolder.folderName
            assert self.folderLocked.targetFolderSize == sourceFolder.folderSize
            assert self.folderLocked.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderLocked.targetId == 55
            assert self.folderLocked.targetFolderSize == sourceFolder.folderSize

        self.folderLocked.lock()
        assert self.folderLocked.set_target_from_folder(sourceFolder) == False
        assert self.folderLocked.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderLocked.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderLocked.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderLocked.targetFolderPath == "data/updated"
        assert self.folderLocked.targetFolderName == "updated"
        assert self.folderLocked.targetFolderSize == 88
        assert self.folderLocked.targetFolderFileCount == 8
        assert self.folderLocked.targetId == 43
        assert self.folderLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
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
            event="folder locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderLocked_identity",
            description="instance of folder locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder locked event_identity",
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
                FolderLocked.__init_from_dict__(instance.to_dict()),
                FolderLocked.__init_from_json__(instance.to_json()),
                FolderLocked.__init_from_bytes__(instance.to_bytes())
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
