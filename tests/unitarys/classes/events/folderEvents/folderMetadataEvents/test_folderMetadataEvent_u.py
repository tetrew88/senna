"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderMetadataEvents.folderMetadataEvent import *

class Test_folderMetadataEvent_u(unittest.TestCase):
    """
        testing class of the FolderMetadataEvent

            attribute:
                folderMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.folderMetadataEvent = FolderMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="folder metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderMetadataEvent, FolderMetadataEvent)
        assert isinstance(self.folderMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.folderMetadataEvent, FolderEvent)
        assert isinstance(self.folderMetadataEvent, ClassEvent)
        assert isinstance(self.folderMetadataEvent, Event)
        assert isinstance(self.folderMetadataEvent, MainClass)
        assert isinstance(self.folderMetadataEvent, Exception)

        assert self.folderMetadataEvent.id == 1
        assert self.folderMetadataEvent.metadataField == "extraData"
        assert self.folderMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.folderMetadataEvent.targetFolderPath == "data/reports"
        assert self.folderMetadataEvent.targetFolderName == "reports"
        assert self.folderMetadataEvent.targetFolderSize == 100
        assert self.folderMetadataEvent.targetFolderFileCount == 12
        assert self.folderMetadataEvent.targetId == 42
        assert self.folderMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderMetadataEvent.eventType == "folderMetadataEvent"
        assert self.folderMetadataEvent.classType == "FolderMetadataEvent"
        assert self.folderMetadataEvent.className == "FolderMetadataEvent"
        assert self.folderMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "folderMetadataEvent"
        assert defaultEvent.event == "folder metadata event"
        assert defaultEvent.classType == "FolderMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            FolderMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FolderMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderMetadataEvent.to_dict()
        createdEvent = FolderMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderMetadataEvent.to_json()
        createdEvent = FolderMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == self.folderMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.folderMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderMetadataEvent.to_bytes()
        createdEvent = FolderMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderMetadataEvent)
        assert createdEvent.metadataField == self.folderMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.folderMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.folderMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.folderMetadataEvent.metadataField = "description"
        assert self.folderMetadataEvent.metadataField == "description"

        self.folderMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderMetadataEvent.metadataField = "blocked"
        self.folderMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.folderMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.folderMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.folderMetadataEvent.modifiedKeys == ["host", "port"]

        self.folderMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderMetadataEvent.modifiedKeys = ["blocked"]
        self.folderMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.folderMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.folderMetadataEvent, "_metadataField", new=123):
            assert self.folderMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.folderMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.folderMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.folderMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.folderMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.folderMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderMetadataEvent.update(updateData) == True
        assert self.folderMetadataEvent.id == 99
        assert self.folderMetadataEvent.metadataField == "sourceName"
        assert self.folderMetadataEvent.modifiedKeys == ["origin"]
        assert self.folderMetadataEvent.targetId == 88

        assert self.folderMetadataEvent.update(False) == False
        assert self.folderMetadataEvent.update({"unknownOnly": 123}) == False

        self.folderMetadataEvent._readOnly = True
        assert self.folderMetadataEvent.update(updateData) == False
        self.folderMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.folderMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderMetadataEvent, 'check_conformity', return_value=False):
            assert self.folderMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.folderMetadataEvent.from_dict(data) == True
        assert self.folderMetadataEvent.metadataField == "description"
        assert self.folderMetadataEvent.modifiedKeys == ["summary"]

        assert self.folderMetadataEvent.from_dict(False) == False
        assert self.folderMetadataEvent.from_dict({"bad": "dict"}) == False

        self.folderMetadataEvent._readOnly = True
        assert self.folderMetadataEvent.from_dict(data) == False
        self.folderMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.folderMetadataEvent) == "class not conform"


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

        for setTarget in (self.folderMetadataEvent.set_target_from_folder, self.folderMetadataEvent.set_target_from_instance):
            self.folderMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderMetadataEvent.targetId == 55
            assert self.folderMetadataEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderMetadataEvent.targetClassName == "CustomFolder"
            assert self.folderMetadataEvent.targetClassId == 12
            assert self.folderMetadataEvent.targetClassCode == 0x120
            assert self.folderMetadataEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderMetadataEvent.targetFolderName == sourceFolder.folderName
            assert self.folderMetadataEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderMetadataEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderMetadataEvent.targetId == 55
            assert self.folderMetadataEvent.targetFolderSize == sourceFolder.folderSize

        self.folderMetadataEvent.lock()
        assert self.folderMetadataEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderMetadataEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderMetadataEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderMetadataEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderMetadataEvent.targetFolderPath == "data/updated"
        assert self.folderMetadataEvent.targetFolderName == "updated"
        assert self.folderMetadataEvent.targetFolderSize == 88
        assert self.folderMetadataEvent.targetFolderFileCount == 8
        assert self.folderMetadataEvent.targetId == 43
        assert self.folderMetadataEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderMetadataEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderMetadataEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderMetadataEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderMetadataEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderMetadataEvent, attrName, new=badValue):
                assert self.folderMetadataEvent.check_attributes_conformity() == False
                assert self.folderMetadataEvent.to_dict() == {}
                assert str(self.folderMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderMetadataEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderMetadataEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            event="folder metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderMetadataEvent_identity",
            description="instance of folder metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder metadata event_identity",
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
                FolderMetadataEvent.__init_from_dict__(instance.to_dict()),
                FolderMetadataEvent.__init_from_json__(instance.to_json()),
                FolderMetadataEvent.__init_from_bytes__(instance.to_bytes())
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


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = FolderMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys
