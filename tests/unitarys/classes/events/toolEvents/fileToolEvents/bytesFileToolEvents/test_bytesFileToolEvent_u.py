"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.toolEvents.fileToolEvents.bytesFileToolEvents.bytesFileToolEvent import *

class Test_bytesFileToolEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileToolEvent

            attribute:
                bytesFileToolEvent: class to test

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
        self.bytesFileToolEvent = BytesFileToolEvent(
            id=1,
            filePath="data/report.bin",
            fileAction="read",
            targetToolId=100,
            targetToolType="bytesFileTool",
            targetToolName="bytes file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileToolEvent",
            event="bytes file tool event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileToolEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileToolEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["bytesFileToolEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileToolEvent, BytesFileToolEvent)
        assert isinstance(self.bytesFileToolEvent, FileToolEvent)
        assert isinstance(self.bytesFileToolEvent, ToolEvent)
        assert isinstance(self.bytesFileToolEvent, ClassEvent)
        assert isinstance(self.bytesFileToolEvent, Event)
        assert isinstance(self.bytesFileToolEvent, MainClass)
        assert isinstance(self.bytesFileToolEvent, Exception)

        assert self.bytesFileToolEvent.id == 1
        assert self.bytesFileToolEvent.filePath == "data/report.bin"
        assert self.bytesFileToolEvent.fileAction == "read"
        assert self.bytesFileToolEvent.targetToolId == 100
        assert self.bytesFileToolEvent.targetToolType == "bytesFileTool"
        assert self.bytesFileToolEvent.targetToolName == "bytes file manager"
        assert self.bytesFileToolEvent.targetToolVersion == "2.0.1"
        assert self.bytesFileToolEvent.targetId == 42
        assert self.bytesFileToolEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileToolEvent.eventType == "bytesFileToolEvent"
        assert self.bytesFileToolEvent.event == "bytes file tool event"
        assert self.bytesFileToolEvent.classType == "BytesFileToolEvent"
        assert self.bytesFileToolEvent.className == "BytesFileToolEvent"
        assert self.bytesFileToolEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileToolEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.filePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileToolEvent"
        assert defaultEvt.event == "bytes file tool event"
        assert defaultEvt.classType == "BytesFileToolEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileToolEvent):
            raise defaultEvt
        with self.assertRaises(FileToolEvent):
            raise defaultEvt
        with self.assertRaises(ToolEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileToolEvent(filePath=123)
        with self.assertRaises(TypeError):
            BytesFileToolEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileToolEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileToolEvent.to_dict()
        createdEvent = BytesFileToolEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.filePath == "data/report.bin"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileToolEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileToolEvent.__init_from_dict__({"filePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileToolEvent.to_json()
        createdEvent = BytesFileToolEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.bin"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileToolEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileToolEvent.__init_from_json__(json.dumps({"filePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileToolEvent.to_bytes()
        createdEvent = BytesFileToolEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileToolEvent)
        assert isinstance(createdEvent, FileToolEvent)
        assert isinstance(createdEvent, ToolEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.filePath == "data/report.bin"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileToolEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileToolEvent.__init_from_bytes__(json.dumps({"filePath": "data/report.bin"}).encode(BYTES_ENCODING))


    ###properties###
    def test_filePath(self):
        assert self.bytesFileToolEvent.filePath == "data/report.bin"

    def test_filePath_setter(self):
        self.bytesFileToolEvent.filePath = "updated"
        assert self.bytesFileToolEvent.filePath == "updated"

        self.bytesFileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileToolEvent.filePath = "blocked"
        self.bytesFileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileToolEvent.filePath = 123

    def test_fileAction(self):
        assert self.bytesFileToolEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.bytesFileToolEvent.fileAction = "updated"
        assert self.bytesFileToolEvent.fileAction == "updated"

        self.bytesFileToolEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileToolEvent.fileAction = "blocked"
        self.bytesFileToolEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileToolEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_filePath_conformity(self):
        assert self.bytesFileToolEvent.check_filePath_conformity() == True
        with mock.patch.object(self.bytesFileToolEvent, "_filePath", new=123):
            assert self.bytesFileToolEvent.check_filePath_conformity() == False
            assert self.bytesFileToolEvent.check_attributes_conformity() == False
            assert self.bytesFileToolEvent.to_dict() == {}
            assert str(self.bytesFileToolEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.bytesFileToolEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.bytesFileToolEvent, "_fileAction", new=123):
            assert self.bytesFileToolEvent.check_fileAction_conformity() == False
            assert self.bytesFileToolEvent.check_attributes_conformity() == False
            assert self.bytesFileToolEvent.to_dict() == {}
            assert str(self.bytesFileToolEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.bytesFileToolEvent.check_attributes_conformity() == True

        with patch.object(FileToolEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileToolEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "filePath": "updated_filePath",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileToolEvent.update(updateData) == True
        assert self.bytesFileToolEvent.id == 99
        assert self.bytesFileToolEvent.filePath == "updated_filePath"
        assert self.bytesFileToolEvent.fileAction == "updated_fileAction"
        assert self.bytesFileToolEvent.targetId == 88

        assert self.bytesFileToolEvent.update(False) == False
        assert self.bytesFileToolEvent.update({"unknownOnly": 123}) == False

        self.bytesFileToolEvent._readOnly = True
        assert self.bytesFileToolEvent.update(updateData) == False
        self.bytesFileToolEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileToolEvent.to_dict()
        assert data["filePath"] == "data/report.bin"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.bytesFileToolEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.bytesFileToolEvent.to_dict()
        data["filePath"] = "loaded_filePath"
        data["fileAction"] = "loaded_fileAction"
        assert self.bytesFileToolEvent.from_dict(data) == True
        assert self.bytesFileToolEvent.filePath == "loaded_filePath"
        assert self.bytesFileToolEvent.fileAction == "loaded_fileAction"

        assert self.bytesFileToolEvent.from_dict(False) == False
        assert self.bytesFileToolEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileToolEvent._readOnly = True
        assert self.bytesFileToolEvent.from_dict(data) == False
        self.bytesFileToolEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileToolEvent)
        assert "id: 1" in strOutput
        assert "filePath: data/report.bin" in strOutput
        assert "fileAction: read" in strOutput


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = BytesFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.bytesFileToolEvent.set_target_from_tool, self.bytesFileToolEvent.set_target_from_instance):
            self.bytesFileToolEvent.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.bytesFileToolEvent.targetId == 55
            assert self.bytesFileToolEvent.targetClassUuid == sourceTool.uuid
            assert self.bytesFileToolEvent.targetClassName == "CustomTool"
            assert self.bytesFileToolEvent.targetClassId == 12
            assert self.bytesFileToolEvent.targetClassCode == 0x120
            assert self.bytesFileToolEvent.targetToolId == 77
            assert self.bytesFileToolEvent.targetToolType == "customTool"
            assert self.bytesFileToolEvent.targetToolName == "custom scanner"
            assert self.bytesFileToolEvent.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.bytesFileToolEvent.targetId == 55
            assert self.bytesFileToolEvent.targetToolId == 77

        self.bytesFileToolEvent.lock()
        assert self.bytesFileToolEvent.set_target_from_tool(sourceTool) == False
        assert self.bytesFileToolEvent.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = BytesFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.bytesFileToolEvent.set_target_from_tool(brokenTool) == False
            assert self.bytesFileToolEvent.set_target_from_instance(brokenTool) == False

        assert self.bytesFileToolEvent.targetId == 42
        assert self.bytesFileToolEvent.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.bytesFileToolEvent.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "bytesFileTool"
        assert data["targetToolName"] == "bytes file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = BytesFileToolEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "bytesFileTool"
        assert rebuilt.targetToolName == "bytes file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.bytesFileToolEvent.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileToolEvent.targetToolId == 88
        assert self.bytesFileToolEvent.targetToolType == "updatedTool"
        assert self.bytesFileToolEvent.targetToolName == "updated name"
        assert self.bytesFileToolEvent.targetToolVersion == "2.0.4"
        assert self.bytesFileToolEvent.targetId == 43
        assert self.bytesFileToolEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileToolEvent(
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
            eventType="bytesFileToolEvent_identity",
            event="bytes file tool event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="BytesFileToolEvent_identity",
            description="instance of bytes file tool event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="BytesFileToolEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file tool event_identity",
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
                BytesFileToolEvent.__init_from_dict__(instance.to_dict()),
                BytesFileToolEvent.__init_from_json__(instance.to_json()),
                BytesFileToolEvent.__init_from_bytes__(instance.to_bytes())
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
