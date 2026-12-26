"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolPriorityError import *

class Test_toolPriorityError_u(unittest.TestCase):
    """
        testing class of the ToolPriorityError

            attribute:
                toolPriorityError: class to test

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
        self.toolPriorityError = ToolPriorityError(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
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
            event="tool priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolPriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolPriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolPriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolPriorityError, ToolPriorityError)
        assert isinstance(self.toolPriorityError, ToolStateError)
        assert isinstance(self.toolPriorityError, ClassStateError)
        assert isinstance(self.toolPriorityError, ClassStateEvent)
        assert isinstance(self.toolPriorityError, ClassError)
        assert isinstance(self.toolPriorityError, ToolError)
        assert isinstance(self.toolPriorityError, ToolEvent)
        assert isinstance(self.toolPriorityError, ClassEvent)
        assert isinstance(self.toolPriorityError, Error)
        assert isinstance(self.toolPriorityError, Event)
        assert isinstance(self.toolPriorityError, MainClass)
        assert isinstance(self.toolPriorityError, Exception)

        assert self.toolPriorityError.id == 1
        assert self.toolPriorityError.stateName == "priority"
        assert self.toolPriorityError.oldState == "1"
        assert self.toolPriorityError.newState == "3"
        assert self.toolPriorityError.targetId == 42
        assert self.toolPriorityError.eventType == "toolStateError"
        assert self.toolPriorityError.event == "tool priority error"
        assert self.toolPriorityError.eventCode == 403
        assert self.toolPriorityError.classType == "ToolPriorityError"
        assert self.toolPriorityError.className == "ToolPriorityError"
        assert self.toolPriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolPriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStateError"
        assert defaultErr.event == "tool priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolPriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolPriorityError):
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
            ToolPriorityError(stateName=123)
        with self.assertRaises(TypeError):
            ToolPriorityError(oldState=123)
        with self.assertRaises(TypeError):
            ToolPriorityError(newState=123)
        with self.assertRaises(TypeError):
            ToolPriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolPriorityError.to_dict()
        createdError = ToolPriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolPriorityError)
        assert isinstance(createdError, ToolStateError)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolPriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolPriorityError.to_json()
        createdError = ToolPriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolPriorityError)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolPriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolPriorityError.to_bytes()
        createdError = ToolPriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolPriorityError)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolPriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolPriorityError.set_target_from_tool, self.toolPriorityError.set_target_from_instance):
            self.toolPriorityError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolPriorityError.targetId == 55
            assert self.toolPriorityError.targetClassUuid == sourceTool.uuid
            assert self.toolPriorityError.targetClassName == "CustomTool"
            assert self.toolPriorityError.targetClassId == 12
            assert self.toolPriorityError.targetClassCode == 0x120
            assert self.toolPriorityError.targetToolId == 77
            assert self.toolPriorityError.targetToolType == "customTool"
            assert self.toolPriorityError.targetToolName == "custom scanner"
            assert self.toolPriorityError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolPriorityError.targetId == 55
            assert self.toolPriorityError.targetToolId == 77

        self.toolPriorityError.lock()
        assert self.toolPriorityError.set_target_from_tool(sourceTool) == False
        assert self.toolPriorityError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolPriorityError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolPriorityError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolPriorityError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolPriorityError.targetToolId == 88
        assert self.toolPriorityError.targetToolType == "updatedTool"
        assert self.toolPriorityError.targetToolName == "updated name"
        assert self.toolPriorityError.targetToolVersion == "2.0.4"
        assert self.toolPriorityError.targetId == 43
        assert self.toolPriorityError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolPriorityError(
            stateName="priority_identity",
            oldState="0_identity",
            newState="3_identity",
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
            event="tool priority error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolPriorityError_identity",
            description="instance of tool priority error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolPriorityError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool priority error_identity",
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
                ToolPriorityError.__init_from_dict__(instance.to_dict()),
                ToolPriorityError.__init_from_json__(instance.to_json()),
                ToolPriorityError.__init_from_bytes__(instance.to_bytes())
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
