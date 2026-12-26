"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAttributeNotConform import *

class Test_processorAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the ProcessorAttributeNotConform

            attribute:
                processorAttributeNotConform: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorAttributeNotConform(self, readOnly: bool = False):
        return ProcessorAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorAttributeNotConform",
            event="processor attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAttributeNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.processorAttributeNotConform = self.build_processorAttributeNotConform()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorAttributeNotConform, ProcessorAttributeNotConform)
        assert isinstance(self.processorAttributeNotConform, ProcessorError)
        assert isinstance(self.processorAttributeNotConform, ProcessorEvent)
        assert isinstance(self.processorAttributeNotConform, SystemComponentAttributeNotConform)
        assert isinstance(self.processorAttributeNotConform, SystemComponentError)
        assert isinstance(self.processorAttributeNotConform, SystemComponentEvent)
        assert isinstance(self.processorAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.processorAttributeNotConform, ClassError)
        assert isinstance(self.processorAttributeNotConform, ClassEvent)
        assert isinstance(self.processorAttributeNotConform, Error)
        assert isinstance(self.processorAttributeNotConform, Event)
        assert isinstance(self.processorAttributeNotConform, MainClass)
        assert isinstance(self.processorAttributeNotConform, Exception)

        assert self.processorAttributeNotConform.id == 1
        assert self.processorAttributeNotConform.attributeName == "description"
        assert self.processorAttributeNotConform.expectedType == "str"
        assert self.processorAttributeNotConform.targetProcessorCurrentFrequency == 3600.0
        assert self.processorAttributeNotConform.targetProcessorUsagePercentage == 12.5
        assert self.processorAttributeNotConform.targetComponentName == "test component"
        assert self.processorAttributeNotConform.targetComponentType == "graphicCard"
        assert self.processorAttributeNotConform.targetSystemId == 7
        assert self.processorAttributeNotConform.targetId == 42
        assert self.processorAttributeNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.processorAttributeNotConform.targetClassName == "TestTarget"
        assert self.processorAttributeNotConform.targetClassId == 10
        assert self.processorAttributeNotConform.targetClassCode == 256
        assert self.processorAttributeNotConform.eventType == "processorAttributeNotConform"
        assert self.processorAttributeNotConform.event == "processor attribute not conform"
        assert self.processorAttributeNotConform.classType == "ProcessorAttributeNotConform"
        assert self.processorAttributeNotConform.className == "ProcessorAttributeNotConform"
        assert self.processorAttributeNotConform.isConform == True

    def test_creation(self):
        defaultProcessorAttributeNotConform = ProcessorAttributeNotConform()
        assert defaultProcessorAttributeNotConform.id == 0
        assert defaultProcessorAttributeNotConform.readOnly == True
        assert defaultProcessorAttributeNotConform.attributeName == ""
        assert defaultProcessorAttributeNotConform.expectedType == ""
        assert defaultProcessorAttributeNotConform.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorAttributeNotConform.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorAttributeNotConform.targetComponentName == ""
        assert defaultProcessorAttributeNotConform.targetComponentType == ""
        assert defaultProcessorAttributeNotConform.targetSystemId == 0
        assert defaultProcessorAttributeNotConform.targetId == 0
        assert defaultProcessorAttributeNotConform.targetClassUuid == ""
        assert defaultProcessorAttributeNotConform.targetClassName == ""
        assert defaultProcessorAttributeNotConform.targetClassId == 0
        assert defaultProcessorAttributeNotConform.targetClassCode == 0
        assert defaultProcessorAttributeNotConform.eventType == "processorError"
        assert defaultProcessorAttributeNotConform.event == "processor attribute not conform"
        assert defaultProcessorAttributeNotConform.eventCode == 422
        assert defaultProcessorAttributeNotConform.eventLevel == 2
        assert defaultProcessorAttributeNotConform.classType == "ProcessorAttributeNotConform"
        assert defaultProcessorAttributeNotConform.className == "ProcessorAttributeNotConform"
        assert defaultProcessorAttributeNotConform.isConform == True

        with self.assertRaises(ProcessorAttributeNotConform):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(ProcessorError):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(ClassError):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(Error):
            raise defaultProcessorAttributeNotConform
        with self.assertRaises(Event):
            raise defaultProcessorAttributeNotConform

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                ProcessorAttributeNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorAttributeNotConform.to_dict()
        createdProcessorAttributeNotConform = ProcessorAttributeNotConform.__init_from_dict__(validDict)
        assert isinstance(createdProcessorAttributeNotConform, ProcessorAttributeNotConform)
        assert createdProcessorAttributeNotConform == self.processorAttributeNotConform
        assert createdProcessorAttributeNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorAttributeNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorAttributeNotConform = ProcessorAttributeNotConform.__init_from_json__(self.processorAttributeNotConform.to_json())
        assert isinstance(createdProcessorAttributeNotConform, ProcessorAttributeNotConform)
        assert createdProcessorAttributeNotConform == self.processorAttributeNotConform

        with self.assertRaises(TypeError):
            ProcessorAttributeNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorAttributeNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorAttributeNotConform = ProcessorAttributeNotConform.__init_from_bytes__(self.processorAttributeNotConform.to_bytes())
        assert isinstance(createdProcessorAttributeNotConform, ProcessorAttributeNotConform)
        assert createdProcessorAttributeNotConform == self.processorAttributeNotConform

        with self.assertRaises(TypeError):
            ProcessorAttributeNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorAttributeNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("attributeName", "tags", 123),
            ("expectedType", "list", 123),
            ("targetProcessorCurrentFrequency", 4200.5, "bad_float"),
            ("targetProcessorUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.processorAttributeNotConform, attributeName, newValue)
            assert getattr(self.processorAttributeNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorAttributeNotConform, attributeName, badValue)
            assert getattr(self.processorAttributeNotConform, attributeName) == newValue

            self.processorAttributeNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorAttributeNotConform, attributeName, newValue)
            self.processorAttributeNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorAttributeNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.processorAttributeNotConform, attributeName)
            setattr(self.processorAttributeNotConform, f"_{attributeName}", badValue)
            assert getattr(self.processorAttributeNotConform, f"check_{attributeName}_conformity")() == False
            assert self.processorAttributeNotConform.check_attributes_conformity() == False
            assert self.processorAttributeNotConform.isConform == False
            assert str(self.processorAttributeNotConform) == NOT_CONFORM_TEXT

            setattr(self.processorAttributeNotConform, f"_{attributeName}", value)
            assert getattr(self.processorAttributeNotConform, f"check_{attributeName}_conformity")() == True
            assert self.processorAttributeNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorAttributeNotConform.set_target_from_instance(source) == True
        assert self.processorAttributeNotConform.targetId == 55
        assert self.processorAttributeNotConform.targetClassUuid == source.uuid
        assert self.processorAttributeNotConform.targetClassName == source.className
        assert self.processorAttributeNotConform.targetClassId == 12
        assert self.processorAttributeNotConform.targetClassCode == 0x120
        assert self.processorAttributeNotConform.targetComponentName == source.componentName
        assert self.processorAttributeNotConform.targetComponentType == source.componentType
        assert self.processorAttributeNotConform.targetSystemId == source.systemId
        assert self.processorAttributeNotConform.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAttributeNotConform.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAttributeNotConform.set_target_from_instance(badSource) == False
        assert self.processorAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.processorAttributeNotConform.set_target_from_instance(source) == False

        self.processorAttributeNotConform.lock()
        assert self.processorAttributeNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorAttributeNotConform.set_target_from_component(source) == True
        assert self.processorAttributeNotConform.targetId == 55
        assert self.processorAttributeNotConform.targetClassUuid == source.uuid
        assert self.processorAttributeNotConform.targetClassName == source.className
        assert self.processorAttributeNotConform.targetClassId == 12
        assert self.processorAttributeNotConform.targetClassCode == 0x120
        assert self.processorAttributeNotConform.targetComponentName == source.componentName
        assert self.processorAttributeNotConform.targetComponentType == source.componentType
        assert self.processorAttributeNotConform.targetSystemId == source.systemId
        assert self.processorAttributeNotConform.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAttributeNotConform.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAttributeNotConform.set_target_from_component(badSource) == False
        assert self.processorAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.processorAttributeNotConform.set_target_from_component(source) == False

        self.processorAttributeNotConform.lock()
        assert self.processorAttributeNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorAttributeNotConform.update({
            "attributeName": "tags",
            "expectedType": "list",
            "targetProcessorCurrentFrequency": 4200.5,
            "targetProcessorUsagePercentage": 95.5,
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.processorAttributeNotConform.attributeName == "tags"
        assert self.processorAttributeNotConform.expectedType == "list"
        assert self.processorAttributeNotConform.targetProcessorCurrentFrequency == 4200.5
        assert self.processorAttributeNotConform.targetProcessorUsagePercentage == 95.5
        assert self.processorAttributeNotConform.targetComponentName == "new component"
        assert self.processorAttributeNotConform.targetComponentType == "soundCard"
        assert self.processorAttributeNotConform.targetSystemId == 8
        assert self.processorAttributeNotConform.targetId == 43
        assert self.processorAttributeNotConform.targetClassUuid == "new-target-uuid"
        assert self.processorAttributeNotConform.targetClassName == "NewTarget"
        assert self.processorAttributeNotConform.targetClassId == 11
        assert self.processorAttributeNotConform.targetClassCode == 257
        assert self.processorAttributeNotConform.description == "updated"

        assert self.processorAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.processorAttributeNotConform.update("not_a_dict") == False
        assert self.processorAttributeNotConform.update({"readOnly": True}) == True
        assert self.processorAttributeNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorAttributeNotConform.to_dict()
        assert data["attributeName"] == "description"
        assert data["expectedType"] == "str"
        assert data["targetProcessorCurrentFrequency"] == 3600.0
        assert data["targetProcessorUsagePercentage"] == 12.5
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.processorAttributeNotConform.checksum
        assert "checksum" not in self.processorAttributeNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorAttributeNotConform(readOnly=False)
        assert target.from_dict(self.processorAttributeNotConform.to_dict()) == True
        assert target == self.processorAttributeNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorAttributeNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorAttributeNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorAttributeNotConform)
        assert "attributeName: description" in text
        assert "expectedType: str" in text
        assert "targetProcessorCurrentFrequency: 3600.0" in text
        assert "targetProcessorUsagePercentage: 12.5" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.processorAttributeNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorAttributeNotConform.uuid == "restored-uuid"
        assert self.processorAttributeNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorAttributeNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorAttributeNotConform.checksum
        assert self.processorAttributeNotConform.restore_identity({}) == False
        assert self.processorAttributeNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorAttributeNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorAttributeNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorAttributeNotConform.clone()
            assert clone.uuid != self.processorAttributeNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorAttributeNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorAttributeNotConform = self.build_processorAttributeNotConform(readOnly=True)
        assert lockedProcessorAttributeNotConform.unlock() == True
        assert lockedProcessorAttributeNotConform.instanceVersion == 2
        assert lockedProcessorAttributeNotConform.unlock() == False
        assert lockedProcessorAttributeNotConform.instanceVersion == 2
