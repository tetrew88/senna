"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderStateEvents.folderPriorityChanged import *

class Test_folderPriorityChanged_u(unittest.TestCase):
    """
        testing class of the FolderPriorityChanged

            attribute:
                folderPriorityChanged: class to test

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
        self.folderPriorityChanged = FolderPriorityChanged(
            id=1,
            stateName="priority",
            oldState="0",
            newState="3",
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
            event="folder priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderPriorityChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderPriorityChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderPriorityChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderPriorityChanged, FolderPriorityChanged)
        assert isinstance(self.folderPriorityChanged, FolderStateChanged)
        assert isinstance(self.folderPriorityChanged, FolderStateEvent)
        assert isinstance(self.folderPriorityChanged, ClassStateEvent)
        assert isinstance(self.folderPriorityChanged, FolderEvent)
        assert isinstance(self.folderPriorityChanged, ClassEvent)
        assert isinstance(self.folderPriorityChanged, Event)
        assert isinstance(self.folderPriorityChanged, MainClass)
        assert isinstance(self.folderPriorityChanged, Exception)

        assert self.folderPriorityChanged.id == 1
        assert self.folderPriorityChanged.stateName == "priority"
        assert self.folderPriorityChanged.oldState == "0"
        assert self.folderPriorityChanged.newState == "3"
        assert self.folderPriorityChanged.targetFolderPath == "data/reports"
        assert self.folderPriorityChanged.targetFolderName == "reports"
        assert self.folderPriorityChanged.targetFolderSize == 100
        assert self.folderPriorityChanged.targetFolderFileCount == 12
        assert self.folderPriorityChanged.targetId == 42
        assert self.folderPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.folderPriorityChanged.eventType == "folderStateEvent"
        assert self.folderPriorityChanged.event == "folder priority changed"
        assert self.folderPriorityChanged.classType == "FolderPriorityChanged"
        assert self.folderPriorityChanged.className == "FolderPriorityChanged"
        assert self.folderPriorityChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderPriorityChanged(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "priority"
        assert defaultEvt.oldState == "0"
        assert defaultEvt.newState == "1"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderStateEvent"
        assert defaultEvt.event == "folder priority changed"
        assert defaultEvt.classType == "FolderPriorityChanged"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderPriorityChanged):
            raise defaultEvt
        with self.assertRaises(FolderStateChanged):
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
            FolderPriorityChanged(stateName=123)
        with self.assertRaises(TypeError):
            FolderPriorityChanged(oldState=123)
        with self.assertRaises(TypeError):
            FolderPriorityChanged(newState=123)
        with self.assertRaises(TypeError):
            FolderPriorityChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderPriorityChanged.to_dict()
        createdEvent = FolderPriorityChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderPriorityChanged)
        assert isinstance(createdEvent, FolderStateChanged)
        assert isinstance(createdEvent, FolderStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "priority"
        assert createdEvent.oldState == "0"
        assert createdEvent.newState == "3"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderPriorityChanged.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderPriorityChanged.to_json()
        createdEvent = FolderPriorityChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderPriorityChanged)
        assert isinstance(createdEvent, FolderStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderPriorityChanged.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderPriorityChanged.to_bytes()
        createdEvent = FolderPriorityChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderPriorityChanged)
        assert isinstance(createdEvent, FolderStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderPriorityChanged.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderPriorityChanged.set_target_from_folder, self.folderPriorityChanged.set_target_from_instance):
            self.folderPriorityChanged.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderPriorityChanged.targetId == 55
            assert self.folderPriorityChanged.targetClassUuid == sourceFolder.uuid
            assert self.folderPriorityChanged.targetClassName == "CustomFolder"
            assert self.folderPriorityChanged.targetClassId == 12
            assert self.folderPriorityChanged.targetClassCode == 0x120
            assert self.folderPriorityChanged.targetFolderPath == sourceFolder.folderPath
            assert self.folderPriorityChanged.targetFolderName == sourceFolder.folderName
            assert self.folderPriorityChanged.targetFolderSize == sourceFolder.folderSize
            assert self.folderPriorityChanged.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderPriorityChanged.targetId == 55
            assert self.folderPriorityChanged.targetFolderSize == sourceFolder.folderSize

        self.folderPriorityChanged.lock()
        assert self.folderPriorityChanged.set_target_from_folder(sourceFolder) == False
        assert self.folderPriorityChanged.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderPriorityChanged.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderPriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderPriorityChanged.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderPriorityChanged.targetFolderPath == "data/updated"
        assert self.folderPriorityChanged.targetFolderName == "updated"
        assert self.folderPriorityChanged.targetFolderSize == 88
        assert self.folderPriorityChanged.targetFolderFileCount == 8
        assert self.folderPriorityChanged.targetId == 43
        assert self.folderPriorityChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderPriorityChanged(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="folder priority changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderPriorityChanged_identity",
            description="instance of folder priority changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderPriorityChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder priority changed event_identity",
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
                FolderPriorityChanged.__init_from_dict__(instance.to_dict()),
                FolderPriorityChanged.__init_from_json__(instance.to_json()),
                FolderPriorityChanged.__init_from_bytes__(instance.to_bytes())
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
