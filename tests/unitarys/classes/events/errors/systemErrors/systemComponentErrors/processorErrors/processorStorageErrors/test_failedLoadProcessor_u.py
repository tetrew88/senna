"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedLoadProcessor import *

class Test_failedLoadProcessor_u(unittest.TestCase):
    """
        testing class of the FailedLoadProcessor

            attribute:
                failedLoadProcessor: class to test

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

    def build_failedLoadProcessor(self, readOnly: bool = False):
        return FailedLoadProcessor(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="failedLoadProcessor",
            event="failed load processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadProcessor",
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
            self.failedLoadProcessor = self.build_failedLoadProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLoadProcessor, FailedLoadProcessor)
        assert isinstance(self.failedLoadProcessor, ProcessorStorageError)
        assert isinstance(self.failedLoadProcessor, ProcessorError)
        assert isinstance(self.failedLoadProcessor, ProcessorEvent)
        assert isinstance(self.failedLoadProcessor, FailedLoadSystemComponent)
        assert isinstance(self.failedLoadProcessor, SystemComponentStorageError)
        assert isinstance(self.failedLoadProcessor, SystemComponentError)
        assert isinstance(self.failedLoadProcessor, SystemComponentEvent)
        assert isinstance(self.failedLoadProcessor, ClassStorageError)
        assert isinstance(self.failedLoadProcessor, ClassStorageEvent)
        assert isinstance(self.failedLoadProcessor, ClassError)
        assert isinstance(self.failedLoadProcessor, ClassEvent)
        assert isinstance(self.failedLoadProcessor, Error)
        assert isinstance(self.failedLoadProcessor, Event)
        assert isinstance(self.failedLoadProcessor, MainClass)
        assert isinstance(self.failedLoadProcessor, Exception)

        assert self.failedLoadProcessor.id == 1
        assert self.failedLoadProcessor.storageName == "test storage"
        assert self.failedLoadProcessor.storageAction == "saved"
        assert self.failedLoadProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedLoadProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedLoadProcessor.targetComponentName == "test component"
        assert self.failedLoadProcessor.targetComponentType == "graphicCard"
        assert self.failedLoadProcessor.targetSystemId == 7
        assert self.failedLoadProcessor.targetId == 42
        assert self.failedLoadProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLoadProcessor.targetClassName == "TestTarget"
        assert self.failedLoadProcessor.targetClassId == 10
        assert self.failedLoadProcessor.targetClassCode == 256
        assert self.failedLoadProcessor.eventType == "failedLoadProcessor"
        assert self.failedLoadProcessor.event == "failed load processor"
        assert self.failedLoadProcessor.classType == "FailedLoadProcessor"
        assert self.failedLoadProcessor.className == "FailedLoadProcessor"
        assert self.failedLoadProcessor.isConform == True

    def test_creation(self):
        defaultFailedLoadProcessor = FailedLoadProcessor()
        assert defaultFailedLoadProcessor.id == 0
        assert defaultFailedLoadProcessor.readOnly == True
        assert defaultFailedLoadProcessor.storageName == ""
        assert defaultFailedLoadProcessor.storageAction == "load"
        assert defaultFailedLoadProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedLoadProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedLoadProcessor.targetComponentName == ""
        assert defaultFailedLoadProcessor.targetComponentType == ""
        assert defaultFailedLoadProcessor.targetSystemId == 0
        assert defaultFailedLoadProcessor.targetId == 0
        assert defaultFailedLoadProcessor.targetClassUuid == ""
        assert defaultFailedLoadProcessor.targetClassName == ""
        assert defaultFailedLoadProcessor.targetClassId == 0
        assert defaultFailedLoadProcessor.targetClassCode == 0
        assert defaultFailedLoadProcessor.eventType == "processorStorageError"
        assert defaultFailedLoadProcessor.event == "failed load processor"
        assert defaultFailedLoadProcessor.eventCode == 500
        assert defaultFailedLoadProcessor.eventLevel == 2
        assert defaultFailedLoadProcessor.classType == "FailedLoadProcessor"
        assert defaultFailedLoadProcessor.className == "FailedLoadProcessor"
        assert defaultFailedLoadProcessor.isConform == True

        with self.assertRaises(FailedLoadProcessor):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ProcessorStorageError):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedLoadProcessor
        with self.assertRaises(FailedLoadSystemComponent):
            raise defaultFailedLoadProcessor
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedLoadProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLoadProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ClassStorageError):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedLoadProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedLoadProcessor
        with self.assertRaises(Error):
            raise defaultFailedLoadProcessor
        with self.assertRaises(Event):
            raise defaultFailedLoadProcessor

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                FailedLoadProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLoadProcessor.to_dict()
        createdFailedLoadProcessor = FailedLoadProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedLoadProcessor, FailedLoadProcessor)
        assert createdFailedLoadProcessor == self.failedLoadProcessor
        assert createdFailedLoadProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLoadProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLoadProcessor = FailedLoadProcessor.__init_from_json__(self.failedLoadProcessor.to_json())
        assert isinstance(createdFailedLoadProcessor, FailedLoadProcessor)
        assert createdFailedLoadProcessor == self.failedLoadProcessor

        with self.assertRaises(TypeError):
            FailedLoadProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLoadProcessor = FailedLoadProcessor.__init_from_bytes__(self.failedLoadProcessor.to_bytes())
        assert isinstance(createdFailedLoadProcessor, FailedLoadProcessor)
        assert createdFailedLoadProcessor == self.failedLoadProcessor

        with self.assertRaises(TypeError):
            FailedLoadProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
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
            setattr(self.failedLoadProcessor, attributeName, newValue)
            assert getattr(self.failedLoadProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadProcessor, attributeName, badValue)
            assert getattr(self.failedLoadProcessor, attributeName) == newValue

            self.failedLoadProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadProcessor, attributeName, newValue)
            self.failedLoadProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLoadProcessor.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
            value = getattr(self.failedLoadProcessor, attributeName)
            setattr(self.failedLoadProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedLoadProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedLoadProcessor.check_attributes_conformity() == False
            assert self.failedLoadProcessor.isConform == False
            assert str(self.failedLoadProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedLoadProcessor, f"_{attributeName}", value)
            assert getattr(self.failedLoadProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedLoadProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLoadProcessor.set_target_from_instance(source) == True
        assert self.failedLoadProcessor.targetId == 55
        assert self.failedLoadProcessor.targetClassUuid == source.uuid
        assert self.failedLoadProcessor.targetClassName == source.className
        assert self.failedLoadProcessor.targetClassId == 12
        assert self.failedLoadProcessor.targetClassCode == 0x120
        assert self.failedLoadProcessor.targetComponentName == source.componentName
        assert self.failedLoadProcessor.targetComponentType == source.componentType
        assert self.failedLoadProcessor.targetSystemId == source.systemId
        assert self.failedLoadProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedLoadProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedLoadProcessor.set_target_from_instance(badSource) == False
        assert self.failedLoadProcessor.targetId == 55

        source._componentName = 123
        assert self.failedLoadProcessor.set_target_from_instance(source) == False

        self.failedLoadProcessor.lock()
        assert self.failedLoadProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLoadProcessor.set_target_from_component(source) == True
        assert self.failedLoadProcessor.targetId == 55
        assert self.failedLoadProcessor.targetClassUuid == source.uuid
        assert self.failedLoadProcessor.targetClassName == source.className
        assert self.failedLoadProcessor.targetClassId == 12
        assert self.failedLoadProcessor.targetClassCode == 0x120
        assert self.failedLoadProcessor.targetComponentName == source.componentName
        assert self.failedLoadProcessor.targetComponentType == source.componentType
        assert self.failedLoadProcessor.targetSystemId == source.systemId
        assert self.failedLoadProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedLoadProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedLoadProcessor.set_target_from_component(badSource) == False
        assert self.failedLoadProcessor.targetId == 55

        source._componentName = 123
        assert self.failedLoadProcessor.set_target_from_component(source) == False

        self.failedLoadProcessor.lock()
        assert self.failedLoadProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLoadProcessor.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.failedLoadProcessor.storageName == "new storage"
        assert self.failedLoadProcessor.storageAction == "loaded"
        assert self.failedLoadProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedLoadProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedLoadProcessor.targetComponentName == "new component"
        assert self.failedLoadProcessor.targetComponentType == "soundCard"
        assert self.failedLoadProcessor.targetSystemId == 8
        assert self.failedLoadProcessor.targetId == 43
        assert self.failedLoadProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedLoadProcessor.targetClassName == "NewTarget"
        assert self.failedLoadProcessor.targetClassId == 11
        assert self.failedLoadProcessor.targetClassCode == 257
        assert self.failedLoadProcessor.description == "updated"

        assert self.failedLoadProcessor.update({"unknownKey": 1}) == False
        assert self.failedLoadProcessor.update("not_a_dict") == False
        assert self.failedLoadProcessor.update({"readOnly": True}) == True
        assert self.failedLoadProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLoadProcessor.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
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
        assert data["checksum"] == self.failedLoadProcessor.checksum
        assert "checksum" not in self.failedLoadProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLoadProcessor(readOnly=False)
        assert target.from_dict(self.failedLoadProcessor.to_dict()) == True
        assert target == self.failedLoadProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLoadProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLoadProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLoadProcessor)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.failedLoadProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLoadProcessor.uuid == "restored-uuid"
        assert self.failedLoadProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLoadProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLoadProcessor.checksum
        assert self.failedLoadProcessor.restore_identity({}) == False
        assert self.failedLoadProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLoadProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLoadProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLoadProcessor.clone()
            assert clone.uuid != self.failedLoadProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLoadProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLoadProcessor = self.build_failedLoadProcessor(readOnly=True)
        assert lockedFailedLoadProcessor.unlock() == True
        assert lockedFailedLoadProcessor.instanceVersion == 2
        assert lockedFailedLoadProcessor.unlock() == False
        assert lockedFailedLoadProcessor.instanceVersion == 2
