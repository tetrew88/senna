"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderInitialized import *

class Test_folderInitialized_u(unittest.TestCase):
    """
        testing class of the FolderInitialized

            attribute:
                folderInitialized: class to test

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
        self.folderInitialized = FolderInitialized(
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
            eventType="folderLifeCycleEvent",
            event="folder initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderInitialized, FolderInitialized)
        assert isinstance(self.folderInitialized, FolderLifeCycleEvent)
        assert isinstance(self.folderInitialized, ClassLifeCycleEvent)
        assert isinstance(self.folderInitialized, FolderEvent)
        assert isinstance(self.folderInitialized, ClassEvent)
        assert isinstance(self.folderInitialized, Event)
        assert isinstance(self.folderInitialized, MainClass)
        assert isinstance(self.folderInitialized, Exception)

        assert self.folderInitialized.id == 1
        assert self.folderInitialized.targetFolderPath == "data/reports"
        assert self.folderInitialized.targetFolderName == "reports"
        assert self.folderInitialized.targetFolderSize == 100
        assert self.folderInitialized.targetFolderFileCount == 12
        assert self.folderInitialized.targetId == 42
        assert self.folderInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.folderInitialized.targetClassName == "TestTargetFolder"
        assert self.folderInitialized.targetClassId == 10
        assert self.folderInitialized.targetClassCode == 0x100
        assert self.folderInitialized.eventType == "folderLifeCycleEvent"
        assert self.folderInitialized.event == "folder initialized"
        assert self.folderInitialized.classType == "FolderInitialized"
        assert self.folderInitialized.className == "FolderInitialized"
        assert self.folderInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderInitialized = FolderInitialized(readOnly=False)
        assert defaultFolderInitialized.id == 0
        assert defaultFolderInitialized.targetId == 0
        assert defaultFolderInitialized.targetClassUuid == ""
        assert defaultFolderInitialized.eventType == "folderLifeCycleEvent"
        assert defaultFolderInitialized.event == "folder initialized"
        assert defaultFolderInitialized.classType == "FolderInitialized"
        assert defaultFolderInitialized.className == "FolderInitialized"
        assert defaultFolderInitialized.isConform == True

        with self.assertRaises(FolderInitialized):
            raise defaultFolderInitialized
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultFolderInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFolderInitialized
        with self.assertRaises(FolderEvent):
            raise defaultFolderInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFolderInitialized
        with self.assertRaises(Event):
            raise defaultFolderInitialized

        with self.assertRaises(TypeError):
            FolderInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            FolderInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            FolderInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderInitialized.to_dict()
        createdEvent = FolderInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderInitialized)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "folderLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderInitialized.to_json()
        createdEvent = FolderInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderInitialized)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert createdEvent.id == self.folderInitialized.id
        assert createdEvent.targetId == self.folderInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderInitialized.to_bytes()
        createdEvent = FolderInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderInitialized)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert createdEvent.id == self.folderInitialized.id
        assert createdEvent.targetId == self.folderInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderInitialized.set_target_from_folder, self.folderInitialized.set_target_from_instance):
            self.folderInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderInitialized.targetId == 55
            assert self.folderInitialized.targetClassUuid == sourceFolder.uuid
            assert self.folderInitialized.targetClassName == "CustomFolder"
            assert self.folderInitialized.targetClassId == 12
            assert self.folderInitialized.targetClassCode == 0x120
            assert self.folderInitialized.targetFolderPath == sourceFolder.folderPath
            assert self.folderInitialized.targetFolderName == sourceFolder.folderName
            assert self.folderInitialized.targetFolderSize == sourceFolder.folderSize
            assert self.folderInitialized.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderInitialized.targetId == 55
            assert self.folderInitialized.targetFolderSize == sourceFolder.folderSize

        self.folderInitialized.lock()
        assert self.folderInitialized.set_target_from_folder(sourceFolder) == False
        assert self.folderInitialized.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderInitialized.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderInitialized.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderInitialized.targetFolderPath == "data/updated"
        assert self.folderInitialized.targetFolderName == "updated"
        assert self.folderInitialized.targetFolderSize == 88
        assert self.folderInitialized.targetFolderFileCount == 8
        assert self.folderInitialized.targetId == 43
        assert self.folderInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderInitialized(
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
            event="folder initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderInitialized_identity",
            description="instance of folder initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder initialized event_identity",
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
                FolderInitialized.__init_from_dict__(instance.to_dict()),
                FolderInitialized.__init_from_json__(instance.to_json()),
                FolderInitialized.__init_from_bytes__(instance.to_bytes())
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
