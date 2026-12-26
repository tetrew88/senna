"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.ramToolErrors.ramToolError import *

class Test_ramToolError_u(unittest.TestCase):
    """
        testing class of the RamToolError

            attribute:
                ramToolError: class to test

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
        self.ramToolError = RamToolError(
            id=1,
            ramValue="available memory",
            ramAction="read",
            targetToolId=100,
            targetToolType="ramTool",
            targetToolName="ram manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="ramToolError",
            event="ram tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="RamToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="RamToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["ramToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.ramToolError, RamToolError)
        assert isinstance(self.ramToolError, RamToolEvent)
        assert isinstance(self.ramToolError, ToolError)
        assert isinstance(self.ramToolError, ToolEvent)
        assert isinstance(self.ramToolError, ClassError)
        assert isinstance(self.ramToolError, ClassEvent)
        assert isinstance(self.ramToolError, Error)
        assert isinstance(self.ramToolError, Event)
        assert isinstance(self.ramToolError, MainClass)
        assert isinstance(self.ramToolError, Exception)

        assert self.ramToolError.id == 1
        assert self.ramToolError.ramValue == "available memory"
        assert self.ramToolError.ramAction == "read"
        assert self.ramToolError.targetId == 42
        assert self.ramToolError.eventType == "ramToolError"
        assert self.ramToolError.event == "ram tool error"
        assert self.ramToolError.eventCode == 500
        assert self.ramToolError.classType == "RamToolError"
        assert self.ramToolError.className == "RamToolError"
        assert self.ramToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = RamToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.ramValue == ""
        assert defaultErr.ramAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "ramToolError"
        assert defaultErr.event == "ram tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "RamToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(RamToolError):
            raise defaultErr
        with self.assertRaises(RamToolEvent):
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
            RamToolError(ramValue=123)
        with self.assertRaises(TypeError):
            RamToolError(ramAction=123)
        with self.assertRaises(TypeError):
            RamToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.ramToolError.to_dict()
        createdError = RamToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, RamToolError)
        assert isinstance(createdError, RamToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.ramValue == "available memory"
        assert createdError.ramAction == "read"
        assert createdError.eventType == "ramToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            RamToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            RamToolError.__init_from_dict__({"ramValue": "available memory"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.ramToolError.to_json()
        createdError = RamToolError.__init_from_json__(validJson)

        assert isinstance(createdError, RamToolError)
        assert isinstance(createdError, RamToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.ramValue == "available memory"
        assert createdError.eventType == "ramToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            RamToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            RamToolError.__init_from_json__(json.dumps({"ramValue": "available memory"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.ramToolError.to_bytes()
        createdError = RamToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, RamToolError)
        assert isinstance(createdError, RamToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.ramValue == "available memory"
        assert createdError.eventType == "ramToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            RamToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            RamToolError.__init_from_bytes__(json.dumps({"ramValue": "available memory"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = RamTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.ramToolError.set_target_from_tool, self.ramToolError.set_target_from_instance):
            self.ramToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.ramToolError.targetId == 55
            assert self.ramToolError.targetClassUuid == sourceTool.uuid
            assert self.ramToolError.targetClassName == "CustomTool"
            assert self.ramToolError.targetClassId == 12
            assert self.ramToolError.targetClassCode == 0x120
            assert self.ramToolError.targetToolId == 77
            assert self.ramToolError.targetToolType == "customTool"
            assert self.ramToolError.targetToolName == "custom scanner"
            assert self.ramToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.ramToolError.targetId == 55
            assert self.ramToolError.targetToolId == 77

        self.ramToolError.lock()
        assert self.ramToolError.set_target_from_tool(sourceTool) == False
        assert self.ramToolError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.ramToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "ramTool"
        assert data["targetToolName"] == "ram manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = RamToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "ramTool"
        assert rebuilt.targetToolName == "ram manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.ramToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.ramToolError.targetToolId == 88
        assert self.ramToolError.targetToolType == "updatedTool"
        assert self.ramToolError.targetToolName == "updated name"
        assert self.ramToolError.targetToolVersion == "2.0.4"
        assert self.ramToolError.targetId == 43
        assert self.ramToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return RamToolError(
            ramValue="_identity",
            ramAction="_identity",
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
            eventType="ramToolError_identity",
            event="ram tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="RamToolError_identity",
            description="instance of ram tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="RamToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a ram tool error_identity",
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
                RamToolError.__init_from_dict__(instance.to_dict()),
                RamToolError.__init_from_json__(instance.to_json()),
                RamToolError.__init_from_bytes__(instance.to_bytes())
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
