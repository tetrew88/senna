"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderDeserialized import *

class Test_folderDeserialized_u(unittest.TestCase):
    """
        testing class of the FolderDeserialized

            attribute:
                folderDeserialized: class to test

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
        self.folderDeserialized = FolderDeserialized(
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
            eventType="folderDeserialized",
            event="folder deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderDeserialized, FolderDeserialized)
        assert isinstance(self.folderDeserialized, FolderSerializationEvent)
        assert isinstance(self.folderDeserialized, ClassSerializationEvent)
        assert isinstance(self.folderDeserialized, FolderEvent)
        assert isinstance(self.folderDeserialized, ClassEvent)
        assert isinstance(self.folderDeserialized, Event)
        assert isinstance(self.folderDeserialized, MainClass)
        assert isinstance(self.folderDeserialized, Exception)

        assert self.folderDeserialized.id == 1
        assert self.folderDeserialized.serializationFormat == "json"
        assert self.folderDeserialized.targetFolderPath == "data/reports"
        assert self.folderDeserialized.targetFolderName == "reports"
        assert self.folderDeserialized.targetFolderSize == 100
        assert self.folderDeserialized.targetFolderFileCount == 12
        assert self.folderDeserialized.targetId == 42
        assert self.folderDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.folderDeserialized.targetClassName == "TestTargetFolder"
        assert self.folderDeserialized.targetClassId == 10
        assert self.folderDeserialized.targetClassCode == 0x100
        assert self.folderDeserialized.eventType == "folderDeserialized"
        assert self.folderDeserialized.event == "folder deserialized"
        assert self.folderDeserialized.classType == "FolderDeserialized"
        assert self.folderDeserialized.className == "FolderDeserialized"
        assert self.folderDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderDeserialized = FolderDeserialized(readOnly=False)
        assert defaultFolderDeserialized.id == 0
        assert defaultFolderDeserialized.serializationFormat == "json"
        assert defaultFolderDeserialized.targetId == 0
        assert defaultFolderDeserialized.targetClassUuid == ""
        assert defaultFolderDeserialized.eventType == "folderSerializationEvent"
        assert defaultFolderDeserialized.event == "folder deserialized"
        assert defaultFolderDeserialized.classType == "FolderDeserialized"
        assert defaultFolderDeserialized.className == "FolderDeserialized"
        assert defaultFolderDeserialized.isConform == True

        with self.assertRaises(FolderDeserialized):
            raise defaultFolderDeserialized
        with self.assertRaises(FolderSerializationEvent):
            raise defaultFolderDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFolderDeserialized
        with self.assertRaises(FolderEvent):
            raise defaultFolderDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFolderDeserialized
        with self.assertRaises(Event):
            raise defaultFolderDeserialized

        with self.assertRaises(TypeError):
            FolderDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            FolderDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderDeserialized.to_dict()
        createdEvent = FolderDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderDeserialized)
        assert isinstance(createdEvent, FolderSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "folderDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderDeserialized.to_json()
        createdEvent = FolderDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderDeserialized)
        assert isinstance(createdEvent, FolderSerializationEvent)
        assert createdEvent.id == self.folderDeserialized.id
        assert createdEvent.serializationFormat == self.folderDeserialized.serializationFormat
        assert createdEvent.targetId == self.folderDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderDeserialized.to_bytes()
        createdEvent = FolderDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderDeserialized)
        assert isinstance(createdEvent, FolderSerializationEvent)
        assert createdEvent.id == self.folderDeserialized.id
        assert createdEvent.serializationFormat == self.folderDeserialized.serializationFormat
        assert createdEvent.targetId == self.folderDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderDeserialized.set_target_from_folder, self.folderDeserialized.set_target_from_instance):
            self.folderDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderDeserialized.targetId == 55
            assert self.folderDeserialized.targetClassUuid == sourceFolder.uuid
            assert self.folderDeserialized.targetClassName == "CustomFolder"
            assert self.folderDeserialized.targetClassId == 12
            assert self.folderDeserialized.targetClassCode == 0x120
            assert self.folderDeserialized.targetFolderPath == sourceFolder.folderPath
            assert self.folderDeserialized.targetFolderName == sourceFolder.folderName
            assert self.folderDeserialized.targetFolderSize == sourceFolder.folderSize
            assert self.folderDeserialized.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderDeserialized.targetId == 55
            assert self.folderDeserialized.targetFolderSize == sourceFolder.folderSize

        self.folderDeserialized.lock()
        assert self.folderDeserialized.set_target_from_folder(sourceFolder) == False
        assert self.folderDeserialized.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderDeserialized.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderDeserialized.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderDeserialized.targetFolderPath == "data/updated"
        assert self.folderDeserialized.targetFolderName == "updated"
        assert self.folderDeserialized.targetFolderSize == 88
        assert self.folderDeserialized.targetFolderFileCount == 8
        assert self.folderDeserialized.targetId == 43
        assert self.folderDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDeserialized(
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
            event="folder deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDeserialized_identity",
            description="instance of folder deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder deserialized event_identity",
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
                FolderDeserialized.__init_from_dict__(instance.to_dict()),
                FolderDeserialized.__init_from_json__(instance.to_json()),
                FolderDeserialized.__init_from_bytes__(instance.to_bytes())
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
