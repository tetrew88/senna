"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorExtraData import *

class Test_failedUpdateProcessorExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorExtraData

            attribute:
                failedUpdateProcessorExtraData: class to test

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

    def build_failedUpdateProcessorExtraData(self, readOnly: bool = False):
        return FailedUpdateProcessorExtraData(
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
            eventType="failedUpdateProcessorExtraData",
            event="failed update processor extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorExtraData",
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
            self.failedUpdateProcessorExtraData = self.build_failedUpdateProcessorExtraData()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessorExtraData, FailedUpdateProcessorExtraData)
        assert isinstance(self.failedUpdateProcessorExtraData, ProcessorMetadataError)
        assert isinstance(self.failedUpdateProcessorExtraData, ProcessorError)
        assert isinstance(self.failedUpdateProcessorExtraData, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessorExtraData, FailedUpdateSystemComponentExtraData)
        assert isinstance(self.failedUpdateProcessorExtraData, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateProcessorExtraData, SystemComponentError)
        assert isinstance(self.failedUpdateProcessorExtraData, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessorExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateProcessorExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateProcessorExtraData, ClassError)
        assert isinstance(self.failedUpdateProcessorExtraData, ClassEvent)
        assert isinstance(self.failedUpdateProcessorExtraData, Error)
        assert isinstance(self.failedUpdateProcessorExtraData, Event)
        assert isinstance(self.failedUpdateProcessorExtraData, MainClass)
        assert isinstance(self.failedUpdateProcessorExtraData, Exception)

        assert self.failedUpdateProcessorExtraData.id == 1
        assert self.failedUpdateProcessorExtraData.metadataField == "description"
        assert self.failedUpdateProcessorExtraData.modifiedKeys == ["description"]
        assert self.failedUpdateProcessorExtraData.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessorExtraData.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessorExtraData.targetComponentName == "test component"
        assert self.failedUpdateProcessorExtraData.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessorExtraData.targetSystemId == 7
        assert self.failedUpdateProcessorExtraData.targetId == 42
        assert self.failedUpdateProcessorExtraData.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessorExtraData.targetClassName == "TestTarget"
        assert self.failedUpdateProcessorExtraData.targetClassId == 10
        assert self.failedUpdateProcessorExtraData.targetClassCode == 256
        assert self.failedUpdateProcessorExtraData.eventType == "failedUpdateProcessorExtraData"
        assert self.failedUpdateProcessorExtraData.event == "failed update processor extra data"
        assert self.failedUpdateProcessorExtraData.classType == "FailedUpdateProcessorExtraData"
        assert self.failedUpdateProcessorExtraData.className == "FailedUpdateProcessorExtraData"
        assert self.failedUpdateProcessorExtraData.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessorExtraData = FailedUpdateProcessorExtraData()
        assert defaultFailedUpdateProcessorExtraData.id == 0
        assert defaultFailedUpdateProcessorExtraData.readOnly == True
        assert defaultFailedUpdateProcessorExtraData.metadataField == "extraData"
        assert defaultFailedUpdateProcessorExtraData.modifiedKeys == []
        assert defaultFailedUpdateProcessorExtraData.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessorExtraData.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessorExtraData.targetComponentName == ""
        assert defaultFailedUpdateProcessorExtraData.targetComponentType == ""
        assert defaultFailedUpdateProcessorExtraData.targetSystemId == 0
        assert defaultFailedUpdateProcessorExtraData.targetId == 0
        assert defaultFailedUpdateProcessorExtraData.targetClassUuid == ""
        assert defaultFailedUpdateProcessorExtraData.targetClassName == ""
        assert defaultFailedUpdateProcessorExtraData.targetClassId == 0
        assert defaultFailedUpdateProcessorExtraData.targetClassCode == 0
        assert defaultFailedUpdateProcessorExtraData.eventType == "processorMetadataError"
        assert defaultFailedUpdateProcessorExtraData.event == "failed update processor extra data"
        assert defaultFailedUpdateProcessorExtraData.eventCode == 500
        assert defaultFailedUpdateProcessorExtraData.eventLevel == 2
        assert defaultFailedUpdateProcessorExtraData.classType == "FailedUpdateProcessorExtraData"
        assert defaultFailedUpdateProcessorExtraData.className == "FailedUpdateProcessorExtraData"
        assert defaultFailedUpdateProcessorExtraData.isConform == True

        with self.assertRaises(FailedUpdateProcessorExtraData):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ProcessorMetadataError):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessorExtraData
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessorExtraData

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
                FailedUpdateProcessorExtraData(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessorExtraData.to_dict()
        createdFailedUpdateProcessorExtraData = FailedUpdateProcessorExtraData.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessorExtraData, FailedUpdateProcessorExtraData)
        assert createdFailedUpdateProcessorExtraData == self.failedUpdateProcessorExtraData
        assert createdFailedUpdateProcessorExtraData.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessorExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorExtraData.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessorExtraData = FailedUpdateProcessorExtraData.__init_from_json__(self.failedUpdateProcessorExtraData.to_json())
        assert isinstance(createdFailedUpdateProcessorExtraData, FailedUpdateProcessorExtraData)
        assert createdFailedUpdateProcessorExtraData == self.failedUpdateProcessorExtraData

        with self.assertRaises(TypeError):
            FailedUpdateProcessorExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorExtraData.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessorExtraData = FailedUpdateProcessorExtraData.__init_from_bytes__(self.failedUpdateProcessorExtraData.to_bytes())
        assert isinstance(createdFailedUpdateProcessorExtraData, FailedUpdateProcessorExtraData)
        assert createdFailedUpdateProcessorExtraData == self.failedUpdateProcessorExtraData

        with self.assertRaises(TypeError):
            FailedUpdateProcessorExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorExtraData.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateProcessorExtraData, attributeName, newValue)
            assert getattr(self.failedUpdateProcessorExtraData, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessorExtraData, attributeName, badValue)
            assert getattr(self.failedUpdateProcessorExtraData, attributeName) == newValue

            self.failedUpdateProcessorExtraData.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessorExtraData, attributeName, newValue)
            self.failedUpdateProcessorExtraData.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessorExtraData.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateProcessorExtraData, attributeName)
            setattr(self.failedUpdateProcessorExtraData, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessorExtraData, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessorExtraData.check_attributes_conformity() == False
            assert self.failedUpdateProcessorExtraData.isConform == False
            assert str(self.failedUpdateProcessorExtraData) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessorExtraData, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessorExtraData, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessorExtraData.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessorExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorExtraData.targetId == 55
        assert self.failedUpdateProcessorExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorExtraData.targetClassName == source.className
        assert self.failedUpdateProcessorExtraData.targetClassId == 12
        assert self.failedUpdateProcessorExtraData.targetClassCode == 0x120
        assert self.failedUpdateProcessorExtraData.targetComponentName == source.componentName
        assert self.failedUpdateProcessorExtraData.targetComponentType == source.componentType
        assert self.failedUpdateProcessorExtraData.targetSystemId == source.systemId
        assert self.failedUpdateProcessorExtraData.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorExtraData.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorExtraData.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessorExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorExtraData.set_target_from_instance(source) == False

        self.failedUpdateProcessorExtraData.lock()
        assert self.failedUpdateProcessorExtraData.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessorExtraData.set_target_from_component(source) == True
        assert self.failedUpdateProcessorExtraData.targetId == 55
        assert self.failedUpdateProcessorExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorExtraData.targetClassName == source.className
        assert self.failedUpdateProcessorExtraData.targetClassId == 12
        assert self.failedUpdateProcessorExtraData.targetClassCode == 0x120
        assert self.failedUpdateProcessorExtraData.targetComponentName == source.componentName
        assert self.failedUpdateProcessorExtraData.targetComponentType == source.componentType
        assert self.failedUpdateProcessorExtraData.targetSystemId == source.systemId
        assert self.failedUpdateProcessorExtraData.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorExtraData.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorExtraData.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessorExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorExtraData.set_target_from_component(source) == False

        self.failedUpdateProcessorExtraData.lock()
        assert self.failedUpdateProcessorExtraData.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessorExtraData.update({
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
        assert self.failedUpdateProcessorExtraData.metadataField == "tags"
        assert self.failedUpdateProcessorExtraData.modifiedKeys == ["tags"]
        assert self.failedUpdateProcessorExtraData.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessorExtraData.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessorExtraData.targetComponentName == "new component"
        assert self.failedUpdateProcessorExtraData.targetComponentType == "soundCard"
        assert self.failedUpdateProcessorExtraData.targetSystemId == 8
        assert self.failedUpdateProcessorExtraData.targetId == 43
        assert self.failedUpdateProcessorExtraData.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessorExtraData.targetClassName == "NewTarget"
        assert self.failedUpdateProcessorExtraData.targetClassId == 11
        assert self.failedUpdateProcessorExtraData.targetClassCode == 257
        assert self.failedUpdateProcessorExtraData.description == "updated"

        assert self.failedUpdateProcessorExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessorExtraData.update("not_a_dict") == False
        assert self.failedUpdateProcessorExtraData.update({"readOnly": True}) == True
        assert self.failedUpdateProcessorExtraData.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessorExtraData.to_dict()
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
        assert data["checksum"] == self.failedUpdateProcessorExtraData.checksum
        assert "checksum" not in self.failedUpdateProcessorExtraData.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessorExtraData(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessorExtraData.to_dict()) == True
        assert target == self.failedUpdateProcessorExtraData

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessorExtraData.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessorExtraData.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessorExtraData)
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
        assert self.failedUpdateProcessorExtraData.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessorExtraData.uuid == "restored-uuid"
        assert self.failedUpdateProcessorExtraData.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessorExtraData.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessorExtraData.checksum
        assert self.failedUpdateProcessorExtraData.restore_identity({}) == False
        assert self.failedUpdateProcessorExtraData.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessorExtraData.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessorExtraData.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessorExtraData.clone()
            assert clone.uuid != self.failedUpdateProcessorExtraData.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessorExtraData.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessorExtraData = self.build_failedUpdateProcessorExtraData(readOnly=True)
        assert lockedFailedUpdateProcessorExtraData.unlock() == True
        assert lockedFailedUpdateProcessorExtraData.instanceVersion == 2
        assert lockedFailedUpdateProcessorExtraData.unlock() == False
        assert lockedFailedUpdateProcessorExtraData.instanceVersion == 2
