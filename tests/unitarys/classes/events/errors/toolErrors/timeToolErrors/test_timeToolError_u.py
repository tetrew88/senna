"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.timeToolErrors.timeToolError import *

class Test_timeToolError_u(unittest.TestCase):
    """
        testing class of the TimeToolError

            attribute:
                timeToolError: class to test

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
        self.timeToolError = TimeToolError(
            id=1,
            timeValue="2026-12-26T14:30:00",
            timeAction="convert",
            targetToolId=100,
            targetToolType="timeTool",
            targetToolName="time manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="timeToolError",
            event="time tool error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="TimeToolError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="TimeToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["timeToolErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.timeToolError, TimeToolError)
        assert isinstance(self.timeToolError, TimeToolEvent)
        assert isinstance(self.timeToolError, ToolError)
        assert isinstance(self.timeToolError, ToolEvent)
        assert isinstance(self.timeToolError, ClassError)
        assert isinstance(self.timeToolError, ClassEvent)
        assert isinstance(self.timeToolError, Error)
        assert isinstance(self.timeToolError, Event)
        assert isinstance(self.timeToolError, MainClass)
        assert isinstance(self.timeToolError, Exception)

        assert self.timeToolError.id == 1
        assert self.timeToolError.timeValue == "2026-12-26T14:30:00"
        assert self.timeToolError.timeAction == "convert"
        assert self.timeToolError.targetId == 42
        assert self.timeToolError.eventType == "timeToolError"
        assert self.timeToolError.event == "time tool error"
        assert self.timeToolError.eventCode == 500
        assert self.timeToolError.classType == "TimeToolError"
        assert self.timeToolError.className == "TimeToolError"
        assert self.timeToolError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = TimeToolError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.timeValue == ""
        assert defaultErr.timeAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "timeToolError"
        assert defaultErr.event == "time tool error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "TimeToolError"
        assert defaultErr.isConform == True

        with self.assertRaises(TimeToolError):
            raise defaultErr
        with self.assertRaises(TimeToolEvent):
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
            TimeToolError(timeValue=123)
        with self.assertRaises(TypeError):
            TimeToolError(timeAction=123)
        with self.assertRaises(TypeError):
            TimeToolError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.timeToolError.to_dict()
        createdError = TimeToolError.__init_from_dict__(validDict)

        assert isinstance(createdError, TimeToolError)
        assert isinstance(createdError, TimeToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.timeValue == "2026-12-26T14:30:00"
        assert createdError.timeAction == "convert"
        assert createdError.eventType == "timeToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            TimeToolError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            TimeToolError.__init_from_dict__({"timeValue": "2026-12-26T14:30:00"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.timeToolError.to_json()
        createdError = TimeToolError.__init_from_json__(validJson)

        assert isinstance(createdError, TimeToolError)
        assert isinstance(createdError, TimeToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.timeValue == "2026-12-26T14:30:00"
        assert createdError.eventType == "timeToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            TimeToolError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            TimeToolError.__init_from_json__(json.dumps({"timeValue": "2026-12-26T14:30:00"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.timeToolError.to_bytes()
        createdError = TimeToolError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, TimeToolError)
        assert isinstance(createdError, TimeToolEvent)
        assert isinstance(createdError, ToolError)
        assert isinstance(createdError, ToolEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.timeValue == "2026-12-26T14:30:00"
        assert createdError.eventType == "timeToolError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            TimeToolError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            TimeToolError.__init_from_bytes__(json.dumps({"timeValue": "2026-12-26T14:30:00"}).encode(BYTES_ENCODING))


    """target tool tests"""
    def test_set_target_from_tool(self):
        sourceTool = TimeTool(
            id=55,
            className="CustomTool",
            classId=12,
            classCode=0x120,
            toolId=77,
            toolType="customTool",
            toolName="custom scanner",
            toolVersion="2.0.2"
        )

        for setTarget in (self.timeToolError.set_target_from_tool, self.timeToolError.set_target_from_instance):
            self.timeToolError.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.timeToolError.targetId == 55
            assert self.timeToolError.targetClassUuid == sourceTool.uuid
            assert self.timeToolError.targetClassName == "CustomTool"
            assert self.timeToolError.targetClassId == 12
            assert self.timeToolError.targetClassCode == 0x120
            assert self.timeToolError.targetToolId == 77
            assert self.timeToolError.targetToolType == "customTool"
            assert self.timeToolError.targetToolName == "custom scanner"
            assert self.timeToolError.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(Tool(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.timeToolError.targetId == 55
            assert self.timeToolError.targetToolId == 77

        self.timeToolError.lock()
        assert self.timeToolError.set_target_from_tool(sourceTool) == False
        assert self.timeToolError.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.timeToolError.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "timeTool"
        assert data["targetToolName"] == "time manager"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = TimeToolError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "timeTool"
        assert rebuilt.targetToolName == "time manager"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.timeToolError.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.timeToolError.targetToolId == 88
        assert self.timeToolError.targetToolType == "updatedTool"
        assert self.timeToolError.targetToolName == "updated name"
        assert self.timeToolError.targetToolVersion == "2.0.4"
        assert self.timeToolError.targetId == 43
        assert self.timeToolError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return TimeToolError(
            timeValue="_identity",
            timeAction="_identity",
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
            eventType="timeToolError_identity",
            event="time tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="TimeToolError_identity",
            description="instance of time tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="TimeToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a time tool error_identity",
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
                TimeToolError.__init_from_dict__(instance.to_dict()),
                TimeToolError.__init_from_json__(instance.to_json()),
                TimeToolError.__init_from_bytes__(instance.to_bytes())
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
