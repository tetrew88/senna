"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedChangeToolState import *

class Test_failedChangeToolState_u(unittest.TestCase):
    """
        testing class of the FailedChangeToolState

            attribute:
                failedChangeToolState: class to test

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
        self.failedChangeToolState = FailedChangeToolState(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="toolStateError",
            event="failed change tool state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeToolState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeToolState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeToolStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeToolState, FailedChangeToolState)
        assert isinstance(self.failedChangeToolState, ToolStateError)
        assert isinstance(self.failedChangeToolState, ClassStateError)
        assert isinstance(self.failedChangeToolState, ClassStateEvent)
        assert isinstance(self.failedChangeToolState, ClassError)
        assert isinstance(self.failedChangeToolState, ToolError)
        assert isinstance(self.failedChangeToolState, ToolEvent)
        assert isinstance(self.failedChangeToolState, ClassEvent)
        assert isinstance(self.failedChangeToolState, Error)
        assert isinstance(self.failedChangeToolState, Event)
        assert isinstance(self.failedChangeToolState, MainClass)
        assert isinstance(self.failedChangeToolState, Exception)

        assert self.failedChangeToolState.id == 1
        assert self.failedChangeToolState.stateName == "isActive"
        assert self.failedChangeToolState.oldState == "True"
        assert self.failedChangeToolState.newState == "False"
        assert self.failedChangeToolState.targetId == 42
        assert self.failedChangeToolState.eventType == "toolStateError"
        assert self.failedChangeToolState.event == "failed change tool state"
        assert self.failedChangeToolState.eventCode == 500
        assert self.failedChangeToolState.classType == "FailedChangeToolState"
        assert self.failedChangeToolState.className == "FailedChangeToolState"
        assert self.failedChangeToolState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeToolState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStateError"
        assert defaultErr.event == "failed change tool state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeToolState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeToolState):
            raise defaultErr
        with self.assertRaises(ToolStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(ToolEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedChangeToolState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeToolState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeToolState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeToolState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeToolState.to_dict()
        createdError = FailedChangeToolState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeToolState)
        assert isinstance(createdError, ToolStateError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeToolState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeToolState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeToolState.to_json()
        createdError = FailedChangeToolState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeToolState)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeToolState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeToolState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeToolState.to_bytes()
        createdError = FailedChangeToolState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeToolState)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeToolState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeToolState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedChangeToolState.set_target_from_tool, self.failedChangeToolState.set_target_from_instance):
            self.failedChangeToolState.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.failedChangeToolState.targetId == 55
            assert self.failedChangeToolState.targetClassUuid == sourceTool.uuid
            assert self.failedChangeToolState.targetClassName == "CustomTool"
            assert self.failedChangeToolState.targetClassId == 12
            assert self.failedChangeToolState.targetClassCode == 0x120
            assert self.failedChangeToolState.targetToolId == 77
            assert self.failedChangeToolState.targetToolType == "customTool"
            assert self.failedChangeToolState.targetToolName == "custom scanner"
            assert self.failedChangeToolState.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.failedChangeToolState.targetId == 55
            assert self.failedChangeToolState.targetToolId == 77

        self.failedChangeToolState.lock()
        assert self.failedChangeToolState.set_target_from_tool(sourceTool) == False
        assert self.failedChangeToolState.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.failedChangeToolState.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = FailedChangeToolState(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.failedChangeToolState.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedChangeToolState.targetToolId == 88
        assert self.failedChangeToolState.targetToolType == "updatedTool"
        assert self.failedChangeToolState.targetToolName == "updated name"
        assert self.failedChangeToolState.targetToolVersion == "2.0.4"
        assert self.failedChangeToolState.targetId == 43
        assert self.failedChangeToolState.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedChangeToolState(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="toolStateError_identity",
            event="failed change tool state_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedChangeToolState_identity",
            description="instance of failed change tool state error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedChangeToolState_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed change tool state error_identity",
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
                FailedChangeToolState.__init_from_dict__(instance.to_dict()),
                FailedChangeToolState.__init_from_json__(instance.to_json()),
                FailedChangeToolState.__init_from_bytes__(instance.to_bytes())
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
