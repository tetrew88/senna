"""extra import"""
import json
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.logFileToolError import *

class Test_logFileToolError_u(unittest.TestCase):
    """
        testing class of the LogFileToolError

            attribute:
                logFileToolError: class to test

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
        self.logFileToolError = LogFileToolError(
            id=1,
            filePath="data/report.log",
            fileAction="read",
            targetToolId=100,
            targetToolType="logFileTool",
            targetToolName="log file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileToolError",
            event="log file tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="LogFileToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["logFileToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileToolError, LogFileToolError)
        assert isinstance(self.logFileToolError, LogFileToolEvent)
        assert isinstance(self.logFileToolError, FileToolError)
        assert isinstance(self.logFileToolError, FileToolEvent)
        assert isinstance(self.logFileToolError, ToolError)
        assert isinstance(self.logFileToolError, ToolEvent)
        assert isinstance(self.logFileToolError, ClassError)
        assert isinstance(self.logFileToolError, ClassEvent)
        assert isinstance(self.logFileToolError, Error)
        assert isinstance(self.logFileToolError, Event)
        assert isinstance(self.logFileToolError, MainClass)
        assert isinstance(self.logFileToolError, Exception)

        assert self.logFileToolError.id == 1
        assert self.logFileToolError.filePath == "data/report.log"
        assert self.logFileToolError.fileAction == "read"
        assert self.logFileToolError.targetId == 42
        assert self.logFileToolError.eventType == "logFileToolError"
        assert self.logFileToolError.event == "log file tool error"
        assert self.logFileToolError.eventCode == 500
        assert self.logFileToolError.classType == "LogFileToolError"
        assert self.logFileToolError.className == "LogFileToolError"
        assert self.logFileToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = LogFileToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.filePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileToolError"
        assert defaultErr.event == "log file tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "LogFileToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(LogFileToolError):
            raise defaultErr
        with self.assertRaises(LogFileToolEvent):
            raise defaultErr
        with self.assertRaises(FileToolError):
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
            LogFileToolError(filePath=123)
        with self.assertRaises(TypeError):
            LogFileToolError(fileAction=123)
        with self.assertRaises(TypeError):
            LogFileToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileToolError.to_dict()
        createdError = LogFileToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolError)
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
        assert createdError.eventType == "logFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileToolError.__init_from_dict__({"filePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileToolError.to_json()
        createdError = LogFileToolError.__init_from_json__(validJson)

        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.log"
        assert createdError.eventType == "logFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileToolError.__init_from_json__(json.dumps({"filePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileToolError.to_bytes()
        createdError = LogFileToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.log"
        assert createdError.eventType == "logFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            LogFileToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileToolError.__init_from_bytes__(json.dumps({"filePath": "data/report.log"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = LogFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.logFileToolError.set_target_from_tool, self.logFileToolError.set_target_from_instance):
            self.logFileToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.logFileToolError.targetId == 55
            assert self.logFileToolError.targetClassUuid == sourceTool.uuid
            assert self.logFileToolError.targetClassName == "CustomTool"
            assert self.logFileToolError.targetClassId == 12
            assert self.logFileToolError.targetClassCode == 0x120
            assert self.logFileToolError.targetToolId == 77
            assert self.logFileToolError.targetToolType == "customTool"
            assert self.logFileToolError.targetToolName == "custom scanner"
            assert self.logFileToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.logFileToolError.targetId == 55
            assert self.logFileToolError.targetToolId == 77

        self.logFileToolError.lock()
        assert self.logFileToolError.set_target_from_tool(sourceTool) == False
        assert self.logFileToolError.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = LogFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.logFileToolError.set_target_from_tool(brokenTool) == False
            assert self.logFileToolError.set_target_from_instance(brokenTool) == False

        assert self.logFileToolError.targetId == 42
        assert self.logFileToolError.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.logFileToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "logFileTool"
        assert data["targetToolName"] == "log file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = LogFileToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "logFileTool"
        assert rebuilt.targetToolName == "log file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.logFileToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.logFileToolError.targetToolId == 88
        assert self.logFileToolError.targetToolType == "updatedTool"
        assert self.logFileToolError.targetToolName == "updated name"
        assert self.logFileToolError.targetToolVersion == "2.0.4"
        assert self.logFileToolError.targetId == 43
        assert self.logFileToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileToolError(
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
            eventType="logFileToolError_identity",
            event="log file tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="LogFileToolError_identity",
            description="instance of log file tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="LogFileToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file tool error_identity",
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
                LogFileToolError.__init_from_dict__(instance.to_dict()),
                LogFileToolError.__init_from_json__(instance.to_json()),
                LogFileToolError.__init_from_bytes__(instance.to_bytes())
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
