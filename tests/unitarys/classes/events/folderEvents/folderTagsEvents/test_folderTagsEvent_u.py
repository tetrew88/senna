"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderTagsEvents.folderTagsEvent import *

class Test_folderTagsEvent_u(unittest.TestCase):
    """
        testing class of the FolderTagsEvent

            attribute:
                folderTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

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
        self.folderTagsEvent = FolderTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="folderTagsEvent",
            event="folder tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTagsEvent, FolderTagsEvent)
        assert isinstance(self.folderTagsEvent, ClassTagsEvent)
        assert isinstance(self.folderTagsEvent, FolderEvent)
        assert isinstance(self.folderTagsEvent, ClassEvent)
        assert isinstance(self.folderTagsEvent, Event)
        assert isinstance(self.folderTagsEvent, MainClass)
        assert isinstance(self.folderTagsEvent, Exception)

        assert self.folderTagsEvent.id == 1
        assert self.folderTagsEvent.tagAction == "added"
        assert self.folderTagsEvent.targetTag == "critical_sensor"
        assert self.folderTagsEvent.targetFolderPath == "data/reports"
        assert self.folderTagsEvent.targetFolderName == "reports"
        assert self.folderTagsEvent.targetFolderSize == 100
        assert self.folderTagsEvent.targetFolderFileCount == 12
        assert self.folderTagsEvent.targetId == 42
        assert self.folderTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderTagsEvent.targetClassName == "TestTargetFolder"
        assert self.folderTagsEvent.targetClassId == 10
        assert self.folderTagsEvent.targetClassCode == 0x100
        assert self.folderTagsEvent.eventType == "folderTagsEvent"
        assert self.folderTagsEvent.event == "folder tags event"
        assert self.folderTagsEvent.classType == "FolderTagsEvent"
        assert self.folderTagsEvent.className == "FolderTagsEvent"
        assert self.folderTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFolderTagsEvent = FolderTagsEvent(readOnly=False)
        assert defaultFolderTagsEvent.id == 0
        assert defaultFolderTagsEvent.tagAction == ""
        assert defaultFolderTagsEvent.targetTag == ""
        assert defaultFolderTagsEvent.targetId == 0
        assert defaultFolderTagsEvent.targetClassUuid == ""
        assert defaultFolderTagsEvent.eventType == "folderTagsEvent"
        assert defaultFolderTagsEvent.event == "folder tags event"
        assert defaultFolderTagsEvent.classType == "FolderTagsEvent"
        assert defaultFolderTagsEvent.className == "FolderTagsEvent"
        assert defaultFolderTagsEvent.isConform == True

        with self.assertRaises(FolderTagsEvent):
            raise defaultFolderTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFolderTagsEvent
        with self.assertRaises(FolderEvent):
            raise defaultFolderTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFolderTagsEvent

        with self.assertRaises(Event):
            raise defaultFolderTagsEvent

        with self.assertRaises(TypeError):
            FolderTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            FolderTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            FolderTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTagsEvent.to_dict()
        createdEvent = FolderTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            FolderTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderTagsEvent.to_json()
        createdEvent = FolderTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.id == self.folderTagsEvent.id
        assert createdEvent.tagAction == self.folderTagsEvent.tagAction
        assert createdEvent.targetTag == self.folderTagsEvent.targetTag
        assert createdEvent.targetId == self.folderTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            FolderTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderTagsEvent.to_bytes()
        createdEvent = FolderTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderTagsEvent)
        assert createdEvent.id == self.folderTagsEvent.id
        assert createdEvent.tagAction == self.folderTagsEvent.tagAction
        assert createdEvent.targetTag == self.folderTagsEvent.targetTag
        assert createdEvent.targetId == self.folderTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            FolderTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.folderTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.folderTagsEvent.tagAction = "removed"
        assert self.folderTagsEvent.tagAction == "removed"

        self.folderTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderTagsEvent.tagAction = "updated"
        self.folderTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.folderTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.folderTagsEvent.targetTag = "maintenance_mode"
        assert self.folderTagsEvent.targetTag == "maintenance_mode"

        self.folderTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderTagsEvent.targetTag = "blocked"
        self.folderTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.folderTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.folderTagsEvent, "_tagAction", new=123):
            assert self.folderTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.folderTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.folderTagsEvent, "_targetTag", new=123):
            assert self.folderTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderTagsEvent.check_attributes_conformity() == False

        with patch.object(self.folderTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.folderTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderTagsEvent.update(updateData) == True
        assert self.folderTagsEvent.id == 99
        assert self.folderTagsEvent.tagAction == "removed"
        assert self.folderTagsEvent.targetTag == "obsolete_tag"
        assert self.folderTagsEvent.targetId == 88

        assert self.folderTagsEvent.update(False) == False
        assert self.folderTagsEvent.update({"unknownOnly": 123}) == False

        self.folderTagsEvent._readOnly = True
        assert self.folderTagsEvent.update(updateData) == False
        self.folderTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.folderTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderTagsEvent, 'check_conformity', return_value=False):
            assert self.folderTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.folderTagsEvent.from_dict(data) == True
        assert self.folderTagsEvent.tagAction == "updated"
        assert self.folderTagsEvent.targetTag == "new_tag"

        assert self.folderTagsEvent.from_dict(False) == False
        assert self.folderTagsEvent.from_dict({"bad": "dict"}) == False

        self.folderTagsEvent._readOnly = True
        assert self.folderTagsEvent.from_dict(data) == False
        self.folderTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderTagsEvent, 'check_conformity', return_value=False):
            assert str(self.folderTagsEvent) == "class not conform"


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

        for setTarget in (self.folderTagsEvent.set_target_from_folder, self.folderTagsEvent.set_target_from_instance):
            self.folderTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderTagsEvent.targetId == 55
            assert self.folderTagsEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderTagsEvent.targetClassName == "CustomFolder"
            assert self.folderTagsEvent.targetClassId == 12
            assert self.folderTagsEvent.targetClassCode == 0x120
            assert self.folderTagsEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderTagsEvent.targetFolderName == sourceFolder.folderName
            assert self.folderTagsEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderTagsEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderTagsEvent.targetId == 55
            assert self.folderTagsEvent.targetFolderSize == sourceFolder.folderSize

        self.folderTagsEvent.lock()
        assert self.folderTagsEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderTagsEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderTagsEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderTagsEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderTagsEvent.targetFolderPath == "data/updated"
        assert self.folderTagsEvent.targetFolderName == "updated"
        assert self.folderTagsEvent.targetFolderSize == 88
        assert self.folderTagsEvent.targetFolderFileCount == 8
        assert self.folderTagsEvent.targetId == 43
        assert self.folderTagsEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderTagsEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderTagsEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderTagsEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderTagsEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderTagsEvent, attrName, new=badValue):
                assert self.folderTagsEvent.check_attributes_conformity() == False
                assert self.folderTagsEvent.to_dict() == {}
                assert str(self.folderTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderTagsEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderTagsEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="folderTagsEvent_identity",
            event="folder tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderTagsEvent_identity",
            description="instance of folder tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder tags event_identity",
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
                FolderTagsEvent.__init_from_dict__(instance.to_dict()),
                FolderTagsEvent.__init_from_json__(instance.to_json()),
                FolderTagsEvent.__init_from_bytes__(instance.to_bytes())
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
