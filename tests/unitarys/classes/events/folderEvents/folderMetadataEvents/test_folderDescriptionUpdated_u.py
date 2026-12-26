"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderDescriptionUpdated import *

class Test_folderDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the FolderDescriptionUpdated

            attribute:
                folderDescriptionUpdated: class to test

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
        self.folderDescriptionUpdated = FolderDescriptionUpdated(
            id=1,
            metadataField="description",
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
            event="folder description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderDescriptionUpdated, FolderDescriptionUpdated)
        assert isinstance(self.folderDescriptionUpdated, FolderMetadataEvent)
        assert isinstance(self.folderDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.folderDescriptionUpdated, FolderEvent)
        assert isinstance(self.folderDescriptionUpdated, ClassEvent)
        assert isinstance(self.folderDescriptionUpdated, Event)
        assert isinstance(self.folderDescriptionUpdated, MainClass)
        assert isinstance(self.folderDescriptionUpdated, Exception)

        assert self.folderDescriptionUpdated.id == 1
        assert self.folderDescriptionUpdated.metadataField == "description"
        assert self.folderDescriptionUpdated.modifiedKeys == []
        assert self.folderDescriptionUpdated.targetFolderPath == "data/reports"
        assert self.folderDescriptionUpdated.targetFolderName == "reports"
        assert self.folderDescriptionUpdated.targetFolderSize == 100
        assert self.folderDescriptionUpdated.targetFolderFileCount == 12
        assert self.folderDescriptionUpdated.targetId == 42
        assert self.folderDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.folderDescriptionUpdated.eventType == "folderMetadataEvent"
        assert self.folderDescriptionUpdated.event == "folder description updated"
        assert self.folderDescriptionUpdated.classType == "FolderDescriptionUpdated"
        assert self.folderDescriptionUpdated.className == "FolderDescriptionUpdated"
        assert self.folderDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderMetadataEvent"
        assert defaultEvt.event == "folder description updated"
        assert defaultEvt.classType == "FolderDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderDescriptionUpdated):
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
            FolderDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            FolderDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FolderDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderDescriptionUpdated.to_dict()
        createdEvent = FolderDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderDescriptionUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderDescriptionUpdated.to_json()
        createdEvent = FolderDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderDescriptionUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderDescriptionUpdated.to_bytes()
        createdEvent = FolderDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderDescriptionUpdated)
        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.folderDescriptionUpdated.set_target_from_folder, self.folderDescriptionUpdated.set_target_from_instance):
            self.folderDescriptionUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderDescriptionUpdated.targetId == 55
            assert self.folderDescriptionUpdated.targetClassUuid == sourceFolder.uuid
            assert self.folderDescriptionUpdated.targetClassName == "CustomFolder"
            assert self.folderDescriptionUpdated.targetClassId == 12
            assert self.folderDescriptionUpdated.targetClassCode == 0x120
            assert self.folderDescriptionUpdated.targetFolderPath == sourceFolder.folderPath
            assert self.folderDescriptionUpdated.targetFolderName == sourceFolder.folderName
            assert self.folderDescriptionUpdated.targetFolderSize == sourceFolder.folderSize
            assert self.folderDescriptionUpdated.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderDescriptionUpdated.targetId == 55
            assert self.folderDescriptionUpdated.targetFolderSize == sourceFolder.folderSize

        self.folderDescriptionUpdated.lock()
        assert self.folderDescriptionUpdated.set_target_from_folder(sourceFolder) == False
        assert self.folderDescriptionUpdated.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderDescriptionUpdated.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderDescriptionUpdated.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderDescriptionUpdated.targetFolderPath == "data/updated"
        assert self.folderDescriptionUpdated.targetFolderName == "updated"
        assert self.folderDescriptionUpdated.targetFolderSize == 88
        assert self.folderDescriptionUpdated.targetFolderFileCount == 8
        assert self.folderDescriptionUpdated.targetId == 43
        assert self.folderDescriptionUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            event="folder description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDescriptionUpdated_identity",
            description="instance of folder description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder description updated event_identity",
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
                FolderDescriptionUpdated.__init_from_dict__(instance.to_dict()),
                FolderDescriptionUpdated.__init_from_json__(instance.to_json()),
                FolderDescriptionUpdated.__init_from_bytes__(instance.to_bytes())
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
