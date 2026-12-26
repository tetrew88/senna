"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.toolActiveError import *

class Test_toolActiveError_u(unittest.TestCase):
    """
        testing class of the ToolActiveError

            attribute:
                toolActiveError: class to test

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
        self.toolActiveError = ToolActiveError(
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
            event="tool active error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ToolActiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ToolActiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["toolActiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.toolActiveError, ToolActiveError)
        assert isinstance(self.toolActiveError, ToolStateError)
        assert isinstance(self.toolActiveError, ClassStateError)
        assert isinstance(self.toolActiveError, ClassStateEvent)
        assert isinstance(self.toolActiveError, ClassError)
        assert isinstance(self.toolActiveError, ToolError)
        assert isinstance(self.toolActiveError, ToolEvent)
        assert isinstance(self.toolActiveError, ClassEvent)
        assert isinstance(self.toolActiveError, Error)
        assert isinstance(self.toolActiveError, Event)
        assert isinstance(self.toolActiveError, MainClass)
        assert isinstance(self.toolActiveError, Exception)

        assert self.toolActiveError.id == 1
        assert self.toolActiveError.stateName == "isActive"
        assert self.toolActiveError.oldState == "True"
        assert self.toolActiveError.newState == "False"
        assert self.toolActiveError.targetId == 42
        assert self.toolActiveError.eventType == "toolStateError"
        assert self.toolActiveError.event == "tool active error"
        assert self.toolActiveError.eventCode == 409
        assert self.toolActiveError.classType == "ToolActiveError"
        assert self.toolActiveError.className == "ToolActiveError"
        assert self.toolActiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ToolActiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "toolStateError"
        assert defaultErr.event == "tool active error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ToolActiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(ToolActiveError):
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
            ToolActiveError(stateName=123)
        with self.assertRaises(TypeError):
            ToolActiveError(oldState=123)
        with self.assertRaises(TypeError):
            ToolActiveError(newState=123)
        with self.assertRaises(TypeError):
            ToolActiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.toolActiveError.to_dict()
        createdError = ToolActiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, ToolActiveError)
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
            ToolActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ToolActiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.toolActiveError.to_json()
        createdError = ToolActiveError.__init_from_json__(validJson)

        assert isinstance(createdError, ToolActiveError)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ToolActiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.toolActiveError.to_bytes()
        createdError = ToolActiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ToolActiveError)
        assert isinstance(createdError, ToolStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "toolStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ToolActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ToolActiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.toolActiveError.set_target_from_tool, self.toolActiveError.set_target_from_instance):
            self.toolActiveError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.toolActiveError.targetId == 55
            assert self.toolActiveError.targetClassUuid == sourceTool.uuid
            assert self.toolActiveError.targetClassName == "CustomTool"
            assert self.toolActiveError.targetClassId == 12
            assert self.toolActiveError.targetClassCode == 0x120
            assert self.toolActiveError.targetToolId == 77
            assert self.toolActiveError.targetToolType == "customTool"
            assert self.toolActiveError.targetToolName == "custom scanner"
            assert self.toolActiveError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.toolActiveError.targetId == 55
            assert self.toolActiveError.targetToolId == 77

        self.toolActiveError.lock()
        assert self.toolActiveError.set_target_from_tool(sourceTool) == False
        assert self.toolActiveError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.toolActiveError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ToolActiveError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.toolActiveError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.toolActiveError.targetToolId == 88
        assert self.toolActiveError.targetToolType == "updatedTool"
        assert self.toolActiveError.targetToolName == "updated name"
        assert self.toolActiveError.targetToolVersion == "2.0.4"
        assert self.toolActiveError.targetId == 43
        assert self.toolActiveError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ToolActiveError(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="tool active error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ToolActiveError_identity",
            description="instance of tool active error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ToolActiveError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a tool active error_identity",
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
                ToolActiveError.__init_from_dict__(instance.to_dict()),
                ToolActiveError.__init_from_json__(instance.to_json()),
                ToolActiveError.__init_from_bytes__(instance.to_bytes())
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
