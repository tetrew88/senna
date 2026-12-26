"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerialized import *

class Test_folderSerialized_u(unittest.TestCase):
    """
        testing class of the FolderSerialized

            attribute:
                folderSerialized: class to test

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
        self.folderSerialized = FolderSerialized(
            id=1,
            serializationFormat="json",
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
            eventType="folderSerialized",
            event="folder serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderSerialized, FolderSerialized)
        assert isinstance(self.folderSerialized, FolderSerializationEvent)
        assert isinstance(self.folderSerialized, ClassSerializationEvent)
        assert isinstance(self.folderSerialized, FolderEvent)
        assert isinstance(self.folderSerialized, ClassEvent)
        assert isinstance(self.folderSerialized, Event)
        assert isinstance(self.folderSerialized, MainClass)
        assert isinstance(self.folderSerialized, Exception)

        assert self.folderSerialized.id == 1
        assert self.folderSerialized.serializationFormat == "json"
        assert self.folderSerialized.targetFolderPath == "data/reports"
        assert self.folderSerialized.targetFolderName == "reports"
        assert self.folderSerialized.targetFolderSize == 100
        assert self.folderSerialized.targetFolderFileCount == 12
        assert self.folderSerialized.targetId == 42
        assert self.folderSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.folderSerialized.targetClassName == "TestTargetFolder"
        assert self.folderSerialized.targetClassId == 10
        assert self.folderSerialized.targetClassCode == 0x100
        assert self.folderSerialized.eventType == "folderSerialized"
        assert self.folderSerialized.event == "folder serialized"
        assert self.folderSerialized.classType == "FolderSerialized"
        assert self.folderSerialized.className == "FolderSerialized"
        assert self.folderSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderSerialized = FolderSerialized(readOnly=False)
        assert defaultFolderSerialized.id == 0
        assert defaultFolderSerialized.serializationFormat == "json"
        assert defaultFolderSerialized.targetId == 0
        assert defaultFolderSerialized.targetClassUuid == ""
        assert defaultFolderSerialized.eventType == "folderSerializationEvent"
        assert defaultFolderSerialized.event == "folder serialized"
        assert defaultFolderSerialized.classType == "FolderSerialized"
        assert defaultFolderSerialized.className == "FolderSerialized"
        assert defaultFolderSerialized.isConform == True

        with self.assertRaises(FolderSerialized):
            raise defaultFolderSerialized
        with self.assertRaises(FolderSerializationEvent):
            raise defaultFolderSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFolderSerialized
        with self.assertRaises(FolderEvent):
            raise defaultFolderSerialized
        with self.assertRaises(ClassEvent):
            raise defaultFolderSerialized
        with self.assertRaises(Event):
            raise defaultFolderSerialized

        with self.assertRaises(TypeError):
            FolderSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            FolderSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderSerialized.to_dict()
        createdEvent = FolderSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderSerialized)
        assert isinstance(createdEvent, FolderSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "folderSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderSerialized.to_json()
        createdEvent = FolderSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderSerialized)
        assert isinstance(createdEvent, FolderSerializationEvent)
        assert createdEvent.id == self.folderSerialized.id
        assert createdEvent.serializationFormat == self.folderSerialized.serializationFormat
        assert createdEvent.targetId == self.folderSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderSerialized.to_bytes()
        createdEvent = FolderSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderSerialized)
        assert isinstance(createdEvent, FolderSerializationEvent)
        assert createdEvent.id == self.folderSerialized.id
        assert createdEvent.serializationFormat == self.folderSerialized.serializationFormat
        assert createdEvent.targetId == self.folderSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderSerialized.set_target_from_folder, self.folderSerialized.set_target_from_instance):
            self.folderSerialized.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderSerialized.targetId == 55
            assert self.folderSerialized.targetClassUuid == sourceFolder.uuid
            assert self.folderSerialized.targetClassName == "CustomFolder"
            assert self.folderSerialized.targetClassId == 12
            assert self.folderSerialized.targetClassCode == 0x120
            assert self.folderSerialized.targetFolderPath == sourceFolder.folderPath
            assert self.folderSerialized.targetFolderName == sourceFolder.folderName
            assert self.folderSerialized.targetFolderSize == sourceFolder.folderSize
            assert self.folderSerialized.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderSerialized.targetId == 55
            assert self.folderSerialized.targetFolderSize == sourceFolder.folderSize

        self.folderSerialized.lock()
        assert self.folderSerialized.set_target_from_folder(sourceFolder) == False
        assert self.folderSerialized.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderSerialized.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderSerialized.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderSerialized.targetFolderPath == "data/updated"
        assert self.folderSerialized.targetFolderName == "updated"
        assert self.folderSerialized.targetFolderSize == 88
        assert self.folderSerialized.targetFolderFileCount == 8
        assert self.folderSerialized.targetId == 43
        assert self.folderSerialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderSerialized(
            serializationFormat="json_identity",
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
            eventType="folderSerializationEvent_identity",
            event="folder serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderSerialized_identity",
            description="instance of folder serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder serialized event_identity",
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
                FolderSerialized.__init_from_dict__(instance.to_dict()),
                FolderSerialized.__init_from_json__(instance.to_json()),
                FolderSerialized.__init_from_bytes__(instance.to_bytes())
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
