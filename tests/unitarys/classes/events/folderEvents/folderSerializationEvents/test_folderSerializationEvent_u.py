"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerializationEvent import *

class Test_folderSerializationEvent_u(unittest.TestCase):
    """
        testing class of the FolderSerializationEvent

            attribute:
                folderSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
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
        self.folderSerializationEvent = FolderSerializationEvent(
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
            eventType="folderSerializationEvent",
            event="folder serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderSerializationEvent, FolderSerializationEvent)
        assert isinstance(self.folderSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.folderSerializationEvent, FolderEvent)
        assert isinstance(self.folderSerializationEvent, ClassEvent)
        assert isinstance(self.folderSerializationEvent, Event)
        assert isinstance(self.folderSerializationEvent, MainClass)
        assert isinstance(self.folderSerializationEvent, Exception)

        assert self.folderSerializationEvent.id == 1
        assert self.folderSerializationEvent.serializationFormat == "json"
        assert self.folderSerializationEvent.targetFolderPath == "data/reports"
        assert self.folderSerializationEvent.targetFolderName == "reports"
        assert self.folderSerializationEvent.targetFolderSize == 100
        assert self.folderSerializationEvent.targetFolderFileCount == 12
        assert self.folderSerializationEvent.targetId == 42
        assert self.folderSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.folderSerializationEvent.eventType == "folderSerializationEvent"
        assert self.folderSerializationEvent.classType == "FolderSerializationEvent"
        assert self.folderSerializationEvent.className == "FolderSerializationEvent"
        assert self.folderSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FolderSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "folderSerializationEvent"
        assert defaultEvent.event == "folder serialization event"
        assert defaultEvent.classType == "FolderSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FolderSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(FolderEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FolderSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            FolderSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderSerializationEvent.to_dict()
        createdEvent = FolderSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderSerializationEvent.to_json()
        createdEvent = FolderSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderSerializationEvent)
        assert createdEvent.serializationFormat == self.folderSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderSerializationEvent.to_bytes()
        createdEvent = FolderSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderSerializationEvent)
        assert createdEvent.serializationFormat == self.folderSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.folderSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.folderSerializationEvent.serializationFormat = "bytes"
        assert self.folderSerializationEvent.serializationFormat == "bytes"

        self.folderSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderSerializationEvent.serializationFormat = "dict"
        self.folderSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.folderSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.folderSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.folderSerializationEvent, "_serializationFormat", new=123):
            assert self.folderSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.folderSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.folderSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderSerializationEvent.update(updateData) == True
        assert self.folderSerializationEvent.id == 99
        assert self.folderSerializationEvent.serializationFormat == "bytes"
        assert self.folderSerializationEvent.targetId == 88

        assert self.folderSerializationEvent.update(False) == False
        assert self.folderSerializationEvent.update({"unknownOnly": 123}) == False

        self.folderSerializationEvent._readOnly = True
        assert self.folderSerializationEvent.update(updateData) == False
        self.folderSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.folderSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.folderSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderSerializationEvent, 'check_conformity', return_value=False):
            assert self.folderSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.folderSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.folderSerializationEvent.from_dict(data) == True
        assert self.folderSerializationEvent.serializationFormat == "dict"
        assert self.folderSerializationEvent.targetId == 77

        assert self.folderSerializationEvent.from_dict(False) == False
        assert self.folderSerializationEvent.from_dict({"bad": "dict"}) == False

        self.folderSerializationEvent._readOnly = True
        assert self.folderSerializationEvent.from_dict(data) == False
        self.folderSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.folderSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.folderSerializationEvent) == "class not conform"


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

        for setTarget in (self.folderSerializationEvent.set_target_from_folder, self.folderSerializationEvent.set_target_from_instance):
            self.folderSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderSerializationEvent.targetId == 55
            assert self.folderSerializationEvent.targetClassUuid == sourceFolder.uuid
            assert self.folderSerializationEvent.targetClassName == "CustomFolder"
            assert self.folderSerializationEvent.targetClassId == 12
            assert self.folderSerializationEvent.targetClassCode == 0x120
            assert self.folderSerializationEvent.targetFolderPath == sourceFolder.folderPath
            assert self.folderSerializationEvent.targetFolderName == sourceFolder.folderName
            assert self.folderSerializationEvent.targetFolderSize == sourceFolder.folderSize
            assert self.folderSerializationEvent.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderSerializationEvent.targetId == 55
            assert self.folderSerializationEvent.targetFolderSize == sourceFolder.folderSize

        self.folderSerializationEvent.lock()
        assert self.folderSerializationEvent.set_target_from_folder(sourceFolder) == False
        assert self.folderSerializationEvent.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderSerializationEvent.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderSerializationEvent.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderSerializationEvent.targetFolderPath == "data/updated"
        assert self.folderSerializationEvent.targetFolderName == "updated"
        assert self.folderSerializationEvent.targetFolderSize == 88
        assert self.folderSerializationEvent.targetFolderFileCount == 8
        assert self.folderSerializationEvent.targetId == 43
        assert self.folderSerializationEvent.readOnly == True


    def test_target_folder_creation(self):
        with self.assertRaises(TypeError):
            FolderSerializationEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderSerializationEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderSerializationEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderSerializationEvent(targetFolderFileCount="bad")


    def test_target_folder_conformity(self):
        for attrName, badValue in [
            ("_targetFolderPath", 123),
            ("_targetFolderName", 123),
            ("_targetFolderSize", "bad"),
            ("_targetFolderFileCount", "invalid"),
        ]:
            with patch.object(self.folderSerializationEvent, attrName, new=badValue):
                assert self.folderSerializationEvent.check_attributes_conformity() == False
                assert self.folderSerializationEvent.to_dict() == {}
                assert str(self.folderSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderSerializationEvent.check_attributes_conformity() == False


    def test_target_folder_str(self):
        strOutput = str(self.folderSerializationEvent)
        assert "targetFolderPath: data/reports" in strOutput
        assert "targetFolderName: reports" in strOutput
        assert "targetFolderSize: 100" in strOutput
        assert "targetFolderFileCount: 12" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderSerializationEvent(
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
            event="folder serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderSerializationEvent_identity",
            description="instance of folder serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder serialization event_identity",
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
                FolderSerializationEvent.__init_from_dict__(instance.to_dict()),
                FolderSerializationEvent.__init_from_json__(instance.to_json()),
                FolderSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
