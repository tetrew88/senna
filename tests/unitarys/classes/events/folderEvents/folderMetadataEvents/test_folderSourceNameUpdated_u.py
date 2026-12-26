"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderSourceNameUpdated import *

class Test_folderSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the FolderSourceNameUpdated

            attribute:
                folderSourceNameUpdated: class to test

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
        self.folderSourceNameUpdated = FolderSourceNameUpdated(
            id=1,
            metadataField="sourceName",
            modifiedKeys=[],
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
            eventType="folderMetadataEvent",
            event="folder source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderSourceNameUpdated, FolderSourceNameUpdated)
        assert isinstance(self.folderSourceNameUpdated, FolderMetadataEvent)
        assert isinstance(self.folderSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.folderSourceNameUpdated, FolderEvent)
        assert isinstance(self.folderSourceNameUpdated, ClassEvent)
        assert isinstance(self.folderSourceNameUpdated, Event)
        assert isinstance(self.folderSourceNameUpdated, MainClass)
        assert isinstance(self.folderSourceNameUpdated, Exception)

        assert self.folderSourceNameUpdated.id == 1
        assert self.folderSourceNameUpdated.metadataField == "sourceName"
        assert self.folderSourceNameUpdated.modifiedKeys == []
        assert self.folderSourceNameUpdated.targetFolderPath == "data/reports"
        assert self.folderSourceNameUpdated.targetFolderName == "reports"
        assert self.folderSourceNameUpdated.targetFolderSize == 100
        assert self.folderSourceNameUpdated.targetFolderFileCount == 12
        assert self.folderSourceNameUpdated.targetId == 42
        assert self.folderSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderSourceNameUpdated.eventType == "folderMetadataEvent"
        assert self.folderSourceNameUpdated.event == "folder source name updated"
        assert self.folderSourceNameUpdated.classType == "FolderSourceNameUpdated"
        assert self.folderSourceNameUpdated.className == "FolderSourceNameUpdated"
        assert self.folderSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderMetadataEvent"
        assert defaultEvt.event == "folder source name updated"
        assert defaultEvt.classType == "FolderSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderSourceNameUpdated):
            raise defaultEvt
        with self.assertRaises(FolderMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            FolderSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FolderSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderSourceNameUpdated.to_dict()
        createdEvent = FolderSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderSourceNameUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderSourceNameUpdated.to_json()
        createdEvent = FolderSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderSourceNameUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderSourceNameUpdated.to_bytes()
        createdEvent = FolderSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderSourceNameUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderSourceNameUpdated.set_target_from_folder, self.folderSourceNameUpdated.set_target_from_instance):
            self.folderSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderSourceNameUpdated.targetId == 55
            assert self.folderSourceNameUpdated.targetClassUuid == sourceFolder.uuid
            assert self.folderSourceNameUpdated.targetClassName == "CustomFolder"
            assert self.folderSourceNameUpdated.targetClassId == 12
            assert self.folderSourceNameUpdated.targetClassCode == 0x120
            assert self.folderSourceNameUpdated.targetFolderPath == sourceFolder.folderPath
            assert self.folderSourceNameUpdated.targetFolderName == sourceFolder.folderName
            assert self.folderSourceNameUpdated.targetFolderSize == sourceFolder.folderSize
            assert self.folderSourceNameUpdated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderSourceNameUpdated.targetId == 55
            assert self.folderSourceNameUpdated.targetFolderSize == sourceFolder.folderSize

        self.folderSourceNameUpdated.lock()
        assert self.folderSourceNameUpdated.set_target_from_folder(sourceFolder) == False
        assert self.folderSourceNameUpdated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderSourceNameUpdated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderSourceNameUpdated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderSourceNameUpdated.targetFolderPath == "data/updated"
        assert self.folderSourceNameUpdated.targetFolderName == "updated"
        assert self.folderSourceNameUpdated.targetFolderSize == 88
        assert self.folderSourceNameUpdated.targetFolderFileCount == 8
        assert self.folderSourceNameUpdated.targetId == 43
        assert self.folderSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            eventType="folderMetadataEvent_identity",
            event="folder source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderSourceNameUpdated_identity",
            description="instance of folder source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder source name updated event_identity",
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
                FolderSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                FolderSourceNameUpdated.__init_from_json__(instance.to_json()),
                FolderSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags
