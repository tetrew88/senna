"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.processorToolErrors.processorToolError import *

class Test_processorToolError_u(unittest.TestCase):
    """
        testing class of the ProcessorToolError

            attribute:
                processorToolError: class to test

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
        self.processorToolError = ProcessorToolError(
            id=1,
            processorValue="usage",
            processorAction="measure",
            targetToolId=100,
            targetToolType="processorTool",
            targetToolName="processor manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="processorToolError",
            event="processor tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ProcessorToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ProcessorToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["processorToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.processorToolError, ProcessorToolError)
        assert isinstance(self.processorToolError, ProcessorToolEvent)
        assert isinstance(self.processorToolError, ToolError)
        assert isinstance(self.processorToolError, ToolEvent)
        assert isinstance(self.processorToolError, ClassError)
        assert isinstance(self.processorToolError, ClassEvent)
        assert isinstance(self.processorToolError, Error)
        assert isinstance(self.processorToolError, Event)
        assert isinstance(self.processorToolError, MainClass)
        assert isinstance(self.processorToolError, Exception)

        assert self.processorToolError.id == 1
        assert self.processorToolError.processorValue == "usage"
        assert self.processorToolError.processorAction == "measure"
        assert self.processorToolError.targetId == 42
        assert self.processorToolError.eventType == "processorToolError"
        assert self.processorToolError.event == "processor tool error"
        assert self.processorToolError.eventCode == 500
        assert self.processorToolError.classType == "ProcessorToolError"
        assert self.processorToolError.className == "ProcessorToolError"
        assert self.processorToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ProcessorToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.processorValue == ""
        assert defaultErr.processorAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "processorToolError"
        assert defaultErr.event == "processor tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "ProcessorToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(ProcessorToolError):
            raise defaultErr
        with self.assertRaises(ProcessorToolEvent):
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
            ProcessorToolError(processorValue=123)
        with self.assertRaises(TypeError):
            ProcessorToolError(processorAction=123)
        with self.assertRaises(TypeError):
            ProcessorToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.processorToolError.to_dict()
        createdError = ProcessorToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, ProcessorToolError)
        assert isinstance(createdError, ProcessorToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.processorValue == "usage"
        assert createdError.processorAction == "measure"
        assert createdError.eventType == "processorToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ProcessorToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorToolError.__init_from_dict__({"processorValue": "usage"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.processorToolError.to_json()
        createdError = ProcessorToolError.__init_from_json__(validJson)

        assert isinstance(createdError, ProcessorToolError)
        assert isinstance(createdError, ProcessorToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.processorValue == "usage"
        assert createdError.eventType == "processorToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ProcessorToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorToolError.__init_from_json__(json.dumps({"processorValue": "usage"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.processorToolError.to_bytes()
        createdError = ProcessorToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ProcessorToolError)
        assert isinstance(createdError, ProcessorToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.processorValue == "usage"
        assert createdError.eventType == "processorToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ProcessorToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorToolError.__init_from_bytes__(json.dumps({"processorValue": "usage"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = ProcessorTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.processorToolError.set_target_from_tool, self.processorToolError.set_target_from_instance):
            self.processorToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.processorToolError.targetId == 55
            assert self.processorToolError.targetClassUuid == sourceTool.uuid
            assert self.processorToolError.targetClassName == "CustomTool"
            assert self.processorToolError.targetClassId == 12
            assert self.processorToolError.targetClassCode == 0x120
            assert self.processorToolError.targetToolId == 77
            assert self.processorToolError.targetToolType == "customTool"
            assert self.processorToolError.targetToolName == "custom scanner"
            assert self.processorToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.processorToolError.targetId == 55
            assert self.processorToolError.targetToolId == 77

        self.processorToolError.lock()
        assert self.processorToolError.set_target_from_tool(sourceTool) == False
        assert self.processorToolError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.processorToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "processorTool"
        assert data["targetToolName"] == "processor manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = ProcessorToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "processorTool"
        assert rebuilt.targetToolName == "processor manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.processorToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.processorToolError.targetToolId == 88
        assert self.processorToolError.targetToolType == "updatedTool"
        assert self.processorToolError.targetToolName == "updated name"
        assert self.processorToolError.targetToolVersion == "2.0.4"
        assert self.processorToolError.targetId == 43
        assert self.processorToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ProcessorToolError(
            processorValue="_identity",
            processorAction="_identity",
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
            eventType="processorToolError_identity",
            event="processor tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ProcessorToolError_identity",
            description="instance of processor tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ProcessorToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a processor tool error_identity",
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
                ProcessorToolError.__init_from_dict__(instance.to_dict()),
                ProcessorToolError.__init_from_json__(instance.to_json()),
                ProcessorToolError.__init_from_bytes__(instance.to_bytes())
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
