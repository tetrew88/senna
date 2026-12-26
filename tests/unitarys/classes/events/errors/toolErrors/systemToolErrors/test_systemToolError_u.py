"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.systemToolError import *

class Test_systemToolError_u(unittest.TestCase):
    """
        testing class of the SystemToolError

            attribute:
                systemToolError: class to test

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
        self.systemToolError = SystemToolError(
            id=1,
            systemValue="boot datetime",
            systemAction="read",
            targetToolId=100,
            targetToolType="systemTool",
            targetToolName="system manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="systemToolError",
            event="system tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="SystemToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="SystemToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["systemToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.systemToolError, SystemToolError)
        assert isinstance(self.systemToolError, SystemToolEvent)
        assert isinstance(self.systemToolError, ToolError)
        assert isinstance(self.systemToolError, ToolEvent)
        assert isinstance(self.systemToolError, ClassError)
        assert isinstance(self.systemToolError, ClassEvent)
        assert isinstance(self.systemToolError, Error)
        assert isinstance(self.systemToolError, Event)
        assert isinstance(self.systemToolError, MainClass)
        assert isinstance(self.systemToolError, Exception)

        assert self.systemToolError.id == 1
        assert self.systemToolError.systemValue == "boot datetime"
        assert self.systemToolError.systemAction == "read"
        assert self.systemToolError.targetId == 42
        assert self.systemToolError.eventType == "systemToolError"
        assert self.systemToolError.event == "system tool error"
        assert self.systemToolError.eventCode == 500
        assert self.systemToolError.classType == "SystemToolError"
        assert self.systemToolError.className == "SystemToolError"
        assert self.systemToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = SystemToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.systemValue == ""
        assert defaultErr.systemAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "systemToolError"
        assert defaultErr.event == "system tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "SystemToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(SystemToolError):
            raise defaultErr
        with self.assertRaises(SystemToolEvent):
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
            SystemToolError(systemValue=123)
        with self.assertRaises(TypeError):
            SystemToolError(systemAction=123)
        with self.assertRaises(TypeError):
            SystemToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.systemToolError.to_dict()
        createdError = SystemToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, SystemToolError)
        assert isinstance(createdError, SystemToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.systemValue == "boot datetime"
        assert createdError.systemAction == "read"
        assert createdError.eventType == "systemToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            SystemToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemToolError.__init_from_dict__({"systemValue": "boot datetime"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.systemToolError.to_json()
        createdError = SystemToolError.__init_from_json__(validJson)

        assert isinstance(createdError, SystemToolError)
        assert isinstance(createdError, SystemToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.systemValue == "boot datetime"
        assert createdError.eventType == "systemToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            SystemToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemToolError.__init_from_json__(json.dumps({"systemValue": "boot datetime"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.systemToolError.to_bytes()
        createdError = SystemToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, SystemToolError)
        assert isinstance(createdError, SystemToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.systemValue == "boot datetime"
        assert createdError.eventType == "systemToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            SystemToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemToolError.__init_from_bytes__(json.dumps({"systemValue": "boot datetime"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = SystemTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.systemToolError.set_target_from_tool, self.systemToolError.set_target_from_instance):
            self.systemToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.systemToolError.targetId == 55
            assert self.systemToolError.targetClassUuid == sourceTool.uuid
            assert self.systemToolError.targetClassName == "CustomTool"
            assert self.systemToolError.targetClassId == 12
            assert self.systemToolError.targetClassCode == 0x120
            assert self.systemToolError.targetToolId == 77
            assert self.systemToolError.targetToolType == "customTool"
            assert self.systemToolError.targetToolName == "custom scanner"
            assert self.systemToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.systemToolError.targetId == 55
            assert self.systemToolError.targetToolId == 77

        self.systemToolError.lock()
        assert self.systemToolError.set_target_from_tool(sourceTool) == False
        assert self.systemToolError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.systemToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = SystemToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.systemToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.systemToolError.targetToolId == 88
        assert self.systemToolError.targetToolType == "updatedTool"
        assert self.systemToolError.targetToolName == "updated name"
        assert self.systemToolError.targetToolVersion == "2.0.4"
        assert self.systemToolError.targetId == 43
        assert self.systemToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return SystemToolError(
            systemValue="_identity",
            systemAction="_identity",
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
            eventType="systemToolError_identity",
            event="system tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="SystemToolError_identity",
            description="instance of system tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="SystemToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a system tool error_identity",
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
                SystemToolError.__init_from_dict__(instance.to_dict()),
                SystemToolError.__init_from_json__(instance.to_json()),
                SystemToolError.__init_from_bytes__(instance.to_bytes())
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
