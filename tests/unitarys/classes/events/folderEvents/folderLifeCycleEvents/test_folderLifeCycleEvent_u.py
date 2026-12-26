"""extra import"""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderLifeCycleEvents.folderLifeCycleEvent import *

class Test_folderLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the FolderLifeCycleEvent

            attribute:
                folderLifeCycleEvent: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderLifeCycleEvent = FolderLifeCycleEvent(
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
            event="folder life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderLifeCycleEvent, FolderLifeCycleEvent)
        assert isinstance(self.folderLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.folderLifeCycleEvent, FolderEvent)
        assert isinstance(self.folderLifeCycleEvent, ClassEvent)
        assert isinstance(self.folderLifeCycleEvent, Event)
        assert isinstance(self.folderLifeCycleEvent, MainClass)
        assert isinstance(self.folderLifeCycleEvent, Exception)

        assert self.folderLifeCycleEvent.id == 1
        assert self.folderLifeCycleEvent.targetFolderPath == "data/reports"
        assert self.folderLifeCycleEvent.targetFolderName == "reports"
        assert self.folderLifeCycleEvent.targetFolderSize == 100
        assert self.folderLifeCycleEvent.targetFolderFileCount == 12
        assert self.folderLifeCycleEvent.targetId == 42
        assert self.folderLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderLifeCycleEvent.targetClassName == "TestTargetFolder"
        assert self.folderLifeCycleEvent.targetClassId == 10
        assert self.folderLifeCycleEvent.targetClassCode == 0x100
        assert self.folderLifeCycleEvent.eventType == "folderLifeCycleEvent"
        assert self.folderLifeCycleEvent.event == "folder life cycle event"
        assert self.folderLifeCycleEvent.classType == "FolderLifeCycleEvent"
        assert self.folderLifeCycleEvent.className == "FolderLifeCycleEvent"
        assert self.folderLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "folderLifeCycleEvent"
        assert defaultEvent.event == "folder life cycle event"
        assert defaultEvent.classType == "FolderLifeCycleEvent"
        assert defaultEvent.className == "FolderLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderLifeCycleEvent.to_dict()
        createdEvent = FolderLifeCycleEvent.__init_from_dict__(validDict)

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
            FolderLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderLifeCycleEvent.to_json()
        createdEvent = FolderLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.folderLifeCycleEvent.id
        assert createdEvent.targetId == self.folderLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderLifeCycleEvent.to_bytes()
        createdEvent = FolderLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.folderLifeCycleEvent.id
        assert createdEvent.targetId == self.folderLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderLifeCycleEvent.set_target_from_folder, self.folderLifeCycleEvent.set_target_from_instance):
            self.folderLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderLifeCycleEvent.targetId == 55
            assert self.folderLifeCycleEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderLifeCycleEvent.targetClassName == "CustomFolder"
            assert self.folderLifeCycleEvent.targetClassId == 12
            assert self.folderLifeCycleEvent.targetClassCode == 0x120
            assert self.folderLifeCycleEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderLifeCycleEvent.targetFolderName == sourceFolder.folderName
            assert self.folderLifeCycleEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderLifeCycleEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderLifeCycleEvent.targetId == 55
            assert self.folderLifeCycleEvent.targetFolderSize == sourceFolder.folderSize

        self.folderLifeCycleEvent.lock()
        assert self.folderLifeCycleEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderLifeCycleEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderLifeCycleEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderLifeCycleEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderLifeCycleEvent.targetFolderPath == "data/updated"
        assert self.folderLifeCycleEvent.targetFolderName == "updated"
        assert self.folderLifeCycleEvent.targetFolderSize == 88
        assert self.folderLifeCycleEvent.targetFolderFileCount == 8
        assert self.folderLifeCycleEvent.targetId == 43
        assert self.folderLifeCycleEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderLifeCycleEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderLifeCycleEvent, attrName, new=badValue):
                assert self.folderLifeCycleEvent.check_attributes_conformity() == False
                assert self.folderLifeCycleEvent.to_dict() == {}
                assert str(self.folderLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderLifeCycleEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderLifeCycleEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderLifeCycleEvent(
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
            event="folder life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderLifeCycleEvent_identity",
            description="instance of folder life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder life cycle event_identity",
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
                FolderLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                FolderLifeCycleEvent.__init_from_json__(instance.to_json()),
                FolderLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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
