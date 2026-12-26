"""extra import"""
import json
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.jsonLogFileToolErrors.jsonLogFileToolError import *

class Test_jsonLogFileToolError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileToolError

            attribute:
                jsonLogFileToolError: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileToolError = JsonLogFileToolError(
            id=1,
            filePath="data/report.log",
            fileAction="read",
            targetToolId=100,
            targetToolType="jsonLogFileTool",
            targetToolName="json log file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileToolError",
            event="json log file tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["jsonLogFileToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileToolError, JsonLogFileToolError)
        assert isinstance(self.jsonLogFileToolError, JsonLogFileToolEvent)
        assert isinstance(self.jsonLogFileToolError, JsonFileToolError)
        assert isinstance(self.jsonLogFileToolError, LogFileToolError)
        assert isinstance(self.jsonLogFileToolError, FileToolError)
        assert isinstance(self.jsonLogFileToolError, JsonFileToolEvent)
        assert isinstance(self.jsonLogFileToolError, LogFileToolEvent)
        assert isinstance(self.jsonLogFileToolError, FileToolEvent)
        assert isinstance(self.jsonLogFileToolError, ToolError)
        assert isinstance(self.jsonLogFileToolError, ToolEvent)
        assert isinstance(self.jsonLogFileToolError, ClassError)
        assert isinstance(self.jsonLogFileToolError, ClassEvent)
        assert isinstance(self.jsonLogFileToolError, Error)
        assert isinstance(self.jsonLogFileToolError, Event)
        assert isinstance(self.jsonLogFileToolError, MainClass)
        assert isinstance(self.jsonLogFileToolError, Exception)

        assert self.jsonLogFileToolError.id == 1
        assert self.jsonLogFileToolError.filePath == "data/report.log"
        assert self.jsonLogFileToolError.fileAction == "read"
        assert self.jsonLogFileToolError.targetId == 42
        assert self.jsonLogFileToolError.eventType == "jsonLogFileToolError"
        assert self.jsonLogFileToolError.event == "json log file tool error"
        assert self.jsonLogFileToolError.eventCode == 500
        assert self.jsonLogFileToolError.classType == "JsonLogFileToolError"
        assert self.jsonLogFileToolError.className == "JsonLogFileToolError"
        assert self.jsonLogFileToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.filePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileToolError"
        assert defaultErr.event == "json log file tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "JsonLogFileToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileToolError):
            raise defaultErr
        with self.assertRaises(JsonLogFileToolEvent):
            raise defaultErr
        with self.assertRaises(JsonFileToolError):
            raise defaultErr
        with self.assertRaises(LogFileToolError):
            raise defaultErr
        with self.assertRaises(FileToolError):
            raise defaultErr
        with self.assertRaises(JsonFileToolEvent):
            raise defaultErr
        with self.assertRaises(LogFileToolEvent):
            raise defaultErr
        with self.assertRaises(FileToolEvent):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(ToolEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            JsonLogFileToolError(filePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileToolError(fileAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileToolError.to_dict()
        createdError = JsonLogFileToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileToolError)
        assert isinstance(createdError, JsonLogFileToolEvent)
        assert isinstance(createdError, JsonFileToolError)
        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, JsonFileToolEvent)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.filePath == "data/report.log"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "jsonLogFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileToolError.__init_from_dict__({"filePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileToolError.to_json()
        createdError = JsonLogFileToolError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileToolError)
        assert isinstance(createdError, JsonLogFileToolEvent)
        assert isinstance(createdError, JsonFileToolError)
        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, JsonFileToolEvent)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileToolError.__init_from_json__(json.dumps({"filePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileToolError.to_bytes()
        createdError = JsonLogFileToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileToolError)
        assert isinstance(createdError, JsonLogFileToolEvent)
        assert isinstance(createdError, JsonFileToolError)
        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, JsonFileToolEvent)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.log"
        assert createdError.eventType == "jsonLogFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileToolError.__init_from_bytes__(json.dumps({"filePath": "data/report.log"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = JsonLogFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.jsonLogFileToolError.set_target_from_tool, self.jsonLogFileToolError.set_target_from_instance):
            self.jsonLogFileToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.jsonLogFileToolError.targetId == 55
            assert self.jsonLogFileToolError.targetClassUuid == sourceTool.uuid
            assert self.jsonLogFileToolError.targetClassName == "CustomTool"
            assert self.jsonLogFileToolError.targetClassId == 12
            assert self.jsonLogFileToolError.targetClassCode == 0x120
            assert self.jsonLogFileToolError.targetToolId == 77
            assert self.jsonLogFileToolError.targetToolType == "customTool"
            assert self.jsonLogFileToolError.targetToolName == "custom scanner"
            assert self.jsonLogFileToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget(JsonFileTool(id=9)) == False
            assert setTarget(LogFileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.jsonLogFileToolError.targetId == 55
            assert self.jsonLogFileToolError.targetToolId == 77

        self.jsonLogFileToolError.lock()
        assert self.jsonLogFileToolError.set_target_from_tool(sourceTool) == False
        assert self.jsonLogFileToolError.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = JsonLogFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.jsonLogFileToolError.set_target_from_tool(brokenTool) == False
            assert self.jsonLogFileToolError.set_target_from_instance(brokenTool) == False

        assert self.jsonLogFileToolError.targetId == 42
        assert self.jsonLogFileToolError.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.jsonLogFileToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "jsonLogFileTool"
        assert data["targetToolName"] == "json log file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = JsonLogFileToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "jsonLogFileTool"
        assert rebuilt.targetToolName == "json log file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.jsonLogFileToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonLogFileToolError.targetToolId == 88
        assert self.jsonLogFileToolError.targetToolType == "updatedTool"
        assert self.jsonLogFileToolError.targetToolName == "updated name"
        assert self.jsonLogFileToolError.targetToolVersion == "2.0.4"
        assert self.jsonLogFileToolError.targetId == 43
        assert self.jsonLogFileToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileToolError(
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
            eventType="jsonLogFileToolError_identity",
            event="json log file tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="JsonLogFileToolError_identity",
            description="instance of json log file tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="JsonLogFileToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file tool error_identity",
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
                JsonLogFileToolError.__init_from_dict__(instance.to_dict()),
                JsonLogFileToolError.__init_from_json__(instance.to_json()),
                JsonLogFileToolError.__init_from_bytes__(instance.to_bytes())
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
