"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderUnlocked import *

class Test_folderUnlocked_u(unittest.TestCase):
    """
        testing class of the FolderUnlocked

            attribute:
                folderUnlocked: class to test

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
        self.folderUnlocked = FolderUnlocked(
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
            eventType="folderUnlocked",
            event="folder unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderUnlocked, FolderUnlocked)
        assert isinstance(self.folderUnlocked, FolderStateChanged)
        assert isinstance(self.folderUnlocked, FolderStateEvent)
        assert isinstance(self.folderUnlocked, ClassStateEvent)
        assert isinstance(self.folderUnlocked, FolderEvent)
        assert isinstance(self.folderUnlocked, ClassEvent)
        assert isinstance(self.folderUnlocked, Event)
        assert isinstance(self.folderUnlocked, MainClass)
        assert isinstance(self.folderUnlocked, Exception)

        assert self.folderUnlocked.id == 1
        assert self.folderUnlocked.stateName == "readOnly"
        assert self.folderUnlocked.oldState == "True"
        assert self.folderUnlocked.newState == "False"
        assert self.folderUnlocked.targetFolderPath == "data/reports"
        assert self.folderUnlocked.targetFolderName == "reports"
        assert self.folderUnlocked.targetFolderSize == 100
        assert self.folderUnlocked.targetFolderFileCount == 12
        assert self.folderUnlocked.targetId == 42
        assert self.folderUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.folderUnlocked.targetClassName == "TestTargetFolder"
        assert self.folderUnlocked.targetClassId == 10
        assert self.folderUnlocked.targetClassCode == 0x100
        assert self.folderUnlocked.eventType == "folderUnlocked"
        assert self.folderUnlocked.event == "folder unlocked"
        assert self.folderUnlocked.classType == "FolderUnlocked"
        assert self.folderUnlocked.className == "FolderUnlocked"
        assert self.folderUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderUnlocked = FolderUnlocked(readOnly=False)
        assert defaultFolderUnlocked.id == 0
        assert defaultFolderUnlocked.stateName == "readOnly"
        assert defaultFolderUnlocked.oldState == "True"
        assert defaultFolderUnlocked.newState == "False"
        assert defaultFolderUnlocked.targetId == 0
        assert defaultFolderUnlocked.targetClassUuid == ""
        assert defaultFolderUnlocked.eventType == "folderStateEvent"
        assert defaultFolderUnlocked.event == "folder unlocked"
        assert defaultFolderUnlocked.classType == "FolderUnlocked"
        assert defaultFolderUnlocked.className == "FolderUnlocked"
        assert defaultFolderUnlocked.isConform == True

        with self.assertRaises(FolderUnlocked):
            raise defaultFolderUnlocked
        with self.assertRaises(FolderStateChanged):
            raise defaultFolderUnlocked
        with self.assertRaises(FolderStateEvent):
            raise defaultFolderUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFolderUnlocked
        with self.assertRaises(FolderEvent):
            raise defaultFolderUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFolderUnlocked
        with self.assertRaises(Event):
            raise defaultFolderUnlocked

        with self.assertRaises(TypeError):
            FolderUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            FolderUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            FolderUnlocked(newState=123)
        with self.assertRaises(TypeError):
            FolderUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderUnlocked.to_dict()
        createdEvent = FolderUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderUnlocked)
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
        assert createdEvent.eventType == "folderUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderUnlocked.to_json()
        createdEvent = FolderUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderUnlocked)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderUnlocked.id
        assert createdEvent.stateName == self.folderUnlocked.stateName
        assert createdEvent.oldState == self.folderUnlocked.oldState
        assert createdEvent.newState == self.folderUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderUnlocked.to_bytes()
        createdEvent = FolderUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderUnlocked)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert createdEvent.id == self.folderUnlocked.id
        assert createdEvent.stateName == self.folderUnlocked.stateName
        assert createdEvent.oldState == self.folderUnlocked.oldState
        assert createdEvent.newState == self.folderUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderUnlocked.set_target_from_folder, self.folderUnlocked.set_target_from_instance):
            self.folderUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderUnlocked.targetId == 55
            assert self.folderUnlocked.targetClassUuid == sourceFolder.uuid
            assert self.folderUnlocked.targetClassName == "CustomFolder"
            assert self.folderUnlocked.targetClassId == 12
            assert self.folderUnlocked.targetClassCode == 0x120
            assert self.folderUnlocked.targetFolderPath == sourceFolder.folderPath
            assert self.folderUnlocked.targetFolderName == sourceFolder.folderName
            assert self.folderUnlocked.targetFolderSize == sourceFolder.folderSize
            assert self.folderUnlocked.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderUnlocked.targetId == 55
            assert self.folderUnlocked.targetFolderSize == sourceFolder.folderSize

        self.folderUnlocked.lock()
        assert self.folderUnlocked.set_target_from_folder(sourceFolder) == False
        assert self.folderUnlocked.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderUnlocked.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderUnlocked.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderUnlocked.targetFolderPath == "data/updated"
        assert self.folderUnlocked.targetFolderName == "updated"
        assert self.folderUnlocked.targetFolderSize == 88
        assert self.folderUnlocked.targetFolderFileCount == 8
        assert self.folderUnlocked.targetId == 43
        assert self.folderUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="folder unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderUnlocked_identity",
            description="instance of folder unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder unlocked event_identity",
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
                FolderUnlocked.__init_from_dict__(instance.to_dict()),
                FolderUnlocked.__init_from_json__(instance.to_json()),
                FolderUnlocked.__init_from_bytes__(instance.to_bytes())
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
