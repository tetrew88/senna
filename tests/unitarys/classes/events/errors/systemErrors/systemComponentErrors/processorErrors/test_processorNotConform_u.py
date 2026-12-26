"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorNotConform import *

class Test_processorNotConform_u(unittest.TestCase):
    """
        testing class of the ProcessorNotConform

            attribute:
                processorNotConform: class to test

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

    def build_processorNotConform(self, readOnly: bool = False):
        return ProcessorNotConform(
            id=1,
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
            eventType="processorNotConform",
            event="processor not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorNotConform",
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
            self.processorNotConform = self.build_processorNotConform()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorNotConform, ProcessorNotConform)
        assert isinstance(self.processorNotConform, ProcessorError)
        assert isinstance(self.processorNotConform, ProcessorEvent)
        assert isinstance(self.processorNotConform, SystemComponentNotConform)
        assert isinstance(self.processorNotConform, SystemComponentError)
        assert isinstance(self.processorNotConform, SystemComponentEvent)
        assert isinstance(self.processorNotConform, ClassNotConform)
        assert isinstance(self.processorNotConform, ClassError)
        assert isinstance(self.processorNotConform, ClassEvent)
        assert isinstance(self.processorNotConform, Error)
        assert isinstance(self.processorNotConform, Event)
        assert isinstance(self.processorNotConform, MainClass)
        assert isinstance(self.processorNotConform, Exception)

        assert self.processorNotConform.id == 1
        assert self.processorNotConform.targetProcessorCurrentFrequency == 3600.0
        assert self.processorNotConform.targetProcessorUsagePercentage == 12.5
        assert self.processorNotConform.targetComponentName == "test component"
        assert self.processorNotConform.targetComponentType == "graphicCard"
        assert self.processorNotConform.targetSystemId == 7
        assert self.processorNotConform.targetId == 42
        assert self.processorNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.processorNotConform.targetClassName == "TestTarget"
        assert self.processorNotConform.targetClassId == 10
        assert self.processorNotConform.targetClassCode == 256
        assert self.processorNotConform.eventType == "processorNotConform"
        assert self.processorNotConform.event == "processor not conform"
        assert self.processorNotConform.classType == "ProcessorNotConform"
        assert self.processorNotConform.className == "ProcessorNotConform"
        assert self.processorNotConform.isConform == True

    def test_creation(self):
        defaultProcessorNotConform = ProcessorNotConform()
        assert defaultProcessorNotConform.id == 0
        assert defaultProcessorNotConform.readOnly == True
        assert defaultProcessorNotConform.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorNotConform.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorNotConform.targetComponentName == ""
        assert defaultProcessorNotConform.targetComponentType == ""
        assert defaultProcessorNotConform.targetSystemId == 0
        assert defaultProcessorNotConform.targetId == 0
        assert defaultProcessorNotConform.targetClassUuid == ""
        assert defaultProcessorNotConform.targetClassName == ""
        assert defaultProcessorNotConform.targetClassId == 0
        assert defaultProcessorNotConform.targetClassCode == 0
        assert defaultProcessorNotConform.eventType == "processorError"
        assert defaultProcessorNotConform.event == "processor not conform"
        assert defaultProcessorNotConform.eventCode == 422
        assert defaultProcessorNotConform.eventLevel == 3
        assert defaultProcessorNotConform.classType == "ProcessorNotConform"
        assert defaultProcessorNotConform.className == "ProcessorNotConform"
        assert defaultProcessorNotConform.isConform == True

        with self.assertRaises(ProcessorNotConform):
            raise defaultProcessorNotConform
        with self.assertRaises(ProcessorError):
            raise defaultProcessorNotConform
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorNotConform
        with self.assertRaises(SystemComponentNotConform):
            raise defaultProcessorNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorNotConform
        with self.assertRaises(ClassNotConform):
            raise defaultProcessorNotConform
        with self.assertRaises(ClassError):
            raise defaultProcessorNotConform
        with self.assertRaises(ClassEvent):
            raise defaultProcessorNotConform
        with self.assertRaises(Error):
            raise defaultProcessorNotConform
        with self.assertRaises(Event):
            raise defaultProcessorNotConform

        for attributeName, badValue in [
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
                ProcessorNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorNotConform.to_dict()
        createdProcessorNotConform = ProcessorNotConform.__init_from_dict__(validDict)
        assert isinstance(createdProcessorNotConform, ProcessorNotConform)
        assert createdProcessorNotConform == self.processorNotConform
        assert createdProcessorNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorNotConform = ProcessorNotConform.__init_from_json__(self.processorNotConform.to_json())
        assert isinstance(createdProcessorNotConform, ProcessorNotConform)
        assert createdProcessorNotConform == self.processorNotConform

        with self.assertRaises(TypeError):
            ProcessorNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorNotConform = ProcessorNotConform.__init_from_bytes__(self.processorNotConform.to_bytes())
        assert isinstance(createdProcessorNotConform, ProcessorNotConform)
        assert createdProcessorNotConform == self.processorNotConform

        with self.assertRaises(TypeError):
            ProcessorNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.processorNotConform, attributeName, newValue)
            assert getattr(self.processorNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorNotConform, attributeName, badValue)
            assert getattr(self.processorNotConform, attributeName) == newValue

            self.processorNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorNotConform, attributeName, newValue)
            self.processorNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.processorNotConform, attributeName)
            setattr(self.processorNotConform, f"_{attributeName}", badValue)
            assert getattr(self.processorNotConform, f"check_{attributeName}_conformity")() == False
            assert self.processorNotConform.check_attributes_conformity() == False
            assert self.processorNotConform.isConform == False
            assert str(self.processorNotConform) == NOT_CONFORM_TEXT

            setattr(self.processorNotConform, f"_{attributeName}", value)
            assert getattr(self.processorNotConform, f"check_{attributeName}_conformity")() == True
            assert self.processorNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorNotConform.set_target_from_instance(source) == True
        assert self.processorNotConform.targetId == 55
        assert self.processorNotConform.targetClassUuid == source.uuid
        assert self.processorNotConform.targetClassName == source.className
        assert self.processorNotConform.targetClassId == 12
        assert self.processorNotConform.targetClassCode == 0x120
        assert self.processorNotConform.targetComponentName == source.componentName
        assert self.processorNotConform.targetComponentType == source.componentType
        assert self.processorNotConform.targetSystemId == source.systemId
        assert self.processorNotConform.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorNotConform.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorNotConform.set_target_from_instance(badSource) == False
        assert self.processorNotConform.targetId == 55

        source._componentName = 123
        assert self.processorNotConform.set_target_from_instance(source) == False

        self.processorNotConform.lock()
        assert self.processorNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorNotConform.set_target_from_component(source) == True
        assert self.processorNotConform.targetId == 55
        assert self.processorNotConform.targetClassUuid == source.uuid
        assert self.processorNotConform.targetClassName == source.className
        assert self.processorNotConform.targetClassId == 12
        assert self.processorNotConform.targetClassCode == 0x120
        assert self.processorNotConform.targetComponentName == source.componentName
        assert self.processorNotConform.targetComponentType == source.componentType
        assert self.processorNotConform.targetSystemId == source.systemId
        assert self.processorNotConform.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorNotConform.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorNotConform.set_target_from_component(badSource) == False
        assert self.processorNotConform.targetId == 55

        source._componentName = 123
        assert self.processorNotConform.set_target_from_component(source) == False

        self.processorNotConform.lock()
        assert self.processorNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorNotConform.update({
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
        assert self.processorNotConform.targetProcessorCurrentFrequency == 4200.5
        assert self.processorNotConform.targetProcessorUsagePercentage == 95.5
        assert self.processorNotConform.targetComponentName == "new component"
        assert self.processorNotConform.targetComponentType == "soundCard"
        assert self.processorNotConform.targetSystemId == 8
        assert self.processorNotConform.targetId == 43
        assert self.processorNotConform.targetClassUuid == "new-target-uuid"
        assert self.processorNotConform.targetClassName == "NewTarget"
        assert self.processorNotConform.targetClassId == 11
        assert self.processorNotConform.targetClassCode == 257
        assert self.processorNotConform.description == "updated"

        assert self.processorNotConform.update({"unknownKey": 1}) == False
        assert self.processorNotConform.update("not_a_dict") == False
        assert self.processorNotConform.update({"readOnly": True}) == True
        assert self.processorNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorNotConform.to_dict()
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
        assert data["checksum"] == self.processorNotConform.checksum
        assert "checksum" not in self.processorNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorNotConform(readOnly=False)
        assert target.from_dict(self.processorNotConform.to_dict()) == True
        assert target == self.processorNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorNotConform)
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
        assert self.processorNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorNotConform.uuid == "restored-uuid"
        assert self.processorNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorNotConform.checksum
        assert self.processorNotConform.restore_identity({}) == False
        assert self.processorNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorNotConform.clone()
            assert clone.uuid != self.processorNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorNotConform = self.build_processorNotConform(readOnly=True)
        assert lockedProcessorNotConform.unlock() == True
        assert lockedProcessorNotConform.instanceVersion == 2
        assert lockedProcessorNotConform.unlock() == False
        assert lockedProcessorNotConform.instanceVersion == 2
