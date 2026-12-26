"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.processorMetadataError import *

class Test_processorMetadataError_u(unittest.TestCase):
    """
        testing class of the ProcessorMetadataError

            attribute:
                processorMetadataError: class to test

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

    def build_processorMetadataError(self, readOnly: bool = False):
        return ProcessorMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="processorMetadataError",
            event="processor metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorMetadataError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorMetadataError",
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
            self.processorMetadataError = self.build_processorMetadataError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorMetadataError, ProcessorMetadataError)
        assert isinstance(self.processorMetadataError, ProcessorError)
        assert isinstance(self.processorMetadataError, ProcessorEvent)
        assert isinstance(self.processorMetadataError, SystemComponentMetadataError)
        assert isinstance(self.processorMetadataError, SystemComponentError)
        assert isinstance(self.processorMetadataError, SystemComponentEvent)
        assert isinstance(self.processorMetadataError, ClassMetadataError)
        assert isinstance(self.processorMetadataError, ClassMetadataEvent)
        assert isinstance(self.processorMetadataError, ClassError)
        assert isinstance(self.processorMetadataError, ClassEvent)
        assert isinstance(self.processorMetadataError, Error)
        assert isinstance(self.processorMetadataError, Event)
        assert isinstance(self.processorMetadataError, MainClass)
        assert isinstance(self.processorMetadataError, Exception)

        assert self.processorMetadataError.id == 1
        assert self.processorMetadataError.metadataField == "description"
        assert self.processorMetadataError.modifiedKeys == ["description"]
        assert self.processorMetadataError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorMetadataError.targetProcessorUsagePercentage == 12.5
        assert self.processorMetadataError.targetComponentName == "test component"
        assert self.processorMetadataError.targetComponentType == "graphicCard"
        assert self.processorMetadataError.targetSystemId == 7
        assert self.processorMetadataError.targetId == 42
        assert self.processorMetadataError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorMetadataError.targetClassName == "TestTarget"
        assert self.processorMetadataError.targetClassId == 10
        assert self.processorMetadataError.targetClassCode == 256
        assert self.processorMetadataError.eventType == "processorMetadataError"
        assert self.processorMetadataError.event == "processor metadata error"
        assert self.processorMetadataError.classType == "ProcessorMetadataError"
        assert self.processorMetadataError.className == "ProcessorMetadataError"
        assert self.processorMetadataError.isConform == True

    def test_creation(self):
        defaultProcessorMetadataError = ProcessorMetadataError()
        assert defaultProcessorMetadataError.id == 0
        assert defaultProcessorMetadataError.readOnly == True
        assert defaultProcessorMetadataError.metadataField == ""
        assert defaultProcessorMetadataError.modifiedKeys == []
        assert defaultProcessorMetadataError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorMetadataError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorMetadataError.targetComponentName == ""
        assert defaultProcessorMetadataError.targetComponentType == ""
        assert defaultProcessorMetadataError.targetSystemId == 0
        assert defaultProcessorMetadataError.targetId == 0
        assert defaultProcessorMetadataError.targetClassUuid == ""
        assert defaultProcessorMetadataError.targetClassName == ""
        assert defaultProcessorMetadataError.targetClassId == 0
        assert defaultProcessorMetadataError.targetClassCode == 0
        assert defaultProcessorMetadataError.eventType == "processorMetadataError"
        assert defaultProcessorMetadataError.event == "processor metadata error"
        assert defaultProcessorMetadataError.eventCode == 500
        assert defaultProcessorMetadataError.eventLevel == 2
        assert defaultProcessorMetadataError.classType == "ProcessorMetadataError"
        assert defaultProcessorMetadataError.className == "ProcessorMetadataError"
        assert defaultProcessorMetadataError.isConform == True

        with self.assertRaises(ProcessorMetadataError):
            raise defaultProcessorMetadataError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorMetadataError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorMetadataError
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultProcessorMetadataError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorMetadataError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorMetadataError
        with self.assertRaises(ClassMetadataError):
            raise defaultProcessorMetadataError
        with self.assertRaises(ClassMetadataEvent):
            raise defaultProcessorMetadataError
        with self.assertRaises(ClassError):
            raise defaultProcessorMetadataError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorMetadataError
        with self.assertRaises(Error):
            raise defaultProcessorMetadataError
        with self.assertRaises(Event):
            raise defaultProcessorMetadataError

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                ProcessorMetadataError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorMetadataError.to_dict()
        createdProcessorMetadataError = ProcessorMetadataError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorMetadataError, ProcessorMetadataError)
        assert createdProcessorMetadataError == self.processorMetadataError
        assert createdProcessorMetadataError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorMetadataError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorMetadataError = ProcessorMetadataError.__init_from_json__(self.processorMetadataError.to_json())
        assert isinstance(createdProcessorMetadataError, ProcessorMetadataError)
        assert createdProcessorMetadataError == self.processorMetadataError

        with self.assertRaises(TypeError):
            ProcessorMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorMetadataError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorMetadataError = ProcessorMetadataError.__init_from_bytes__(self.processorMetadataError.to_bytes())
        assert isinstance(createdProcessorMetadataError, ProcessorMetadataError)
        assert createdProcessorMetadataError == self.processorMetadataError

        with self.assertRaises(TypeError):
            ProcessorMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorMetadataError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.processorMetadataError, attributeName, newValue)
            assert getattr(self.processorMetadataError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorMetadataError, attributeName, badValue)
            assert getattr(self.processorMetadataError, attributeName) == newValue

            self.processorMetadataError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorMetadataError, attributeName, newValue)
            self.processorMetadataError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorMetadataError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.processorMetadataError, attributeName)
            setattr(self.processorMetadataError, f"_{attributeName}", badValue)
            assert getattr(self.processorMetadataError, f"check_{attributeName}_conformity")() == False
            assert self.processorMetadataError.check_attributes_conformity() == False
            assert self.processorMetadataError.isConform == False
            assert str(self.processorMetadataError) == NOT_CONFORM_TEXT

            setattr(self.processorMetadataError, f"_{attributeName}", value)
            assert getattr(self.processorMetadataError, f"check_{attributeName}_conformity")() == True
            assert self.processorMetadataError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorMetadataError.set_target_from_instance(source) == True
        assert self.processorMetadataError.targetId == 55
        assert self.processorMetadataError.targetClassUuid == source.uuid
        assert self.processorMetadataError.targetClassName == source.className
        assert self.processorMetadataError.targetClassId == 12
        assert self.processorMetadataError.targetClassCode == 0x120
        assert self.processorMetadataError.targetComponentName == source.componentName
        assert self.processorMetadataError.targetComponentType == source.componentType
        assert self.processorMetadataError.targetSystemId == source.systemId
        assert self.processorMetadataError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorMetadataError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorMetadataError.set_target_from_instance(badSource) == False
        assert self.processorMetadataError.targetId == 55

        source._componentName = 123
        assert self.processorMetadataError.set_target_from_instance(source) == False

        self.processorMetadataError.lock()
        assert self.processorMetadataError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorMetadataError.set_target_from_component(source) == True
        assert self.processorMetadataError.targetId == 55
        assert self.processorMetadataError.targetClassUuid == source.uuid
        assert self.processorMetadataError.targetClassName == source.className
        assert self.processorMetadataError.targetClassId == 12
        assert self.processorMetadataError.targetClassCode == 0x120
        assert self.processorMetadataError.targetComponentName == source.componentName
        assert self.processorMetadataError.targetComponentType == source.componentType
        assert self.processorMetadataError.targetSystemId == source.systemId
        assert self.processorMetadataError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorMetadataError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorMetadataError.set_target_from_component(badSource) == False
        assert self.processorMetadataError.targetId == 55

        source._componentName = 123
        assert self.processorMetadataError.set_target_from_component(source) == False

        self.processorMetadataError.lock()
        assert self.processorMetadataError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorMetadataError.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.processorMetadataError.metadataField == "tags"
        assert self.processorMetadataError.modifiedKeys == ["tags"]
        assert self.processorMetadataError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorMetadataError.targetProcessorUsagePercentage == 95.5
        assert self.processorMetadataError.targetComponentName == "new component"
        assert self.processorMetadataError.targetComponentType == "soundCard"
        assert self.processorMetadataError.targetSystemId == 8
        assert self.processorMetadataError.targetId == 43
        assert self.processorMetadataError.targetClassUuid == "new-target-uuid"
        assert self.processorMetadataError.targetClassName == "NewTarget"
        assert self.processorMetadataError.targetClassId == 11
        assert self.processorMetadataError.targetClassCode == 257
        assert self.processorMetadataError.description == "updated"

        assert self.processorMetadataError.update({"unknownKey": 1}) == False
        assert self.processorMetadataError.update("not_a_dict") == False
        assert self.processorMetadataError.update({"readOnly": True}) == True
        assert self.processorMetadataError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorMetadataError.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.processorMetadataError.checksum
        assert "checksum" not in self.processorMetadataError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorMetadataError(readOnly=False)
        assert target.from_dict(self.processorMetadataError.to_dict()) == True
        assert target == self.processorMetadataError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorMetadataError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorMetadataError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorMetadataError)
        assert "metadataField: description" in text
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
        assert self.processorMetadataError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorMetadataError.uuid == "restored-uuid"
        assert self.processorMetadataError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorMetadataError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorMetadataError.checksum
        assert self.processorMetadataError.restore_identity({}) == False
        assert self.processorMetadataError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorMetadataError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorMetadataError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorMetadataError.clone()
            assert clone.uuid != self.processorMetadataError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorMetadataError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorMetadataError = self.build_processorMetadataError(readOnly=True)
        assert lockedProcessorMetadataError.unlock() == True
        assert lockedProcessorMetadataError.instanceVersion == 2
        assert lockedProcessorMetadataError.unlock() == False
        assert lockedProcessorMetadataError.instanceVersion == 2
