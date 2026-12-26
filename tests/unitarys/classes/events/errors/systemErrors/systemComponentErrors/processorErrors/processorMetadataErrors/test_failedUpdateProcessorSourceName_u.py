"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorSourceName import *

class Test_failedUpdateProcessorSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorSourceName

            attribute:
                failedUpdateProcessorSourceName: class to test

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

    def build_failedUpdateProcessorSourceName(self, readOnly: bool = False):
        return FailedUpdateProcessorSourceName(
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
            eventType="failedUpdateProcessorSourceName",
            event="failed update processor source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorSourceName",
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
            self.failedUpdateProcessorSourceName = self.build_failedUpdateProcessorSourceName()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessorSourceName, FailedUpdateProcessorSourceName)
        assert isinstance(self.failedUpdateProcessorSourceName, ProcessorMetadataError)
        assert isinstance(self.failedUpdateProcessorSourceName, ProcessorError)
        assert isinstance(self.failedUpdateProcessorSourceName, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessorSourceName, FailedUpdateSystemComponentSourceName)
        assert isinstance(self.failedUpdateProcessorSourceName, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateProcessorSourceName, SystemComponentError)
        assert isinstance(self.failedUpdateProcessorSourceName, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessorSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateProcessorSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateProcessorSourceName, ClassError)
        assert isinstance(self.failedUpdateProcessorSourceName, ClassEvent)
        assert isinstance(self.failedUpdateProcessorSourceName, Error)
        assert isinstance(self.failedUpdateProcessorSourceName, Event)
        assert isinstance(self.failedUpdateProcessorSourceName, MainClass)
        assert isinstance(self.failedUpdateProcessorSourceName, Exception)

        assert self.failedUpdateProcessorSourceName.id == 1
        assert self.failedUpdateProcessorSourceName.metadataField == "description"
        assert self.failedUpdateProcessorSourceName.modifiedKeys == ["description"]
        assert self.failedUpdateProcessorSourceName.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessorSourceName.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessorSourceName.targetComponentName == "test component"
        assert self.failedUpdateProcessorSourceName.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessorSourceName.targetSystemId == 7
        assert self.failedUpdateProcessorSourceName.targetId == 42
        assert self.failedUpdateProcessorSourceName.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessorSourceName.targetClassName == "TestTarget"
        assert self.failedUpdateProcessorSourceName.targetClassId == 10
        assert self.failedUpdateProcessorSourceName.targetClassCode == 256
        assert self.failedUpdateProcessorSourceName.eventType == "failedUpdateProcessorSourceName"
        assert self.failedUpdateProcessorSourceName.event == "failed update processor source name"
        assert self.failedUpdateProcessorSourceName.classType == "FailedUpdateProcessorSourceName"
        assert self.failedUpdateProcessorSourceName.className == "FailedUpdateProcessorSourceName"
        assert self.failedUpdateProcessorSourceName.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessorSourceName = FailedUpdateProcessorSourceName()
        assert defaultFailedUpdateProcessorSourceName.id == 0
        assert defaultFailedUpdateProcessorSourceName.readOnly == True
        assert defaultFailedUpdateProcessorSourceName.metadataField == "sourceName"
        assert defaultFailedUpdateProcessorSourceName.modifiedKeys == ["sourceName"]
        assert defaultFailedUpdateProcessorSourceName.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessorSourceName.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessorSourceName.targetComponentName == ""
        assert defaultFailedUpdateProcessorSourceName.targetComponentType == ""
        assert defaultFailedUpdateProcessorSourceName.targetSystemId == 0
        assert defaultFailedUpdateProcessorSourceName.targetId == 0
        assert defaultFailedUpdateProcessorSourceName.targetClassUuid == ""
        assert defaultFailedUpdateProcessorSourceName.targetClassName == ""
        assert defaultFailedUpdateProcessorSourceName.targetClassId == 0
        assert defaultFailedUpdateProcessorSourceName.targetClassCode == 0
        assert defaultFailedUpdateProcessorSourceName.eventType == "processorMetadataError"
        assert defaultFailedUpdateProcessorSourceName.event == "failed update processor source name"
        assert defaultFailedUpdateProcessorSourceName.eventCode == 500
        assert defaultFailedUpdateProcessorSourceName.eventLevel == 2
        assert defaultFailedUpdateProcessorSourceName.classType == "FailedUpdateProcessorSourceName"
        assert defaultFailedUpdateProcessorSourceName.className == "FailedUpdateProcessorSourceName"
        assert defaultFailedUpdateProcessorSourceName.isConform == True

        with self.assertRaises(FailedUpdateProcessorSourceName):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ProcessorMetadataError):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessorSourceName
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessorSourceName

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
                FailedUpdateProcessorSourceName(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessorSourceName.to_dict()
        createdFailedUpdateProcessorSourceName = FailedUpdateProcessorSourceName.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessorSourceName, FailedUpdateProcessorSourceName)
        assert createdFailedUpdateProcessorSourceName == self.failedUpdateProcessorSourceName
        assert createdFailedUpdateProcessorSourceName.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessorSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorSourceName.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessorSourceName = FailedUpdateProcessorSourceName.__init_from_json__(self.failedUpdateProcessorSourceName.to_json())
        assert isinstance(createdFailedUpdateProcessorSourceName, FailedUpdateProcessorSourceName)
        assert createdFailedUpdateProcessorSourceName == self.failedUpdateProcessorSourceName

        with self.assertRaises(TypeError):
            FailedUpdateProcessorSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorSourceName.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessorSourceName = FailedUpdateProcessorSourceName.__init_from_bytes__(self.failedUpdateProcessorSourceName.to_bytes())
        assert isinstance(createdFailedUpdateProcessorSourceName, FailedUpdateProcessorSourceName)
        assert createdFailedUpdateProcessorSourceName == self.failedUpdateProcessorSourceName

        with self.assertRaises(TypeError):
            FailedUpdateProcessorSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorSourceName.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateProcessorSourceName, attributeName, newValue)
            assert getattr(self.failedUpdateProcessorSourceName, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessorSourceName, attributeName, badValue)
            assert getattr(self.failedUpdateProcessorSourceName, attributeName) == newValue

            self.failedUpdateProcessorSourceName.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessorSourceName, attributeName, newValue)
            self.failedUpdateProcessorSourceName.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessorSourceName.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateProcessorSourceName, attributeName)
            setattr(self.failedUpdateProcessorSourceName, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessorSourceName, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessorSourceName.check_attributes_conformity() == False
            assert self.failedUpdateProcessorSourceName.isConform == False
            assert str(self.failedUpdateProcessorSourceName) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessorSourceName, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessorSourceName, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessorSourceName.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessorSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorSourceName.targetId == 55
        assert self.failedUpdateProcessorSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorSourceName.targetClassName == source.className
        assert self.failedUpdateProcessorSourceName.targetClassId == 12
        assert self.failedUpdateProcessorSourceName.targetClassCode == 0x120
        assert self.failedUpdateProcessorSourceName.targetComponentName == source.componentName
        assert self.failedUpdateProcessorSourceName.targetComponentType == source.componentType
        assert self.failedUpdateProcessorSourceName.targetSystemId == source.systemId
        assert self.failedUpdateProcessorSourceName.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorSourceName.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorSourceName.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessorSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorSourceName.set_target_from_instance(source) == False

        self.failedUpdateProcessorSourceName.lock()
        assert self.failedUpdateProcessorSourceName.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessorSourceName.set_target_from_component(source) == True
        assert self.failedUpdateProcessorSourceName.targetId == 55
        assert self.failedUpdateProcessorSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorSourceName.targetClassName == source.className
        assert self.failedUpdateProcessorSourceName.targetClassId == 12
        assert self.failedUpdateProcessorSourceName.targetClassCode == 0x120
        assert self.failedUpdateProcessorSourceName.targetComponentName == source.componentName
        assert self.failedUpdateProcessorSourceName.targetComponentType == source.componentType
        assert self.failedUpdateProcessorSourceName.targetSystemId == source.systemId
        assert self.failedUpdateProcessorSourceName.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorSourceName.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorSourceName.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessorSourceName.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorSourceName.set_target_from_component(source) == False

        self.failedUpdateProcessorSourceName.lock()
        assert self.failedUpdateProcessorSourceName.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessorSourceName.update({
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
        assert self.failedUpdateProcessorSourceName.metadataField == "tags"
        assert self.failedUpdateProcessorSourceName.modifiedKeys == ["tags"]
        assert self.failedUpdateProcessorSourceName.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessorSourceName.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessorSourceName.targetComponentName == "new component"
        assert self.failedUpdateProcessorSourceName.targetComponentType == "soundCard"
        assert self.failedUpdateProcessorSourceName.targetSystemId == 8
        assert self.failedUpdateProcessorSourceName.targetId == 43
        assert self.failedUpdateProcessorSourceName.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessorSourceName.targetClassName == "NewTarget"
        assert self.failedUpdateProcessorSourceName.targetClassId == 11
        assert self.failedUpdateProcessorSourceName.targetClassCode == 257
        assert self.failedUpdateProcessorSourceName.description == "updated"

        assert self.failedUpdateProcessorSourceName.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessorSourceName.update("not_a_dict") == False
        assert self.failedUpdateProcessorSourceName.update({"readOnly": True}) == True
        assert self.failedUpdateProcessorSourceName.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessorSourceName.to_dict()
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
        assert data["checksum"] == self.failedUpdateProcessorSourceName.checksum
        assert "checksum" not in self.failedUpdateProcessorSourceName.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessorSourceName(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessorSourceName.to_dict()) == True
        assert target == self.failedUpdateProcessorSourceName

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessorSourceName.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessorSourceName.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessorSourceName)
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
        assert self.failedUpdateProcessorSourceName.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessorSourceName.uuid == "restored-uuid"
        assert self.failedUpdateProcessorSourceName.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessorSourceName.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessorSourceName.checksum
        assert self.failedUpdateProcessorSourceName.restore_identity({}) == False
        assert self.failedUpdateProcessorSourceName.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessorSourceName.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessorSourceName.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessorSourceName.clone()
            assert clone.uuid != self.failedUpdateProcessorSourceName.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessorSourceName.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessorSourceName = self.build_failedUpdateProcessorSourceName(readOnly=True)
        assert lockedFailedUpdateProcessorSourceName.unlock() == True
        assert lockedFailedUpdateProcessorSourceName.instanceVersion == 2
        assert lockedFailedUpdateProcessorSourceName.unlock() == False
        assert lockedFailedUpdateProcessorSourceName.instanceVersion == 2
