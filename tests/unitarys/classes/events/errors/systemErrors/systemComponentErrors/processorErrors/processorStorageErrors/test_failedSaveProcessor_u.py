"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedSaveProcessor import *

class Test_failedSaveProcessor_u(unittest.TestCase):
    """
        testing class of the FailedSaveProcessor

            attribute:
                failedSaveProcessor: class to test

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

    def build_failedSaveProcessor(self, readOnly: bool = False):
        return FailedSaveProcessor(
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
            eventType="failedSaveProcessor",
            event="failed save processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveProcessor",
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
            self.failedSaveProcessor = self.build_failedSaveProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSaveProcessor, FailedSaveProcessor)
        assert isinstance(self.failedSaveProcessor, ProcessorStorageError)
        assert isinstance(self.failedSaveProcessor, ProcessorError)
        assert isinstance(self.failedSaveProcessor, ProcessorEvent)
        assert isinstance(self.failedSaveProcessor, FailedSaveSystemComponent)
        assert isinstance(self.failedSaveProcessor, SystemComponentStorageError)
        assert isinstance(self.failedSaveProcessor, SystemComponentError)
        assert isinstance(self.failedSaveProcessor, SystemComponentEvent)
        assert isinstance(self.failedSaveProcessor, ClassStorageError)
        assert isinstance(self.failedSaveProcessor, ClassStorageEvent)
        assert isinstance(self.failedSaveProcessor, ClassError)
        assert isinstance(self.failedSaveProcessor, ClassEvent)
        assert isinstance(self.failedSaveProcessor, Error)
        assert isinstance(self.failedSaveProcessor, Event)
        assert isinstance(self.failedSaveProcessor, MainClass)
        assert isinstance(self.failedSaveProcessor, Exception)

        assert self.failedSaveProcessor.id == 1
        assert self.failedSaveProcessor.storageName == "test storage"
        assert self.failedSaveProcessor.storageAction == "saved"
        assert self.failedSaveProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedSaveProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedSaveProcessor.targetComponentName == "test component"
        assert self.failedSaveProcessor.targetComponentType == "graphicCard"
        assert self.failedSaveProcessor.targetSystemId == 7
        assert self.failedSaveProcessor.targetId == 42
        assert self.failedSaveProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSaveProcessor.targetClassName == "TestTarget"
        assert self.failedSaveProcessor.targetClassId == 10
        assert self.failedSaveProcessor.targetClassCode == 256
        assert self.failedSaveProcessor.eventType == "failedSaveProcessor"
        assert self.failedSaveProcessor.event == "failed save processor"
        assert self.failedSaveProcessor.classType == "FailedSaveProcessor"
        assert self.failedSaveProcessor.className == "FailedSaveProcessor"
        assert self.failedSaveProcessor.isConform == True

    def test_creation(self):
        defaultFailedSaveProcessor = FailedSaveProcessor()
        assert defaultFailedSaveProcessor.id == 0
        assert defaultFailedSaveProcessor.readOnly == True
        assert defaultFailedSaveProcessor.storageName == ""
        assert defaultFailedSaveProcessor.storageAction == "save"
        assert defaultFailedSaveProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedSaveProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedSaveProcessor.targetComponentName == ""
        assert defaultFailedSaveProcessor.targetComponentType == ""
        assert defaultFailedSaveProcessor.targetSystemId == 0
        assert defaultFailedSaveProcessor.targetId == 0
        assert defaultFailedSaveProcessor.targetClassUuid == ""
        assert defaultFailedSaveProcessor.targetClassName == ""
        assert defaultFailedSaveProcessor.targetClassId == 0
        assert defaultFailedSaveProcessor.targetClassCode == 0
        assert defaultFailedSaveProcessor.eventType == "processorStorageError"
        assert defaultFailedSaveProcessor.event == "failed save processor"
        assert defaultFailedSaveProcessor.eventCode == 500
        assert defaultFailedSaveProcessor.eventLevel == 2
        assert defaultFailedSaveProcessor.classType == "FailedSaveProcessor"
        assert defaultFailedSaveProcessor.className == "FailedSaveProcessor"
        assert defaultFailedSaveProcessor.isConform == True

        with self.assertRaises(FailedSaveProcessor):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ProcessorStorageError):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedSaveProcessor
        with self.assertRaises(FailedSaveSystemComponent):
            raise defaultFailedSaveProcessor
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedSaveProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSaveProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ClassStorageError):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedSaveProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedSaveProcessor
        with self.assertRaises(Error):
            raise defaultFailedSaveProcessor
        with self.assertRaises(Event):
            raise defaultFailedSaveProcessor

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
                FailedSaveProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSaveProcessor.to_dict()
        createdFailedSaveProcessor = FailedSaveProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedSaveProcessor, FailedSaveProcessor)
        assert createdFailedSaveProcessor == self.failedSaveProcessor
        assert createdFailedSaveProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSaveProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSaveProcessor = FailedSaveProcessor.__init_from_json__(self.failedSaveProcessor.to_json())
        assert isinstance(createdFailedSaveProcessor, FailedSaveProcessor)
        assert createdFailedSaveProcessor == self.failedSaveProcessor

        with self.assertRaises(TypeError):
            FailedSaveProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSaveProcessor = FailedSaveProcessor.__init_from_bytes__(self.failedSaveProcessor.to_bytes())
        assert isinstance(createdFailedSaveProcessor, FailedSaveProcessor)
        assert createdFailedSaveProcessor == self.failedSaveProcessor

        with self.assertRaises(TypeError):
            FailedSaveProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedSaveProcessor, attributeName, newValue)
            assert getattr(self.failedSaveProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveProcessor, attributeName, badValue)
            assert getattr(self.failedSaveProcessor, attributeName) == newValue

            self.failedSaveProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSaveProcessor, attributeName, newValue)
            self.failedSaveProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSaveProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedSaveProcessor, attributeName)
            setattr(self.failedSaveProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedSaveProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedSaveProcessor.check_attributes_conformity() == False
            assert self.failedSaveProcessor.isConform == False
            assert str(self.failedSaveProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedSaveProcessor, f"_{attributeName}", value)
            assert getattr(self.failedSaveProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedSaveProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSaveProcessor.set_target_from_instance(source) == True
        assert self.failedSaveProcessor.targetId == 55
        assert self.failedSaveProcessor.targetClassUuid == source.uuid
        assert self.failedSaveProcessor.targetClassName == source.className
        assert self.failedSaveProcessor.targetClassId == 12
        assert self.failedSaveProcessor.targetClassCode == 0x120
        assert self.failedSaveProcessor.targetComponentName == source.componentName
        assert self.failedSaveProcessor.targetComponentType == source.componentType
        assert self.failedSaveProcessor.targetSystemId == source.systemId
        assert self.failedSaveProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedSaveProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedSaveProcessor.set_target_from_instance(badSource) == False
        assert self.failedSaveProcessor.targetId == 55

        source._componentName = 123
        assert self.failedSaveProcessor.set_target_from_instance(source) == False

        self.failedSaveProcessor.lock()
        assert self.failedSaveProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSaveProcessor.set_target_from_component(source) == True
        assert self.failedSaveProcessor.targetId == 55
        assert self.failedSaveProcessor.targetClassUuid == source.uuid
        assert self.failedSaveProcessor.targetClassName == source.className
        assert self.failedSaveProcessor.targetClassId == 12
        assert self.failedSaveProcessor.targetClassCode == 0x120
        assert self.failedSaveProcessor.targetComponentName == source.componentName
        assert self.failedSaveProcessor.targetComponentType == source.componentType
        assert self.failedSaveProcessor.targetSystemId == source.systemId
        assert self.failedSaveProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedSaveProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedSaveProcessor.set_target_from_component(badSource) == False
        assert self.failedSaveProcessor.targetId == 55

        source._componentName = 123
        assert self.failedSaveProcessor.set_target_from_component(source) == False

        self.failedSaveProcessor.lock()
        assert self.failedSaveProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSaveProcessor.update({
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
        assert self.failedSaveProcessor.storageName == "new storage"
        assert self.failedSaveProcessor.storageAction == "loaded"
        assert self.failedSaveProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedSaveProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedSaveProcessor.targetComponentName == "new component"
        assert self.failedSaveProcessor.targetComponentType == "soundCard"
        assert self.failedSaveProcessor.targetSystemId == 8
        assert self.failedSaveProcessor.targetId == 43
        assert self.failedSaveProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedSaveProcessor.targetClassName == "NewTarget"
        assert self.failedSaveProcessor.targetClassId == 11
        assert self.failedSaveProcessor.targetClassCode == 257
        assert self.failedSaveProcessor.description == "updated"

        assert self.failedSaveProcessor.update({"unknownKey": 1}) == False
        assert self.failedSaveProcessor.update("not_a_dict") == False
        assert self.failedSaveProcessor.update({"readOnly": True}) == True
        assert self.failedSaveProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSaveProcessor.to_dict()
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
        assert data["checksum"] == self.failedSaveProcessor.checksum
        assert "checksum" not in self.failedSaveProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSaveProcessor(readOnly=False)
        assert target.from_dict(self.failedSaveProcessor.to_dict()) == True
        assert target == self.failedSaveProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSaveProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSaveProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSaveProcessor)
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
        assert self.failedSaveProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSaveProcessor.uuid == "restored-uuid"
        assert self.failedSaveProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSaveProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSaveProcessor.checksum
        assert self.failedSaveProcessor.restore_identity({}) == False
        assert self.failedSaveProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSaveProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSaveProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSaveProcessor.clone()
            assert clone.uuid != self.failedSaveProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSaveProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSaveProcessor = self.build_failedSaveProcessor(readOnly=True)
        assert lockedFailedSaveProcessor.unlock() == True
        assert lockedFailedSaveProcessor.instanceVersion == 2
        assert lockedFailedSaveProcessor.unlock() == False
        assert lockedFailedSaveProcessor.instanceVersion == 2
