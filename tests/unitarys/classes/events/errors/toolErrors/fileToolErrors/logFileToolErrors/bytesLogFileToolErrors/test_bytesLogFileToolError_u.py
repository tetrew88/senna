"""extra import"""
import json
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.logFileToolErrors.bytesLogFileToolErrors.bytesLogFileToolError import *

class Test_bytesLogFileToolError_u(unittest.TestCase):
    """
        testing class of the BytesLogFileToolError

            attribute:
                bytesLogFileToolError: class to test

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
        self.bytesLogFileToolError = BytesLogFileToolError(
            id=1,
            filePath="data/report.log",
            fileAction="read",
            targetToolId=100,
            targetToolType="bytesLogFileTool",
            targetToolName="bytes log file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileToolError",
            event="bytes log file tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesLogFileToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["bytesLogFileToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileToolError, BytesLogFileToolError)
        assert isinstance(self.bytesLogFileToolError, BytesLogFileToolEvent)
        assert isinstance(self.bytesLogFileToolError, BytesFileToolError)
        assert isinstance(self.bytesLogFileToolError, LogFileToolError)
        assert isinstance(self.bytesLogFileToolError, FileToolError)
        assert isinstance(self.bytesLogFileToolError, BytesFileToolEvent)
        assert isinstance(self.bytesLogFileToolError, LogFileToolEvent)
        assert isinstance(self.bytesLogFileToolError, FileToolEvent)
        assert isinstance(self.bytesLogFileToolError, ToolError)
        assert isinstance(self.bytesLogFileToolError, ToolEvent)
        assert isinstance(self.bytesLogFileToolError, ClassError)
        assert isinstance(self.bytesLogFileToolError, ClassEvent)
        assert isinstance(self.bytesLogFileToolError, Error)
        assert isinstance(self.bytesLogFileToolError, Event)
        assert isinstance(self.bytesLogFileToolError, MainClass)
        assert isinstance(self.bytesLogFileToolError, Exception)

        assert self.bytesLogFileToolError.id == 1
        assert self.bytesLogFileToolError.filePath == "data/report.log"
        assert self.bytesLogFileToolError.fileAction == "read"
        assert self.bytesLogFileToolError.targetId == 42
        assert self.bytesLogFileToolError.eventType == "bytesLogFileToolError"
        assert self.bytesLogFileToolError.event == "bytes log file tool error"
        assert self.bytesLogFileToolError.eventCode == 500
        assert self.bytesLogFileToolError.classType == "BytesLogFileToolError"
        assert self.bytesLogFileToolError.className == "BytesLogFileToolError"
        assert self.bytesLogFileToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesLogFileToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.filePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileToolError"
        assert defaultErr.event == "bytes log file tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "BytesLogFileToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesLogFileToolError):
            raise defaultErr
        with self.assertRaises(BytesLogFileToolEvent):
            raise defaultErr
        with self.assertRaises(BytesFileToolError):
            raise defaultErr
        with self.assertRaises(LogFileToolError):
            raise defaultErr
        with self.assertRaises(FileToolError):
            raise defaultErr
        with self.assertRaises(BytesFileToolEvent):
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
            BytesLogFileToolError(filePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileToolError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileToolError.to_dict()
        createdError = BytesLogFileToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesLogFileToolError)
        assert isinstance(createdError, BytesLogFileToolEvent)
        assert isinstance(createdError, BytesFileToolError)
        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, BytesFileToolEvent)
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
        assert createdError.eventType == "bytesLogFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileToolError.__init_from_dict__({"filePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileToolError.to_json()
        createdError = BytesLogFileToolError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesLogFileToolError)
        assert isinstance(createdError, BytesLogFileToolEvent)
        assert isinstance(createdError, BytesFileToolError)
        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, BytesFileToolEvent)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileToolError.__init_from_json__(json.dumps({"filePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileToolError.to_bytes()
        createdError = BytesLogFileToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesLogFileToolError)
        assert isinstance(createdError, BytesLogFileToolEvent)
        assert isinstance(createdError, BytesFileToolError)
        assert isinstance(createdError, LogFileToolError)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, BytesFileToolEvent)
        assert isinstance(createdError, LogFileToolEvent)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.log"
        assert createdError.eventType == "bytesLogFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileToolError.__init_from_bytes__(json.dumps({"filePath": "data/report.log"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = BytesLogFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.bytesLogFileToolError.set_target_from_tool, self.bytesLogFileToolError.set_target_from_instance):
            self.bytesLogFileToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.bytesLogFileToolError.targetId == 55
            assert self.bytesLogFileToolError.targetClassUuid == sourceTool.uuid
            assert self.bytesLogFileToolError.targetClassName == "CustomTool"
            assert self.bytesLogFileToolError.targetClassId == 12
            assert self.bytesLogFileToolError.targetClassCode == 0x120
            assert self.bytesLogFileToolError.targetToolId == 77
            assert self.bytesLogFileToolError.targetToolType == "customTool"
            assert self.bytesLogFileToolError.targetToolName == "custom scanner"
            assert self.bytesLogFileToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget(BytesFileTool(id=9)) == False
            assert setTarget(LogFileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.bytesLogFileToolError.targetId == 55
            assert self.bytesLogFileToolError.targetToolId == 77

        self.bytesLogFileToolError.lock()
        assert self.bytesLogFileToolError.set_target_from_tool(sourceTool) == False
        assert self.bytesLogFileToolError.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = BytesLogFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.bytesLogFileToolError.set_target_from_tool(brokenTool) == False
            assert self.bytesLogFileToolError.set_target_from_instance(brokenTool) == False

        assert self.bytesLogFileToolError.targetId == 42
        assert self.bytesLogFileToolError.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.bytesLogFileToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "bytesLogFileTool"
        assert data["targetToolName"] == "bytes log file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = BytesLogFileToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "bytesLogFileTool"
        assert rebuilt.targetToolName == "bytes log file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.bytesLogFileToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileToolError.targetToolId == 88
        assert self.bytesLogFileToolError.targetToolType == "updatedTool"
        assert self.bytesLogFileToolError.targetToolName == "updated name"
        assert self.bytesLogFileToolError.targetToolVersion == "2.0.4"
        assert self.bytesLogFileToolError.targetId == 43
        assert self.bytesLogFileToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileToolError(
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
            eventType="bytesLogFileToolError_identity",
            event="bytes log file tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="BytesLogFileToolError_identity",
            description="instance of bytes log file tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="BytesLogFileToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file tool error_identity",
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
                BytesLogFileToolError.__init_from_dict__(instance.to_dict()),
                BytesLogFileToolError.__init_from_json__(instance.to_json()),
                BytesLogFileToolError.__init_from_bytes__(instance.to_bytes())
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
