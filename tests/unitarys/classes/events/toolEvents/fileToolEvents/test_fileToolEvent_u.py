"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.fileToolEvents.fileToolEvent import *

class Test_fileToolEvent_u(unittest.TestCase):
    """
        testing class of the FileToolEvent

            attribute:
                fileToolEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    filePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_filePath_conformity
                        check_fileAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileToolEvent = FileToolEvent(
            id=1,
            filePath="data/report.txt",
            fileAction="read",
            targetToolId=100,
            targetToolType="fileTool",
            targetToolName="file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileToolEvent",
            event="file tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileToolEvent, FileToolEvent)
        assert isinstance(self.fileToolEvent, ToolEvent)
        assert isinstance(self.fileToolEvent, ClassEvent)
        assert isinstance(self.fileToolEvent, Event)
        assert isinstance(self.fileToolEvent, MainClass)
        assert isinstance(self.fileToolEvent, Exception)

        assert self.fileToolEvent.id == 1
        assert self.fileToolEvent.filePath == "data/report.txt"
        assert self.fileToolEvent.fileAction == "read"
        assert self.fileToolEvent.targetToolId == 100
        assert self.fileToolEvent.targetToolType == "fileTool"
        assert self.fileToolEvent.targetToolName == "file manager"
        assert self.fileToolEvent.targetToolVersion == "2.0.1"
        assert self.fileToolEvent.targetId == 42
        assert self.fileToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileToolEvent.eventType == "fileToolEvent"
        assert self.fileToolEvent.event == "file tool event"
        assert self.fileToolEvent.classType == "FileToolEvent"
        assert self.fileToolEvent.className == "FileToolEvent"
        assert self.fileToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.filePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "fileToolEvent"
        assert defaultEvt.event == "file tool event"
        assert defaultEvt.classType == "FileToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileToolEvent(filePath=123)
        with self.assertRaises(TypeError):
            FileToolEvent(fileAction=123)
        with self.assertRaises(TypeError):
            FileToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileToolEvent.to_dict()
        createdEvent = FileToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.filePath == "data/report.txt"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileToolEvent.__init_from_dict__({"filePath": "data/report.txt"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileToolEvent.to_json()
        createdEvent = FileToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.txt"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileToolEvent.__init_from_json__(json.dumps({"filePath": "data/report.txt"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileToolEvent.to_bytes()
        createdEvent = FileToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.txt"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileToolEvent.__init_from_bytes__(json.dumps({"filePath": "data/report.txt"}).encode(BYTES_ENCODING))


    ###properties###
    def test_filePath(self):
        assert self.fileToolEvent.filePath == "data/report.txt"

    def test_filePath_setter(self):
        self.fileToolEvent.filePath = "updated"
        assert self.fileToolEvent.filePath == "updated"

        self.fileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileToolEvent.filePath = "blocked"
        self.fileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileToolEvent.filePath = 123

    def test_fileAction(self):
        assert self.fileToolEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.fileToolEvent.fileAction = "updated"
        assert self.fileToolEvent.fileAction == "updated"

        self.fileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileToolEvent.fileAction = "blocked"
        self.fileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileToolEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_filePath_conformity(self):
        assert self.fileToolEvent.check_filePath_conformity() == True
        with mock.patch.object(self.fileToolEvent, "_filePath", new=123):
            assert self.fileToolEvent.check_filePath_conformity() == False
            assert self.fileToolEvent.check_attributes_conformity() == False
            assert self.fileToolEvent.to_dict() == {}
            assert str(self.fileToolEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.fileToolEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.fileToolEvent, "_fileAction", new=123):
            assert self.fileToolEvent.check_fileAction_conformity() == False
            assert self.fileToolEvent.check_attributes_conformity() == False
            assert self.fileToolEvent.to_dict() == {}
            assert str(self.fileToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.fileToolEvent.check_attributes_conformity() == True

        with patch.object(ToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "filePath": "updated_filePath",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileToolEvent.update(updateData) == True
        assert self.fileToolEvent.id == 99
        assert self.fileToolEvent.filePath == "updated_filePath"
        assert self.fileToolEvent.fileAction == "updated_fileAction"
        assert self.fileToolEvent.targetId == 88

        assert self.fileToolEvent.update(False) == False
        assert self.fileToolEvent.update({"unknownOnly": 123}) == False

        self.fileToolEvent._readOnly = True
        assert self.fileToolEvent.update(updateData) == False
        self.fileToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.fileToolEvent.to_dict()
        assert data["filePath"] == "data/report.txt"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.fileToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.fileToolEvent.to_dict()
        data["filePath"] = "loaded_filePath"
        data["fileAction"] = "loaded_fileAction"
        assert self.fileToolEvent.from_dict(data) == True
        assert self.fileToolEvent.filePath == "loaded_filePath"
        assert self.fileToolEvent.fileAction == "loaded_fileAction"

        assert self.fileToolEvent.from_dict(False) == False
        assert self.fileToolEvent.from_dict({"bad": "dict"}) == False

        self.fileToolEvent._readOnly = True
        assert self.fileToolEvent.from_dict(data) == False
        self.fileToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileToolEvent)
        assert "id: 1" in strOutput
        assert "filePath: data/report.txt" in strOutput
        assert "fileAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = FileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.fileToolEvent.set_target_from_tool, self.fileToolEvent.set_target_from_instance):
            self.fileToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.fileToolEvent.targetId == 55
            assert self.fileToolEvent.targetClassUuid == sourceTool.uuid
            assert self.fileToolEvent.targetClassName == "CustomTool"
            assert self.fileToolEvent.targetClassId == 12
            assert self.fileToolEvent.targetClassCode == 0x120
            assert self.fileToolEvent.targetToolId == 77
            assert self.fileToolEvent.targetToolType == "customTool"
            assert self.fileToolEvent.targetToolName == "custom scanner"
            assert self.fileToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.fileToolEvent.targetId == 55
            assert self.fileToolEvent.targetToolId == 77

        self.fileToolEvent.lock()
        assert self.fileToolEvent.set_target_from_tool(sourceTool) == False
        assert self.fileToolEvent.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.fileToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "fileTool"
        assert data["targetToolName"] == "file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FileToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "fileTool"
        assert rebuilt.targetToolName == "file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.fileToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileToolEvent.targetToolId == 88
        assert self.fileToolEvent.targetToolType == "updatedTool"
        assert self.fileToolEvent.targetToolName == "updated name"
        assert self.fileToolEvent.targetToolVersion == "2.0.4"
        assert self.fileToolEvent.targetId == 43
        assert self.fileToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileToolEvent(
            filePath="_identity",
            fileAction="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileToolEvent_identity",
            event="file tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileToolEvent_identity",
            description="instance of file tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file tool event_identity",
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
                FileToolEvent.__init_from_dict__(instance.to_dict()),
                FileToolEvent.__init_from_json__(instance.to_json()),
                FileToolEvent.__init_from_bytes__(instance.to_bytes())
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
