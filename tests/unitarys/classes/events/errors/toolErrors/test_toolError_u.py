"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolError import *

class Test_toolError_u(unittest.TestCase):
    """
        testing class of the ToolError

            attribute:
                toolError: class to test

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
        self.toolError = ToolError(
            id=1,
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system scanner",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="toolError",
            event="tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolError, ToolError)
        assert isinstance(self.toolError, ToolEvent)
        assert isinstance(self.toolError, ClassError)
        assert isinstance(self.toolError, ClassEvent)
        assert isinstance(self.toolError, Error)
        assert isinstance(self.toolError, Event)
        assert isinstance(self.toolError, MainClass)
        assert isinstance(self.toolError, Exception)

        assert self.toolError.id == 1
        assert self.toolError.targetId == 42
        assert self.toolError.targetClassUuid == "test-target-uuid-1234"
        assert self.toolError.targetClassName == "TestTargetTool"
        assert self.toolError.targetClassId == 10
        assert self.toolError.targetClassCode == 0x100
        assert self.toolError.eventId == 20
        assert self.toolError.eventType == "toolError"
        assert self.toolError.event == "tool error"
        assert self.toolError.eventCode == 500
        assert self.toolError.eventLevel == 3
        assert self.toolError.classType == "ToolError"
        assert self.toolError.className == "ToolError"
        assert self.toolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolError"
        assert defaultErr.event == "tool error"
        assert defaultErr.classType == "ToolError"
        assert defaultErr.isConform == True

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
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            ToolError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ToolError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ToolError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolError.to_dict()
        createdError = ToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "toolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolError.to_json()
        createdError = ToolError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.toolError.targetId
        assert createdError.eventType == "toolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolError.to_bytes()
        createdError = ToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.toolError.targetId
        assert createdError.eventType == "toolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = Tool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.toolError.set_target_from_tool, self.toolError.set_target_from_instance):
            self.toolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolError.targetId == 55
            assert self.toolError.targetClassUuid == sourceTool.uuid
            assert self.toolError.targetClassName == "CustomTool"
            assert self.toolError.targetClassId == 12
            assert self.toolError.targetClassCode == 0x120
            assert self.toolError.targetToolId == 77
            assert self.toolError.targetToolType == "customTool"
            assert self.toolError.targetToolName == "custom scanner"
            assert self.toolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolError.targetId == 55
            assert self.toolError.targetToolId == 77

        self.toolError.lock()
        assert self.toolError.set_target_from_tool(sourceTool) == False
        assert self.toolError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolError.targetToolId == 88
        assert self.toolError.targetToolType == "updatedTool"
        assert self.toolError.targetToolName == "updated name"
        assert self.toolError.targetToolVersion == "2.0.4"
        assert self.toolError.targetId == 43
        assert self.toolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolError(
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
            eventType="toolError_identity",
            event="tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ToolError_identity",
            description="instance of tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all tool error of the core_identity",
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
                ToolError.__init_from_dict__(instance.to_dict()),
                ToolError.__init_from_json__(instance.to_json()),
                ToolError.__init_from_bytes__(instance.to_bytes())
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
