"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderCreated import *

class Test_folderCreated_u(unittest.TestCase):
    """
        testing class of the FolderCreated

            attribute:
                folderCreated: class to test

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
        self.folderCreated = FolderCreated(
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
            eventType="folderCreated",
            event="folder created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderCreated, FolderCreated)
        assert isinstance(self.folderCreated, FolderLifeCycleEvent)
        assert isinstance(self.folderCreated, ClassLifeCycleEvent)
        assert isinstance(self.folderCreated, FolderEvent)
        assert isinstance(self.folderCreated, ClassEvent)
        assert isinstance(self.folderCreated, Event)
        assert isinstance(self.folderCreated, MainClass)
        assert isinstance(self.folderCreated, Exception)

        assert self.folderCreated.id == 1
        assert self.folderCreated.targetFolderPath == "data/reports"
        assert self.folderCreated.targetFolderName == "reports"
        assert self.folderCreated.targetFolderSize == 100
        assert self.folderCreated.targetFolderFileCount == 12
        assert self.folderCreated.targetId == 42
        assert self.folderCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderCreated.targetClassName == "TestTargetFolder"
        assert self.folderCreated.targetClassId == 10
        assert self.folderCreated.targetClassCode == 0x100
        assert self.folderCreated.eventType == "folderCreated"
        assert self.folderCreated.event == "folder created"
        assert self.folderCreated.classType == "FolderCreated"
        assert self.folderCreated.className == "FolderCreated"
        assert self.folderCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderCreated = FolderCreated(readOnly=False)
        assert defaultFolderCreated.id == 0
        assert defaultFolderCreated.targetId == 0
        assert defaultFolderCreated.targetClassUuid == ""
        assert defaultFolderCreated.eventType == "folderLifeCycleEvent"
        assert defaultFolderCreated.event == "folder created"
        assert defaultFolderCreated.classType == "FolderCreated"
        assert defaultFolderCreated.className == "FolderCreated"
        assert defaultFolderCreated.isConform == True

        with self.assertRaises(FolderCreated):
            raise defaultFolderCreated
        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultFolderCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFolderCreated
        with self.assertRaises(FolderEvent):
            raise defaultFolderCreated
        with self.assertRaises(ClassEvent):
            raise defaultFolderCreated
        with self.assertRaises(Event):
            raise defaultFolderCreated

        with self.assertRaises(TypeError):
            FolderCreated(id="bad_int")
        with self.assertRaises(TypeError):
            FolderCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            FolderCreated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderCreated.to_dict()
        createdEvent = FolderCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderCreated)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "folderCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderCreated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderCreated.to_json()
        createdEvent = FolderCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderCreated)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert createdEvent.id == self.folderCreated.id
        assert createdEvent.targetId == self.folderCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderCreated.to_bytes()
        createdEvent = FolderCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderCreated)
        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert createdEvent.id == self.folderCreated.id
        assert createdEvent.targetId == self.folderCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderCreated.set_target_from_folder, self.folderCreated.set_target_from_instance):
            self.folderCreated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderCreated.targetId == 55
            assert self.folderCreated.targetClassUuid == sourceFolder.uuid
            assert self.folderCreated.targetClassName == "CustomFolder"
            assert self.folderCreated.targetClassId == 12
            assert self.folderCreated.targetClassCode == 0x120
            assert self.folderCreated.targetFolderPath == sourceFolder.folderPath
            assert self.folderCreated.targetFolderName == sourceFolder.folderName
            assert self.folderCreated.targetFolderSize == sourceFolder.folderSize
            assert self.folderCreated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderCreated.targetId == 55
            assert self.folderCreated.targetFolderSize == sourceFolder.folderSize

        self.folderCreated.lock()
        assert self.folderCreated.set_target_from_folder(sourceFolder) == False
        assert self.folderCreated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderCreated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderCreated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderCreated.targetFolderPath == "data/updated"
        assert self.folderCreated.targetFolderName == "updated"
        assert self.folderCreated.targetFolderSize == 88
        assert self.folderCreated.targetFolderFileCount == 8
        assert self.folderCreated.targetId == 43
        assert self.folderCreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderCreated(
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
            event="folder created_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderCreated_identity",
            description="instance of folder created event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderCreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder created event_identity",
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
                FolderCreated.__init_from_dict__(instance.to_dict()),
                FolderCreated.__init_from_json__(instance.to_json()),
                FolderCreated.__init_from_bytes__(instance.to_bytes())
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
