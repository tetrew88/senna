"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.invalidToolChecksum import *

class Test_invalidToolChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidToolChecksum

            attribute:
                invalidToolChecksum: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_expectedChecksum_conformity
                        check_actualChecksum_conformity
                        check_attributes_conformity
                    verify methods:
                        verify_instance_checksum
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__

                target tool:
                    set_target_from_tool
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.invalidToolChecksum = InvalidToolChecksum(
            id=1,
            expectedChecksum="a" * 64,
            actualChecksum="b" * 64,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="toolAccessError",
            event="invalid tool checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="InvalidToolChecksum",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidToolChecksum",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["invalidToolChecksumTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidToolChecksum, InvalidToolChecksum)
        assert isinstance(self.invalidToolChecksum, ToolAccessError)
        assert isinstance(self.invalidToolChecksum, ClassAccessError)
        assert isinstance(self.invalidToolChecksum, ClassAccessEvent)
        assert isinstance(self.invalidToolChecksum, ClassError)
        assert isinstance(self.invalidToolChecksum, ToolError)
        assert isinstance(self.invalidToolChecksum, ToolEvent)
        assert isinstance(self.invalidToolChecksum, ClassEvent)
        assert isinstance(self.invalidToolChecksum, Error)
        assert isinstance(self.invalidToolChecksum, Event)
        assert isinstance(self.invalidToolChecksum, MainClass)
        assert isinstance(self.invalidToolChecksum, Exception)

        assert self.invalidToolChecksum.expectedChecksum == "a" * 64
        assert self.invalidToolChecksum.actualChecksum == "b" * 64
        assert self.invalidToolChecksum.accessType == "verify"
        assert self.invalidToolChecksum.eventType == "toolAccessError"
        assert self.invalidToolChecksum.eventCode == 422
        assert self.invalidToolChecksum.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidToolChecksum(readOnly=False)
        assert defaultErr.expectedChecksum == ""
        assert defaultErr.actualChecksum == ""
        assert defaultErr.accessType == "verify"
        assert defaultErr.eventType == "toolAccessError"
        assert defaultErr.event == "invalid tool checksum"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidToolChecksum):
            raise defaultErr
        with self.assertRaises(ToolAccessError):
            raise defaultErr
        with self.assertRaises(ToolError):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidToolChecksum(expectedChecksum=123)
        with self.assertRaises(TypeError):
            InvalidToolChecksum(actualChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.invalidToolChecksum.expectedChecksum = "c" * 64
        assert self.invalidToolChecksum.expectedChecksum == "c" * 64
        with self.assertRaises(TypeError):
            self.invalidToolChecksum.expectedChecksum = 123

        self.invalidToolChecksum.actualChecksum = "d" * 64
        assert self.invalidToolChecksum.actualChecksum == "d" * 64
        with self.assertRaises(TypeError):
            self.invalidToolChecksum.actualChecksum = 123

        self.invalidToolChecksum.lock()
        with self.assertRaises(PermissionError):
            self.invalidToolChecksum.expectedChecksum = "e" * 64
        with self.assertRaises(PermissionError):
            self.invalidToolChecksum.actualChecksum = "f" * 64

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidToolChecksum.to_dict()
        createdError = InvalidToolChecksum.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidToolChecksum)
        assert isinstance(createdError, ToolAccessError)
        assert createdError.expectedChecksum == "a" * 64
        assert createdError.actualChecksum == "b" * 64
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidToolChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidToolChecksum.__init_from_dict__({"expectedChecksum": "a"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdError = InvalidToolChecksum.__init_from_json__(self.invalidToolChecksum.to_json())
        assert isinstance(createdError, InvalidToolChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidToolChecksum.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdError = InvalidToolChecksum.__init_from_bytes__(self.invalidToolChecksum.to_bytes())
        assert isinstance(createdError, InvalidToolChecksum)
        assert createdError.expectedChecksum == "a" * 64
        with self.assertRaises(TypeError):
            InvalidToolChecksum.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_check_methods_and_verify_instance_checksum(self):
        assert self.invalidToolChecksum.check_expectedChecksum_conformity() == True
        assert self.invalidToolChecksum.check_actualChecksum_conformity() == True
        assert self.invalidToolChecksum.check_attributes_conformity() == True

        target = Tool(id=99, className="SensorTool", classId=10, classCode=0x100)
        assert self.invalidToolChecksum.verify_instance_checksum(target, target.checksum) == False
        assert self.invalidToolChecksum.verify_instance_checksum(target, "f" * 64) == True
        assert self.invalidToolChecksum.targetId == 99
        assert self.invalidToolChecksum.expectedChecksum == "f" * 64
        assert self.invalidToolChecksum.actualChecksum == target.checksum

    @freeze_time("0001-01-01 01:01:01")
    def test_update_serialization_and_str(self):
        assert self.invalidToolChecksum.update({"expectedChecksum": "1" * 64, "actualChecksum": "2" * 64}) == True
        assert self.invalidToolChecksum.expectedChecksum == "1" * 64
        assert self.invalidToolChecksum.actualChecksum == "2" * 64

        assert self.invalidToolChecksum.update({"subEvent": "parentUpdated"}) == True
        assert self.invalidToolChecksum.subEvent == "parentUpdated"

        exported = self.invalidToolChecksum.to_dict()
        assert exported["expectedChecksum"] == "1" * 64
        assert exported["actualChecksum"] == "2" * 64

        rebuilt = InvalidToolChecksum(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.invalidToolChecksum
        assert rebuilt.from_dict({"expectedChecksum": "only_one_key"}) == False

        assert "expectedChecksum:" in str(self.invalidToolChecksum)
        self.invalidToolChecksum._expectedChecksum = 123
        assert str(self.invalidToolChecksum) == "class not conform"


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

        for setTarget in (self.invalidToolChecksum.set_target_from_tool, self.invalidToolChecksum.set_target_from_instance):
            self.invalidToolChecksum.update({"targetId": 0, "targetClassUuid": "", "targetToolId": 0, "targetToolName": ""})

            assert setTarget(sourceTool) == True
            assert self.invalidToolChecksum.targetId == 55
            assert self.invalidToolChecksum.targetClassUuid == sourceTool.uuid
            assert self.invalidToolChecksum.targetClassName == "CustomTool"
            assert self.invalidToolChecksum.targetClassId == 12
            assert self.invalidToolChecksum.targetClassCode == 0x120
            assert self.invalidToolChecksum.targetToolId == 77
            assert self.invalidToolChecksum.targetToolType == "customTool"
            assert self.invalidToolChecksum.targetToolName == "custom scanner"
            assert self.invalidToolChecksum.targetToolVersion == "2.0.2"

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_tool") == False
            assert self.invalidToolChecksum.targetId == 55
            assert self.invalidToolChecksum.targetToolId == 77

        self.invalidToolChecksum.lock()
        assert self.invalidToolChecksum.set_target_from_tool(sourceTool) == False
        assert self.invalidToolChecksum.set_target_from_instance(sourceTool) == False


    def test_target_tool_transfer(self):
        data = self.invalidToolChecksum.to_dict()
        assert data["targetToolId"] == 100
        assert data["targetToolType"] == "systemTool"
        assert data["targetToolName"] == "system scanner"
        assert data["targetToolVersion"] == "2.0.1"

        data["readOnly"] = True
        rebuilt = InvalidToolChecksum(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetToolId == 100
        assert rebuilt.targetToolType == "systemTool"
        assert rebuilt.targetToolName == "system scanner"
        assert rebuilt.targetToolVersion == "2.0.1"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_tool_update(self):
        assert self.invalidToolChecksum.update({
            "targetToolId": 88,
            "targetToolType": "updatedTool",
            "targetToolName": "updated name",
            "targetToolVersion": "2.0.4",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidToolChecksum.targetToolId == 88
        assert self.invalidToolChecksum.targetToolType == "updatedTool"
        assert self.invalidToolChecksum.targetToolName == "updated name"
        assert self.invalidToolChecksum.targetToolVersion == "2.0.4"
        assert self.invalidToolChecksum.targetId == 43
        assert self.invalidToolChecksum.readOnly == True


    """conformity & refusal tests"""
    def test_check_attributes_conformity_failures(self):
        with patch.object(ToolAccessError, 'check_attributes_conformity', return_value=False):
            assert self.invalidToolChecksum.check_attributes_conformity() == False

        for attrName in ("expectedChecksum", "actualChecksum"):
            with patch.object(self.invalidToolChecksum, f"_{attrName}", new=123):
                assert getattr(self.invalidToolChecksum, f"check_{attrName}_conformity")() == False
                assert self.invalidToolChecksum.check_attributes_conformity() == False
                assert self.invalidToolChecksum.to_dict() == {}


    def test_update_and_from_dict_refusals(self):
        data = self.invalidToolChecksum.to_dict()
        checksum = self.invalidToolChecksum.checksum

        assert self.invalidToolChecksum.update(False) == False
        assert self.invalidToolChecksum.update({"unknownOnly": 123}) == False
        assert self.invalidToolChecksum.from_dict(False) == False

        with patch.object(ToolAccessError, 'from_dict', return_value=False):
            assert self.invalidToolChecksum.from_dict(data) == False

        with patch.object(ToolAccessError, 'to_dict', return_value=False):
            assert self.invalidToolChecksum.to_dict() == {}

        assert self.invalidToolChecksum.checksum == checksum

        self.invalidToolChecksum.lock()
        checksum = self.invalidToolChecksum.checksum
        assert self.invalidToolChecksum.update({"expectedChecksum": "forged"}) == False
        assert self.invalidToolChecksum.from_dict(data) == False
        assert self.invalidToolChecksum.checksum == checksum


    def test_verify_instance_checksum_refusals(self):
        target = Tool(id=99, className="SensorTool", classId=10, classCode=0x100)
        checksum = self.invalidToolChecksum.checksum

        assert self.invalidToolChecksum.verify_instance_checksum(MainClass(id=9), "0" * 64) == False
        assert self.invalidToolChecksum.verify_instance_checksum("not_a_tool", "0" * 64) == False
        assert self.invalidToolChecksum.verify_instance_checksum(target, 123) == False

        with patch.object(target, 'check_conformity', return_value=False):
            assert self.invalidToolChecksum.verify_instance_checksum(target, "0" * 64) == False

        with patch.object(self.invalidToolChecksum, 'set_target_from_instance', return_value=False):
            assert self.invalidToolChecksum.verify_instance_checksum(target, "0" * 64) == False

        assert self.invalidToolChecksum.checksum == checksum

        self.invalidToolChecksum.lock()
        assert self.invalidToolChecksum.verify_instance_checksum(target, "0" * 64) == False


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidToolChecksum(
            expectedChecksum="_identity",
            actualChecksum="_identity",
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="toolAccessError_identity",
            event="invalid tool checksum_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="InvalidToolChecksum_identity",
            description="instance of invalid tool checksum error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="InvalidToolChecksum_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an invalid tool checksum error_identity",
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
                InvalidToolChecksum.__init_from_dict__(instance.to_dict()),
                InvalidToolChecksum.__init_from_json__(instance.to_json()),
                InvalidToolChecksum.__init_from_bytes__(instance.to_bytes())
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
