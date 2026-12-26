"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedUpdateProcessorTags import *

class Test_failedUpdateProcessorTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorTags

            attribute:
                failedUpdateProcessorTags: class to test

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

    def build_failedUpdateProcessorTags(self, readOnly: bool = False):
        return FailedUpdateProcessorTags(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="failedUpdateProcessorTags",
            event="failed update processor tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorTags",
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
            self.failedUpdateProcessorTags = self.build_failedUpdateProcessorTags()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessorTags, FailedUpdateProcessorTags)
        assert isinstance(self.failedUpdateProcessorTags, ProcessorTagsError)
        assert isinstance(self.failedUpdateProcessorTags, ProcessorError)
        assert isinstance(self.failedUpdateProcessorTags, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessorTags, FailedUpdateSystemComponentTags)
        assert isinstance(self.failedUpdateProcessorTags, SystemComponentTagsError)
        assert isinstance(self.failedUpdateProcessorTags, SystemComponentError)
        assert isinstance(self.failedUpdateProcessorTags, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessorTags, ClassTagsError)
        assert isinstance(self.failedUpdateProcessorTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateProcessorTags, ClassError)
        assert isinstance(self.failedUpdateProcessorTags, ClassEvent)
        assert isinstance(self.failedUpdateProcessorTags, Error)
        assert isinstance(self.failedUpdateProcessorTags, Event)
        assert isinstance(self.failedUpdateProcessorTags, MainClass)
        assert isinstance(self.failedUpdateProcessorTags, Exception)

        assert self.failedUpdateProcessorTags.id == 1
        assert self.failedUpdateProcessorTags.targetTag == "office"
        assert self.failedUpdateProcessorTags.tagAction == "added"
        assert self.failedUpdateProcessorTags.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessorTags.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessorTags.targetComponentName == "test component"
        assert self.failedUpdateProcessorTags.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessorTags.targetSystemId == 7
        assert self.failedUpdateProcessorTags.targetId == 42
        assert self.failedUpdateProcessorTags.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessorTags.targetClassName == "TestTarget"
        assert self.failedUpdateProcessorTags.targetClassId == 10
        assert self.failedUpdateProcessorTags.targetClassCode == 256
        assert self.failedUpdateProcessorTags.eventType == "failedUpdateProcessorTags"
        assert self.failedUpdateProcessorTags.event == "failed update processor tags"
        assert self.failedUpdateProcessorTags.classType == "FailedUpdateProcessorTags"
        assert self.failedUpdateProcessorTags.className == "FailedUpdateProcessorTags"
        assert self.failedUpdateProcessorTags.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessorTags = FailedUpdateProcessorTags()
        assert defaultFailedUpdateProcessorTags.id == 0
        assert defaultFailedUpdateProcessorTags.readOnly == True
        assert defaultFailedUpdateProcessorTags.targetTag == ""
        assert defaultFailedUpdateProcessorTags.tagAction == "update"
        assert defaultFailedUpdateProcessorTags.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessorTags.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessorTags.targetComponentName == ""
        assert defaultFailedUpdateProcessorTags.targetComponentType == ""
        assert defaultFailedUpdateProcessorTags.targetSystemId == 0
        assert defaultFailedUpdateProcessorTags.targetId == 0
        assert defaultFailedUpdateProcessorTags.targetClassUuid == ""
        assert defaultFailedUpdateProcessorTags.targetClassName == ""
        assert defaultFailedUpdateProcessorTags.targetClassId == 0
        assert defaultFailedUpdateProcessorTags.targetClassCode == 0
        assert defaultFailedUpdateProcessorTags.eventType == "processorTagsError"
        assert defaultFailedUpdateProcessorTags.event == "failed update processor tags"
        assert defaultFailedUpdateProcessorTags.eventCode == 500
        assert defaultFailedUpdateProcessorTags.eventLevel == 2
        assert defaultFailedUpdateProcessorTags.classType == "FailedUpdateProcessorTags"
        assert defaultFailedUpdateProcessorTags.className == "FailedUpdateProcessorTags"
        assert defaultFailedUpdateProcessorTags.isConform == True

        with self.assertRaises(FailedUpdateProcessorTags):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ProcessorTagsError):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ClassTagsError):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessorTags
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessorTags

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
                FailedUpdateProcessorTags(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessorTags.to_dict()
        createdFailedUpdateProcessorTags = FailedUpdateProcessorTags.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessorTags, FailedUpdateProcessorTags)
        assert createdFailedUpdateProcessorTags == self.failedUpdateProcessorTags
        assert createdFailedUpdateProcessorTags.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessorTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorTags.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessorTags = FailedUpdateProcessorTags.__init_from_json__(self.failedUpdateProcessorTags.to_json())
        assert isinstance(createdFailedUpdateProcessorTags, FailedUpdateProcessorTags)
        assert createdFailedUpdateProcessorTags == self.failedUpdateProcessorTags

        with self.assertRaises(TypeError):
            FailedUpdateProcessorTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorTags.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessorTags = FailedUpdateProcessorTags.__init_from_bytes__(self.failedUpdateProcessorTags.to_bytes())
        assert isinstance(createdFailedUpdateProcessorTags, FailedUpdateProcessorTags)
        assert createdFailedUpdateProcessorTags == self.failedUpdateProcessorTags

        with self.assertRaises(TypeError):
            FailedUpdateProcessorTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorTags.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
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
            setattr(self.failedUpdateProcessorTags, attributeName, newValue)
            assert getattr(self.failedUpdateProcessorTags, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessorTags, attributeName, badValue)
            assert getattr(self.failedUpdateProcessorTags, attributeName) == newValue

            self.failedUpdateProcessorTags.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessorTags, attributeName, newValue)
            self.failedUpdateProcessorTags.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessorTags.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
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
            value = getattr(self.failedUpdateProcessorTags, attributeName)
            setattr(self.failedUpdateProcessorTags, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessorTags, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessorTags.check_attributes_conformity() == False
            assert self.failedUpdateProcessorTags.isConform == False
            assert str(self.failedUpdateProcessorTags) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessorTags, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessorTags, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessorTags.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessorTags.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorTags.targetId == 55
        assert self.failedUpdateProcessorTags.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorTags.targetClassName == source.className
        assert self.failedUpdateProcessorTags.targetClassId == 12
        assert self.failedUpdateProcessorTags.targetClassCode == 0x120
        assert self.failedUpdateProcessorTags.targetComponentName == source.componentName
        assert self.failedUpdateProcessorTags.targetComponentType == source.componentType
        assert self.failedUpdateProcessorTags.targetSystemId == source.systemId
        assert self.failedUpdateProcessorTags.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorTags.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorTags.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessorTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorTags.set_target_from_instance(source) == False

        self.failedUpdateProcessorTags.lock()
        assert self.failedUpdateProcessorTags.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessorTags.set_target_from_component(source) == True
        assert self.failedUpdateProcessorTags.targetId == 55
        assert self.failedUpdateProcessorTags.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorTags.targetClassName == source.className
        assert self.failedUpdateProcessorTags.targetClassId == 12
        assert self.failedUpdateProcessorTags.targetClassCode == 0x120
        assert self.failedUpdateProcessorTags.targetComponentName == source.componentName
        assert self.failedUpdateProcessorTags.targetComponentType == source.componentType
        assert self.failedUpdateProcessorTags.targetSystemId == source.systemId
        assert self.failedUpdateProcessorTags.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorTags.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorTags.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessorTags.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorTags.set_target_from_component(source) == False

        self.failedUpdateProcessorTags.lock()
        assert self.failedUpdateProcessorTags.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessorTags.update({
            "targetTag": "home",
            "tagAction": "removed",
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
        assert self.failedUpdateProcessorTags.targetTag == "home"
        assert self.failedUpdateProcessorTags.tagAction == "removed"
        assert self.failedUpdateProcessorTags.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessorTags.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessorTags.targetComponentName == "new component"
        assert self.failedUpdateProcessorTags.targetComponentType == "soundCard"
        assert self.failedUpdateProcessorTags.targetSystemId == 8
        assert self.failedUpdateProcessorTags.targetId == 43
        assert self.failedUpdateProcessorTags.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessorTags.targetClassName == "NewTarget"
        assert self.failedUpdateProcessorTags.targetClassId == 11
        assert self.failedUpdateProcessorTags.targetClassCode == 257
        assert self.failedUpdateProcessorTags.description == "updated"

        assert self.failedUpdateProcessorTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessorTags.update("not_a_dict") == False
        assert self.failedUpdateProcessorTags.update({"readOnly": True}) == True
        assert self.failedUpdateProcessorTags.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessorTags.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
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
        assert data["checksum"] == self.failedUpdateProcessorTags.checksum
        assert "checksum" not in self.failedUpdateProcessorTags.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessorTags(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessorTags.to_dict()) == True
        assert target == self.failedUpdateProcessorTags

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessorTags.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessorTags.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessorTags)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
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
        assert self.failedUpdateProcessorTags.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessorTags.uuid == "restored-uuid"
        assert self.failedUpdateProcessorTags.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessorTags.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessorTags.checksum
        assert self.failedUpdateProcessorTags.restore_identity({}) == False
        assert self.failedUpdateProcessorTags.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessorTags.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessorTags.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessorTags.clone()
            assert clone.uuid != self.failedUpdateProcessorTags.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessorTags.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessorTags = self.build_failedUpdateProcessorTags(readOnly=True)
        assert lockedFailedUpdateProcessorTags.unlock() == True
        assert lockedFailedUpdateProcessorTags.instanceVersion == 2
        assert lockedFailedUpdateProcessorTags.unlock() == False
        assert lockedFailedUpdateProcessorTags.instanceVersion == 2
