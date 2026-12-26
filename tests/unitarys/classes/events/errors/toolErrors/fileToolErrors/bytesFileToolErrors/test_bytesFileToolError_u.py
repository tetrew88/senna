"""extra import"""
import json
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.bytesFileToolErrors.bytesFileToolError import *

class Test_bytesFileToolError_u(unittest.TestCase):
    """
        testing class of the BytesFileToolError

            attribute:
                bytesFileToolError: class to test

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
        self.bytesFileToolError = BytesFileToolError(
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
            eventType="bytesFileToolError",
            event="bytes file tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesFileToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["bytesFileToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileToolError, BytesFileToolError)
        assert isinstance(self.bytesFileToolError, BytesFileToolEvent)
        assert isinstance(self.bytesFileToolError, FileToolError)
        assert isinstance(self.bytesFileToolError, FileToolEvent)
        assert isinstance(self.bytesFileToolError, ToolError)
        assert isinstance(self.bytesFileToolError, ToolEvent)
        assert isinstance(self.bytesFileToolError, ClassError)
        assert isinstance(self.bytesFileToolError, ClassEvent)
        assert isinstance(self.bytesFileToolError, Error)
        assert isinstance(self.bytesFileToolError, Event)
        assert isinstance(self.bytesFileToolError, MainClass)
        assert isinstance(self.bytesFileToolError, Exception)

        assert self.bytesFileToolError.id == 1
        assert self.bytesFileToolError.filePath == "data/report.bin"
        assert self.bytesFileToolError.fileAction == "read"
        assert self.bytesFileToolError.targetId == 42
        assert self.bytesFileToolError.eventType == "bytesFileToolError"
        assert self.bytesFileToolError.event == "bytes file tool error"
        assert self.bytesFileToolError.eventCode == 500
        assert self.bytesFileToolError.classType == "BytesFileToolError"
        assert self.bytesFileToolError.className == "BytesFileToolError"
        assert self.bytesFileToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesFileToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.filePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileToolError"
        assert defaultErr.event == "bytes file tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "BytesFileToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesFileToolError):
            raise defaultErr
        with self.assertRaises(BytesFileToolEvent):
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
            BytesFileToolError(filePath=123)
        with self.assertRaises(TypeError):
            BytesFileToolError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileToolError.to_dict()
        createdError = BytesFileToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesFileToolError)
        assert isinstance(createdError, BytesFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.filePath == "data/report.bin"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "bytesFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileToolError.__init_from_dict__({"filePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileToolError.to_json()
        createdError = BytesFileToolError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesFileToolError)
        assert isinstance(createdError, BytesFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.bin"
        assert createdError.eventType == "bytesFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileToolError.__init_from_json__(json.dumps({"filePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileToolError.to_bytes()
        createdError = BytesFileToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesFileToolError)
        assert isinstance(createdError, BytesFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.bin"
        assert createdError.eventType == "bytesFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesFileToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileToolError.__init_from_bytes__(json.dumps({"filePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileToolError.set_target_from_tool, self.bytesFileToolError.set_target_from_instance):
            self.bytesFileToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.bytesFileToolError.targetId == 55
            assert self.bytesFileToolError.targetClassUuid == sourceTool.uuid
            assert self.bytesFileToolError.targetClassName == "CustomTool"
            assert self.bytesFileToolError.targetClassId == 12
            assert self.bytesFileToolError.targetClassCode == 0x120
            assert self.bytesFileToolError.targetToolId == 77
            assert self.bytesFileToolError.targetToolType == "customTool"
            assert self.bytesFileToolError.targetToolName == "custom scanner"
            assert self.bytesFileToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.bytesFileToolError.targetId == 55
            assert self.bytesFileToolError.targetToolId == 77

        self.bytesFileToolError.lock()
        assert self.bytesFileToolError.set_target_from_tool(sourceTool) == False
        assert self.bytesFileToolError.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = BytesFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.bytesFileToolError.set_target_from_tool(brokenTool) == False
            assert self.bytesFileToolError.set_target_from_instance(brokenTool) == False

        assert self.bytesFileToolError.targetId == 42
        assert self.bytesFileToolError.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.bytesFileToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "bytesFileTool"
        assert data["targetToolName"] == "bytes file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = BytesFileToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "bytesFileTool"
        assert rebuilt.targetToolName == "bytes file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.bytesFileToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileToolError.targetToolId == 88
        assert self.bytesFileToolError.targetToolType == "updatedTool"
        assert self.bytesFileToolError.targetToolName == "updated name"
        assert self.bytesFileToolError.targetToolVersion == "2.0.4"
        assert self.bytesFileToolError.targetId == 43
        assert self.bytesFileToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileToolError(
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
            eventType="bytesFileToolError_identity",
            event="bytes file tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="BytesFileToolError_identity",
            description="instance of bytes file tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="BytesFileToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file tool error_identity",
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
                BytesFileToolError.__init_from_dict__(instance.to_dict()),
                BytesFileToolError.__init_from_json__(instance.to_json()),
                BytesFileToolError.__init_from_bytes__(instance.to_bytes())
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
