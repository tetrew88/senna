"""extra import"""
import json
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.fileToolErrors.jsonFileToolErrors.jsonFileToolError import *

class Test_jsonFileToolError_u(unittest.TestCase):
    """
        testing class of the JsonFileToolError

            attribute:
                jsonFileToolError: class to test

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
        self.jsonFileToolError = JsonFileToolError(
            id=1,
            filePath="data/report.json",
            fileAction="read",
            targetToolId=100,
            targetToolType="jsonFileTool",
            targetToolName="json file manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileToolError",
            event="json file tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonFileToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["jsonFileToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileToolError, JsonFileToolError)
        assert isinstance(self.jsonFileToolError, JsonFileToolEvent)
        assert isinstance(self.jsonFileToolError, FileToolError)
        assert isinstance(self.jsonFileToolError, FileToolEvent)
        assert isinstance(self.jsonFileToolError, ToolError)
        assert isinstance(self.jsonFileToolError, ToolEvent)
        assert isinstance(self.jsonFileToolError, ClassError)
        assert isinstance(self.jsonFileToolError, ClassEvent)
        assert isinstance(self.jsonFileToolError, Error)
        assert isinstance(self.jsonFileToolError, Event)
        assert isinstance(self.jsonFileToolError, MainClass)
        assert isinstance(self.jsonFileToolError, Exception)

        assert self.jsonFileToolError.id == 1
        assert self.jsonFileToolError.filePath == "data/report.json"
        assert self.jsonFileToolError.fileAction == "read"
        assert self.jsonFileToolError.targetId == 42
        assert self.jsonFileToolError.eventType == "jsonFileToolError"
        assert self.jsonFileToolError.event == "json file tool error"
        assert self.jsonFileToolError.eventCode == 500
        assert self.jsonFileToolError.classType == "JsonFileToolError"
        assert self.jsonFileToolError.className == "JsonFileToolError"
        assert self.jsonFileToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonFileToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.filePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonFileToolError"
        assert defaultErr.event == "json file tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "JsonFileToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonFileToolError):
            raise defaultErr
        with self.assertRaises(JsonFileToolEvent):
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
            JsonFileToolError(filePath=123)
        with self.assertRaises(TypeError):
            JsonFileToolError(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileToolError.to_dict()
        createdError = JsonFileToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonFileToolError)
        assert isinstance(createdError, JsonFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.filePath == "data/report.json"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "jsonFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileToolError.__init_from_dict__({"filePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileToolError.to_json()
        createdError = JsonFileToolError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonFileToolError)
        assert isinstance(createdError, JsonFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.json"
        assert createdError.eventType == "jsonFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileToolError.__init_from_json__(json.dumps({"filePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileToolError.to_bytes()
        createdError = JsonFileToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonFileToolError)
        assert isinstance(createdError, JsonFileToolEvent)
        assert isinstance(createdError, FileToolError)
        assert isinstance(createdError, FileToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.filePath == "data/report.json"
        assert createdError.eventType == "jsonFileToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonFileToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileToolError.__init_from_bytes__(json.dumps({"filePath": "data/report.json"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = JsonFileTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.jsonFileToolError.set_target_from_tool, self.jsonFileToolError.set_target_from_instance):
            self.jsonFileToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.jsonFileToolError.targetId == 55
            assert self.jsonFileToolError.targetClassUuid == sourceTool.uuid
            assert self.jsonFileToolError.targetClassName == "CustomTool"
            assert self.jsonFileToolError.targetClassId == 12
            assert self.jsonFileToolError.targetClassCode == 0x120
            assert self.jsonFileToolError.targetToolId == 77
            assert self.jsonFileToolError.targetToolType == "customTool"
            assert self.jsonFileToolError.targetToolName == "custom scanner"
            assert self.jsonFileToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.jsonFileToolError.targetId == 55
            assert self.jsonFileToolError.targetToolId == 77

        self.jsonFileToolError.lock()
        assert self.jsonFileToolError.set_target_from_tool(sourceTool) == False
        assert self.jsonFileToolError.set_target_from_instance(sourceTool) == False


    def test_set_target_from_tool_not_conform(self):
        brokenTool = JsonFileTool(id=9, readOnly=False)

        with mock.patch.object(brokenTool, "_toolName", new=123):
            assert self.jsonFileToolError.set_target_from_tool(brokenTool) == False
            assert self.jsonFileToolError.set_target_from_instance(brokenTool) == False

        assert self.jsonFileToolError.targetId == 42
        assert self.jsonFileToolError.targetToolId == 100


    def test_target_tool_transfer(self):
        data = self.jsonFileToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "jsonFileTool"
        assert data["targetToolName"] == "json file manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = JsonFileToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "jsonFileTool"
        assert rebuilt.targetToolName == "json file manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.jsonFileToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileToolError.targetToolId == 88
        assert self.jsonFileToolError.targetToolType == "updatedTool"
        assert self.jsonFileToolError.targetToolName == "updated name"
        assert self.jsonFileToolError.targetToolVersion == "2.0.4"
        assert self.jsonFileToolError.targetId == 43
        assert self.jsonFileToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileToolError(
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
            eventType="jsonFileToolError_identity",
            event="json file tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="JsonFileToolError_identity",
            description="instance of json file tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="JsonFileToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tool error_identity",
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
                JsonFileToolError.__init_from_dict__(instance.to_dict()),
                JsonFileToolError.__init_from_json__(instance.to_json()),
                JsonFileToolError.__init_from_bytes__(instance.to_bytes())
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
