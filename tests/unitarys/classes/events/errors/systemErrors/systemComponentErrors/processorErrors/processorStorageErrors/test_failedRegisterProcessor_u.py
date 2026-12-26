"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedRegisterProcessor import *

class Test_failedRegisterProcessor_u(unittest.TestCase):
    """
        testing class of the FailedRegisterProcessor

            attribute:
                failedRegisterProcessor: class to test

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

    def build_failedRegisterProcessor(self, readOnly: bool = False):
        return FailedRegisterProcessor(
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
            eventType="failedRegisterProcessor",
            event="failed register processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRegisterProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRegisterProcessor",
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
            self.failedRegisterProcessor = self.build_failedRegisterProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRegisterProcessor, FailedRegisterProcessor)
        assert isinstance(self.failedRegisterProcessor, ProcessorStorageError)
        assert isinstance(self.failedRegisterProcessor, ProcessorError)
        assert isinstance(self.failedRegisterProcessor, ProcessorEvent)
        assert isinstance(self.failedRegisterProcessor, FailedRegisterSystemComponent)
        assert isinstance(self.failedRegisterProcessor, SystemComponentStorageError)
        assert isinstance(self.failedRegisterProcessor, SystemComponentError)
        assert isinstance(self.failedRegisterProcessor, SystemComponentEvent)
        assert isinstance(self.failedRegisterProcessor, ClassStorageError)
        assert isinstance(self.failedRegisterProcessor, ClassStorageEvent)
        assert isinstance(self.failedRegisterProcessor, ClassError)
        assert isinstance(self.failedRegisterProcessor, ClassEvent)
        assert isinstance(self.failedRegisterProcessor, Error)
        assert isinstance(self.failedRegisterProcessor, Event)
        assert isinstance(self.failedRegisterProcessor, MainClass)
        assert isinstance(self.failedRegisterProcessor, Exception)

        assert self.failedRegisterProcessor.id == 1
        assert self.failedRegisterProcessor.storageName == "test storage"
        assert self.failedRegisterProcessor.storageAction == "saved"
        assert self.failedRegisterProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedRegisterProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedRegisterProcessor.targetComponentName == "test component"
        assert self.failedRegisterProcessor.targetComponentType == "graphicCard"
        assert self.failedRegisterProcessor.targetSystemId == 7
        assert self.failedRegisterProcessor.targetId == 42
        assert self.failedRegisterProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRegisterProcessor.targetClassName == "TestTarget"
        assert self.failedRegisterProcessor.targetClassId == 10
        assert self.failedRegisterProcessor.targetClassCode == 256
        assert self.failedRegisterProcessor.eventType == "failedRegisterProcessor"
        assert self.failedRegisterProcessor.event == "failed register processor"
        assert self.failedRegisterProcessor.classType == "FailedRegisterProcessor"
        assert self.failedRegisterProcessor.className == "FailedRegisterProcessor"
        assert self.failedRegisterProcessor.isConform == True

    def test_creation(self):
        defaultFailedRegisterProcessor = FailedRegisterProcessor()
        assert defaultFailedRegisterProcessor.id == 0
        assert defaultFailedRegisterProcessor.readOnly == True
        assert defaultFailedRegisterProcessor.storageName == ""
        assert defaultFailedRegisterProcessor.storageAction == "register"
        assert defaultFailedRegisterProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedRegisterProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedRegisterProcessor.targetComponentName == ""
        assert defaultFailedRegisterProcessor.targetComponentType == ""
        assert defaultFailedRegisterProcessor.targetSystemId == 0
        assert defaultFailedRegisterProcessor.targetId == 0
        assert defaultFailedRegisterProcessor.targetClassUuid == ""
        assert defaultFailedRegisterProcessor.targetClassName == ""
        assert defaultFailedRegisterProcessor.targetClassId == 0
        assert defaultFailedRegisterProcessor.targetClassCode == 0
        assert defaultFailedRegisterProcessor.eventType == "processorStorageError"
        assert defaultFailedRegisterProcessor.event == "failed register processor"
        assert defaultFailedRegisterProcessor.eventCode == 500
        assert defaultFailedRegisterProcessor.eventLevel == 2
        assert defaultFailedRegisterProcessor.classType == "FailedRegisterProcessor"
        assert defaultFailedRegisterProcessor.className == "FailedRegisterProcessor"
        assert defaultFailedRegisterProcessor.isConform == True

        with self.assertRaises(FailedRegisterProcessor):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ProcessorStorageError):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(FailedRegisterSystemComponent):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(SystemComponentStorageError):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ClassStorageError):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ClassStorageEvent):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(Error):
            raise defaultFailedRegisterProcessor
        with self.assertRaises(Event):
            raise defaultFailedRegisterProcessor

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
                FailedRegisterProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRegisterProcessor.to_dict()
        createdFailedRegisterProcessor = FailedRegisterProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedRegisterProcessor, FailedRegisterProcessor)
        assert createdFailedRegisterProcessor == self.failedRegisterProcessor
        assert createdFailedRegisterProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRegisterProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRegisterProcessor = FailedRegisterProcessor.__init_from_json__(self.failedRegisterProcessor.to_json())
        assert isinstance(createdFailedRegisterProcessor, FailedRegisterProcessor)
        assert createdFailedRegisterProcessor == self.failedRegisterProcessor

        with self.assertRaises(TypeError):
            FailedRegisterProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRegisterProcessor = FailedRegisterProcessor.__init_from_bytes__(self.failedRegisterProcessor.to_bytes())
        assert isinstance(createdFailedRegisterProcessor, FailedRegisterProcessor)
        assert createdFailedRegisterProcessor == self.failedRegisterProcessor

        with self.assertRaises(TypeError):
            FailedRegisterProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRegisterProcessor, attributeName, newValue)
            assert getattr(self.failedRegisterProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRegisterProcessor, attributeName, badValue)
            assert getattr(self.failedRegisterProcessor, attributeName) == newValue

            self.failedRegisterProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRegisterProcessor, attributeName, newValue)
            self.failedRegisterProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRegisterProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedRegisterProcessor, attributeName)
            setattr(self.failedRegisterProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedRegisterProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedRegisterProcessor.check_attributes_conformity() == False
            assert self.failedRegisterProcessor.isConform == False
            assert str(self.failedRegisterProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedRegisterProcessor, f"_{attributeName}", value)
            assert getattr(self.failedRegisterProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedRegisterProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRegisterProcessor.set_target_from_instance(source) == True
        assert self.failedRegisterProcessor.targetId == 55
        assert self.failedRegisterProcessor.targetClassUuid == source.uuid
        assert self.failedRegisterProcessor.targetClassName == source.className
        assert self.failedRegisterProcessor.targetClassId == 12
        assert self.failedRegisterProcessor.targetClassCode == 0x120
        assert self.failedRegisterProcessor.targetComponentName == source.componentName
        assert self.failedRegisterProcessor.targetComponentType == source.componentType
        assert self.failedRegisterProcessor.targetSystemId == source.systemId
        assert self.failedRegisterProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRegisterProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedRegisterProcessor.set_target_from_instance(badSource) == False
        assert self.failedRegisterProcessor.targetId == 55

        source._componentName = 123
        assert self.failedRegisterProcessor.set_target_from_instance(source) == False

        self.failedRegisterProcessor.lock()
        assert self.failedRegisterProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRegisterProcessor.set_target_from_component(source) == True
        assert self.failedRegisterProcessor.targetId == 55
        assert self.failedRegisterProcessor.targetClassUuid == source.uuid
        assert self.failedRegisterProcessor.targetClassName == source.className
        assert self.failedRegisterProcessor.targetClassId == 12
        assert self.failedRegisterProcessor.targetClassCode == 0x120
        assert self.failedRegisterProcessor.targetComponentName == source.componentName
        assert self.failedRegisterProcessor.targetComponentType == source.componentType
        assert self.failedRegisterProcessor.targetSystemId == source.systemId
        assert self.failedRegisterProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRegisterProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedRegisterProcessor.set_target_from_component(badSource) == False
        assert self.failedRegisterProcessor.targetId == 55

        source._componentName = 123
        assert self.failedRegisterProcessor.set_target_from_component(source) == False

        self.failedRegisterProcessor.lock()
        assert self.failedRegisterProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRegisterProcessor.update({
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
        assert self.failedRegisterProcessor.storageName == "new storage"
        assert self.failedRegisterProcessor.storageAction == "loaded"
        assert self.failedRegisterProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedRegisterProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedRegisterProcessor.targetComponentName == "new component"
        assert self.failedRegisterProcessor.targetComponentType == "soundCard"
        assert self.failedRegisterProcessor.targetSystemId == 8
        assert self.failedRegisterProcessor.targetId == 43
        assert self.failedRegisterProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedRegisterProcessor.targetClassName == "NewTarget"
        assert self.failedRegisterProcessor.targetClassId == 11
        assert self.failedRegisterProcessor.targetClassCode == 257
        assert self.failedRegisterProcessor.description == "updated"

        assert self.failedRegisterProcessor.update({"unknownKey": 1}) == False
        assert self.failedRegisterProcessor.update("not_a_dict") == False
        assert self.failedRegisterProcessor.update({"readOnly": True}) == True
        assert self.failedRegisterProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRegisterProcessor.to_dict()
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
        assert data["checksum"] == self.failedRegisterProcessor.checksum
        assert "checksum" not in self.failedRegisterProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRegisterProcessor(readOnly=False)
        assert target.from_dict(self.failedRegisterProcessor.to_dict()) == True
        assert target == self.failedRegisterProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRegisterProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRegisterProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRegisterProcessor)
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
        assert self.failedRegisterProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRegisterProcessor.uuid == "restored-uuid"
        assert self.failedRegisterProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRegisterProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRegisterProcessor.checksum
        assert self.failedRegisterProcessor.restore_identity({}) == False
        assert self.failedRegisterProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRegisterProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRegisterProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRegisterProcessor.clone()
            assert clone.uuid != self.failedRegisterProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRegisterProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRegisterProcessor = self.build_failedRegisterProcessor(readOnly=True)
        assert lockedFailedRegisterProcessor.unlock() == True
        assert lockedFailedRegisterProcessor.instanceVersion == 2
        assert lockedFailedRegisterProcessor.unlock() == False
        assert lockedFailedRegisterProcessor.instanceVersion == 2
