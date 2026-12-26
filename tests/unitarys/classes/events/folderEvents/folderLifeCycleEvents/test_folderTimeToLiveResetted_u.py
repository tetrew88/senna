"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderTimeToLiveResetted import *

class Test_folderTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the FolderTimeToLiveResetted

            attribute:
                folderTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderTimeToLiveResetted = FolderTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            eventType="folderLifeCycleEvent",
            event="folder time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTimeToLiveResetted, FolderTimeToLiveResetted)
        assert isinstance(self.folderTimeToLiveResetted, FolderTimeToLiveUpdated)
        assert isinstance(self.folderTimeToLiveResetted, FolderLifeCycleEvent)
        assert isinstance(self.folderTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.folderTimeToLiveResetted, FolderEvent)
        assert isinstance(self.folderTimeToLiveResetted, ClassEvent)
        assert isinstance(self.folderTimeToLiveResetted, Event)
        assert isinstance(self.folderTimeToLiveResetted, MainClass)
        assert isinstance(self.folderTimeToLiveResetted, Exception)

        assert self.folderTimeToLiveResetted.id == 1
        assert self.folderTimeToLiveResetted.oldTimeToLive == 120
        assert self.folderTimeToLiveResetted.newTimeToLive == 120
        assert self.folderTimeToLiveResetted.targetFolderPath == "data/reports"
        assert self.folderTimeToLiveResetted.targetFolderName == "reports"
        assert self.folderTimeToLiveResetted.targetFolderSize == 100
        assert self.folderTimeToLiveResetted.targetFolderFileCount == 12
        assert self.folderTimeToLiveResetted.targetId == 42
        assert self.folderTimeToLiveResetted.eventType == "folderLifeCycleEvent"
        assert self.folderTimeToLiveResetted.event == "folder time to live resetted"
        assert self.folderTimeToLiveResetted.classType == "FolderTimeToLiveResetted"
        assert self.folderTimeToLiveResetted.className == "FolderTimeToLiveResetted"
        assert self.folderTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderLifeCycleEvent"
        assert defaultEvt.event == "folder time to live resetted"
        assert defaultEvt.classType == "FolderTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FolderTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FolderTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            FolderTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTimeToLiveResetted.to_dict()
        createdEvent = FolderTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderTimeToLiveResetted)
        assert isinstance(createdEvent, FolderTimeToLiveUpdated)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTimeToLiveResetted.to_json()
        createdEvent = FolderTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderTimeToLiveResetted)
        assert isinstance(createdEvent, FolderTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTimeToLiveResetted.to_bytes()
        createdEvent = FolderTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderTimeToLiveResetted)
        assert isinstance(createdEvent, FolderTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = Folder(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.folderTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.folderTimeToLiveResetted.targetId == 77
        assert self.folderTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.folderTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.folderTimeToLiveResetted.oldTimeToLive == 3600
        assert self.folderTimeToLiveResetted.newTimeToLive == 3600

        assert self.folderTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.folderTimeToLiveResetted._readOnly = True
        assert self.folderTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.folderTimeToLiveResetted._readOnly = False


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True,
            timeToLive=3600
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.folderTimeToLiveResetted.set_target_from_folder, self.folderTimeToLiveResetted.set_target_from_instance):
            self.folderTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTimeToLiveResetted.targetId == 55
            assert self.folderTimeToLiveResetted.targetClassUuid == sourceFolder.uuid
            assert self.folderTimeToLiveResetted.targetClassName == "CustomFolder"
            assert self.folderTimeToLiveResetted.targetClassId == 12
            assert self.folderTimeToLiveResetted.targetClassCode == 0x120
            assert self.folderTimeToLiveResetted.targetFolderPath == sourceFolder.folderPath
            assert self.folderTimeToLiveResetted.targetFolderName == sourceFolder.folderName
            assert self.folderTimeToLiveResetted.targetFolderSize == sourceFolder.folderSize
            assert self.folderTimeToLiveResetted.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTimeToLiveResetted.targetId == 55
            assert self.folderTimeToLiveResetted.targetFolderSize == sourceFolder.folderSize
            assert self.folderTimeToLiveResetted.oldTimeToLive == 3600
            assert self.folderTimeToLiveResetted.newTimeToLive == 3600

        self.folderTimeToLiveResetted.lock()
        assert self.folderTimeToLiveResetted.set_target_from_folder(sourceFolder) == False
        assert self.folderTimeToLiveResetted.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTimeToLiveResetted.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTimeToLiveResetted.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTimeToLiveResetted.targetFolderPath == "data/updated"
        assert self.folderTimeToLiveResetted.targetFolderName == "updated"
        assert self.folderTimeToLiveResetted.targetFolderSize == 88
        assert self.folderTimeToLiveResetted.targetFolderFileCount == 8
        assert self.folderTimeToLiveResetted.targetId == 43
        assert self.folderTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            eventType="folderLifeCycleEvent_identity",
            event="folder time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTimeToLiveResetted_identity",
            description="instance of folder time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder time to live resetted event_identity",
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
                FolderTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                FolderTimeToLiveResetted.__init_from_json__(instance.to_json()),
                FolderTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
