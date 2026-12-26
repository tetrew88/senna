"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedUnregisterProcessor import *

class Test_failedUnregisterProcessor_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterProcessor

            attribute:
                failedUnregisterProcessor: class to test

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

    def build_failedUnregisterProcessor(self, readOnly: bool = False):
        return FailedUnregisterProcessor(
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
            eventType="failedUnregisterProcessor",
            event="failed unregister processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterProcessor",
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
            self.failedUnregisterProcessor = self.build_failedUnregisterProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterProcessor, FailedUnregisterProcessor)
        assert isinstance(self.failedUnregisterProcessor, ProcessorStorageError)
        assert isinstance(self.failedUnregisterProcessor, ProcessorError)
        assert isinstance(self.failedUnregisterProcessor, ProcessorEvent)
        assert isinstance(self.failedUnregisterProcessor, FailedUnregisterSystemComponent)
        assert isinstance(self.failedUnregisterProcessor, SystemComponentStorageError)
        assert isinstance(self.failedUnregisterProcessor, SystemComponentError)
        assert isinstance(self.failedUnregisterProcessor, SystemComponentEvent)
        assert isinstance(self.failedUnregisterProcessor, ClassStorageError)
        assert isinstance(self.failedUnregisterProcessor, ClassStorageEvent)
        assert isinstance(self.failedUnregisterProcessor, ClassError)
        assert isinstance(self.failedUnregisterProcessor, ClassEvent)
        assert isinstance(self.failedUnregisterProcessor, Error)
        assert isinstance(self.failedUnregisterProcessor, Event)
        assert isinstance(self.failedUnregisterProcessor, MainClass)
        assert isinstance(self.failedUnregisterProcessor, Exception)

        assert self.failedUnregisterProcessor.id == 1
        assert self.failedUnregisterProcessor.storageName == "test storage"
        assert self.failedUnregisterProcessor.storageAction == "saved"
        assert self.failedUnregisterProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUnregisterProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedUnregisterProcessor.targetComponentName == "test component"
        assert self.failedUnregisterProcessor.targetComponentType == "graphicCard"
        assert self.failedUnregisterProcessor.targetSystemId == 7
        assert self.failedUnregisterProcessor.targetId == 42
        assert self.failedUnregisterProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnregisterProcessor.targetClassName == "TestTarget"
        assert self.failedUnregisterProcessor.targetClassId == 10
        assert self.failedUnregisterProcessor.targetClassCode == 256
        assert self.failedUnregisterProcessor.eventType == "failedUnregisterProcessor"
        assert self.failedUnregisterProcessor.event == "failed unregister processor"
        assert self.failedUnregisterProcessor.classType == "FailedUnregisterProcessor"
        assert self.failedUnregisterProcessor.className == "FailedUnregisterProcessor"
        assert self.failedUnregisterProcessor.isConform == True

    def test_creation(self):
        defaultFailedUnregisterProcessor = FailedUnregisterProcessor()
        assert defaultFailedUnregisterProcessor.id == 0
        assert defaultFailedUnregisterProcessor.readOnly == True
        assert defaultFailedUnregisterProcessor.storageName == ""
        assert defaultFailedUnregisterProcessor.storageAction == "unregister"
        assert defaultFailedUnregisterProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUnregisterProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUnregisterProcessor.targetComponentName == ""
        assert defaultFailedUnregisterProcessor.targetComponentType == ""
        assert defaultFailedUnregisterProcessor.targetSystemId == 0
        assert defaultFailedUnregisterProcessor.targetId == 0
        assert defaultFailedUnregisterProcessor.targetClassUuid == ""
        assert defaultFailedUnregisterProcessor.targetClassName == ""
        assert defaultFailedUnregisterProcessor.targetClassId == 0
        assert defaultFailedUnregisterProcessor.targetClassCode == 0
        assert defaultFailedUnregisterProcessor.eventType == "processorStorageError"
        assert defaultFailedUnregisterProcessor.event == "failed unregister processor"
        assert defaultFailedUnregisterProcessor.eventCode == 500
        assert defaultFailedUnregisterProcessor.eventLevel == 2
        assert defaultFailedUnregisterProcessor.classType == "FailedUnregisterProcessor"
        assert defaultFailedUnregisterProcessor.className == "FailedUnregisterProcessor"
        assert defaultFailedUnregisterProcessor.isConform == True

        with self.assertRaises(FailedUnregisterProcessor):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ProcessorStorageError):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ClassStorageError):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(Error):
            raise defaultFailedUnregisterProcessor
        with self.assertRaises(Event):
            raise defaultFailedUnregisterProcessor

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
                FailedUnregisterProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterProcessor.to_dict()
        createdFailedUnregisterProcessor = FailedUnregisterProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnregisterProcessor, FailedUnregisterProcessor)
        assert createdFailedUnregisterProcessor == self.failedUnregisterProcessor
        assert createdFailedUnregisterProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnregisterProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnregisterProcessor = FailedUnregisterProcessor.__init_from_json__(self.failedUnregisterProcessor.to_json())
        assert isinstance(createdFailedUnregisterProcessor, FailedUnregisterProcessor)
        assert createdFailedUnregisterProcessor == self.failedUnregisterProcessor

        with self.assertRaises(TypeError):
            FailedUnregisterProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnregisterProcessor = FailedUnregisterProcessor.__init_from_bytes__(self.failedUnregisterProcessor.to_bytes())
        assert isinstance(createdFailedUnregisterProcessor, FailedUnregisterProcessor)
        assert createdFailedUnregisterProcessor == self.failedUnregisterProcessor

        with self.assertRaises(TypeError):
            FailedUnregisterProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnregisterProcessor, attributeName, newValue)
            assert getattr(self.failedUnregisterProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterProcessor, attributeName, badValue)
            assert getattr(self.failedUnregisterProcessor, attributeName) == newValue

            self.failedUnregisterProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterProcessor, attributeName, newValue)
            self.failedUnregisterProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnregisterProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedUnregisterProcessor, attributeName)
            setattr(self.failedUnregisterProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedUnregisterProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedUnregisterProcessor.check_attributes_conformity() == False
            assert self.failedUnregisterProcessor.isConform == False
            assert str(self.failedUnregisterProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedUnregisterProcessor, f"_{attributeName}", value)
            assert getattr(self.failedUnregisterProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedUnregisterProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnregisterProcessor.set_target_from_instance(source) == True
        assert self.failedUnregisterProcessor.targetId == 55
        assert self.failedUnregisterProcessor.targetClassUuid == source.uuid
        assert self.failedUnregisterProcessor.targetClassName == source.className
        assert self.failedUnregisterProcessor.targetClassId == 12
        assert self.failedUnregisterProcessor.targetClassCode == 0x120
        assert self.failedUnregisterProcessor.targetComponentName == source.componentName
        assert self.failedUnregisterProcessor.targetComponentType == source.componentType
        assert self.failedUnregisterProcessor.targetSystemId == source.systemId
        assert self.failedUnregisterProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUnregisterProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUnregisterProcessor.set_target_from_instance(badSource) == False
        assert self.failedUnregisterProcessor.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterProcessor.set_target_from_instance(source) == False

        self.failedUnregisterProcessor.lock()
        assert self.failedUnregisterProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnregisterProcessor.set_target_from_component(source) == True
        assert self.failedUnregisterProcessor.targetId == 55
        assert self.failedUnregisterProcessor.targetClassUuid == source.uuid
        assert self.failedUnregisterProcessor.targetClassName == source.className
        assert self.failedUnregisterProcessor.targetClassId == 12
        assert self.failedUnregisterProcessor.targetClassCode == 0x120
        assert self.failedUnregisterProcessor.targetComponentName == source.componentName
        assert self.failedUnregisterProcessor.targetComponentType == source.componentType
        assert self.failedUnregisterProcessor.targetSystemId == source.systemId
        assert self.failedUnregisterProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUnregisterProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUnregisterProcessor.set_target_from_component(badSource) == False
        assert self.failedUnregisterProcessor.targetId == 55

        source._componentName = 123
        assert self.failedUnregisterProcessor.set_target_from_component(source) == False

        self.failedUnregisterProcessor.lock()
        assert self.failedUnregisterProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnregisterProcessor.update({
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
        assert self.failedUnregisterProcessor.storageName == "new storage"
        assert self.failedUnregisterProcessor.storageAction == "loaded"
        assert self.failedUnregisterProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUnregisterProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedUnregisterProcessor.targetComponentName == "new component"
        assert self.failedUnregisterProcessor.targetComponentType == "soundCard"
        assert self.failedUnregisterProcessor.targetSystemId == 8
        assert self.failedUnregisterProcessor.targetId == 43
        assert self.failedUnregisterProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedUnregisterProcessor.targetClassName == "NewTarget"
        assert self.failedUnregisterProcessor.targetClassId == 11
        assert self.failedUnregisterProcessor.targetClassCode == 257
        assert self.failedUnregisterProcessor.description == "updated"

        assert self.failedUnregisterProcessor.update({"unknownKey": 1}) == False
        assert self.failedUnregisterProcessor.update("not_a_dict") == False
        assert self.failedUnregisterProcessor.update({"readOnly": True}) == True
        assert self.failedUnregisterProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnregisterProcessor.to_dict()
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
        assert data["checksum"] == self.failedUnregisterProcessor.checksum
        assert "checksum" not in self.failedUnregisterProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnregisterProcessor(readOnly=False)
        assert target.from_dict(self.failedUnregisterProcessor.to_dict()) == True
        assert target == self.failedUnregisterProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnregisterProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnregisterProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnregisterProcessor)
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
        assert self.failedUnregisterProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnregisterProcessor.uuid == "restored-uuid"
        assert self.failedUnregisterProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnregisterProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnregisterProcessor.checksum
        assert self.failedUnregisterProcessor.restore_identity({}) == False
        assert self.failedUnregisterProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnregisterProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnregisterProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnregisterProcessor.clone()
            assert clone.uuid != self.failedUnregisterProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnregisterProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnregisterProcessor = self.build_failedUnregisterProcessor(readOnly=True)
        assert lockedFailedUnregisterProcessor.unlock() == True
        assert lockedFailedUnregisterProcessor.instanceVersion == 2
        assert lockedFailedUnregisterProcessor.unlock() == False
        assert lockedFailedUnregisterProcessor.instanceVersion == 2
