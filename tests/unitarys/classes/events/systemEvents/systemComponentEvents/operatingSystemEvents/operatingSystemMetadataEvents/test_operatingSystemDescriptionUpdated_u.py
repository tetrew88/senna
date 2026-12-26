"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemDescriptionUpdated import *

class Test_operatingSystemDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemDescriptionUpdated

            attribute:
                operatingSystemDescriptionUpdated: class to test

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

    def build_operatingSystemDescriptionUpdated(self, readOnly: bool = False):
        return OperatingSystemDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemDescriptionUpdated",
            event="operating system description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDescriptionUpdated",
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
            self.operatingSystemDescriptionUpdated = self.build_operatingSystemDescriptionUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemDescriptionUpdated, OperatingSystemDescriptionUpdated)
        assert isinstance(self.operatingSystemDescriptionUpdated, OperatingSystemMetadataEvent)
        assert isinstance(self.operatingSystemDescriptionUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert isinstance(self.operatingSystemDescriptionUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.operatingSystemDescriptionUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.operatingSystemDescriptionUpdated, ClassEvent)
        assert isinstance(self.operatingSystemDescriptionUpdated, Event)
        assert isinstance(self.operatingSystemDescriptionUpdated, MainClass)
        assert isinstance(self.operatingSystemDescriptionUpdated, Exception)

        assert self.operatingSystemDescriptionUpdated.id == 1
        assert self.operatingSystemDescriptionUpdated.modifiedKeys == ["description"]
        assert self.operatingSystemDescriptionUpdated.metadataField == "description"
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemDescriptionUpdated.targetComponentName == "test component"
        assert self.operatingSystemDescriptionUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemDescriptionUpdated.targetSystemId == 7
        assert self.operatingSystemDescriptionUpdated.targetId == 42
        assert self.operatingSystemDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemDescriptionUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemDescriptionUpdated.targetClassId == 10
        assert self.operatingSystemDescriptionUpdated.targetClassCode == 256
        assert self.operatingSystemDescriptionUpdated.eventType == "operatingSystemDescriptionUpdated"
        assert self.operatingSystemDescriptionUpdated.event == "operating system description updated"
        assert self.operatingSystemDescriptionUpdated.classType == "OperatingSystemDescriptionUpdated"
        assert self.operatingSystemDescriptionUpdated.className == "OperatingSystemDescriptionUpdated"
        assert self.operatingSystemDescriptionUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemDescriptionUpdated = OperatingSystemDescriptionUpdated()
        assert defaultOperatingSystemDescriptionUpdated.id == 0
        assert defaultOperatingSystemDescriptionUpdated.readOnly == True
        assert defaultOperatingSystemDescriptionUpdated.modifiedKeys == []
        assert defaultOperatingSystemDescriptionUpdated.metadataField == "description"
        assert defaultOperatingSystemDescriptionUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemDescriptionUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemDescriptionUpdated.targetComponentName == ""
        assert defaultOperatingSystemDescriptionUpdated.targetComponentType == ""
        assert defaultOperatingSystemDescriptionUpdated.targetSystemId == 0
        assert defaultOperatingSystemDescriptionUpdated.targetId == 0
        assert defaultOperatingSystemDescriptionUpdated.targetClassUuid == ""
        assert defaultOperatingSystemDescriptionUpdated.targetClassName == ""
        assert defaultOperatingSystemDescriptionUpdated.targetClassId == 0
        assert defaultOperatingSystemDescriptionUpdated.targetClassCode == 0
        assert defaultOperatingSystemDescriptionUpdated.eventType == "operatingSystemMetadataEvent"
        assert defaultOperatingSystemDescriptionUpdated.event == "operating system description updated"
        assert defaultOperatingSystemDescriptionUpdated.eventCode == 0
        assert defaultOperatingSystemDescriptionUpdated.eventLevel == 0
        assert defaultOperatingSystemDescriptionUpdated.classType == "OperatingSystemDescriptionUpdated"
        assert defaultOperatingSystemDescriptionUpdated.className == "OperatingSystemDescriptionUpdated"
        assert defaultOperatingSystemDescriptionUpdated.isConform == True

        with self.assertRaises(OperatingSystemDescriptionUpdated):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(OperatingSystemMetadataEvent):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemDescriptionUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemDescriptionUpdated

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                OperatingSystemDescriptionUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemDescriptionUpdated.to_dict()
        createdOperatingSystemDescriptionUpdated = OperatingSystemDescriptionUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemDescriptionUpdated, OperatingSystemDescriptionUpdated)
        assert createdOperatingSystemDescriptionUpdated == self.operatingSystemDescriptionUpdated
        assert createdOperatingSystemDescriptionUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDescriptionUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemDescriptionUpdated = OperatingSystemDescriptionUpdated.__init_from_json__(self.operatingSystemDescriptionUpdated.to_json())
        assert isinstance(createdOperatingSystemDescriptionUpdated, OperatingSystemDescriptionUpdated)
        assert createdOperatingSystemDescriptionUpdated == self.operatingSystemDescriptionUpdated

        with self.assertRaises(TypeError):
            OperatingSystemDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDescriptionUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemDescriptionUpdated = OperatingSystemDescriptionUpdated.__init_from_bytes__(self.operatingSystemDescriptionUpdated.to_bytes())
        assert isinstance(createdOperatingSystemDescriptionUpdated, OperatingSystemDescriptionUpdated)
        assert createdOperatingSystemDescriptionUpdated == self.operatingSystemDescriptionUpdated

        with self.assertRaises(TypeError):
            OperatingSystemDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDescriptionUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemDescriptionUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemDescriptionUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemDescriptionUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemDescriptionUpdated, attributeName) == newValue

            self.operatingSystemDescriptionUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemDescriptionUpdated, attributeName, newValue)
            self.operatingSystemDescriptionUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemDescriptionUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemDescriptionUpdated, attributeName)
            setattr(self.operatingSystemDescriptionUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemDescriptionUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemDescriptionUpdated.check_attributes_conformity() == False
            assert self.operatingSystemDescriptionUpdated.isConform == False
            assert str(self.operatingSystemDescriptionUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemDescriptionUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemDescriptionUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemDescriptionUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemDescriptionUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemDescriptionUpdated.targetId == 55
        assert self.operatingSystemDescriptionUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemDescriptionUpdated.targetClassName == source.className
        assert self.operatingSystemDescriptionUpdated.targetClassId == 12
        assert self.operatingSystemDescriptionUpdated.targetClassCode == 0x120
        assert self.operatingSystemDescriptionUpdated.targetComponentName == source.componentName
        assert self.operatingSystemDescriptionUpdated.targetComponentType == source.componentType
        assert self.operatingSystemDescriptionUpdated.targetSystemId == source.systemId
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDescriptionUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDescriptionUpdated.set_target_from_instance(source) == False

        self.operatingSystemDescriptionUpdated.lock()
        assert self.operatingSystemDescriptionUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemDescriptionUpdated.set_target_from_component(source) == True
        assert self.operatingSystemDescriptionUpdated.targetId == 55
        assert self.operatingSystemDescriptionUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemDescriptionUpdated.targetClassName == source.className
        assert self.operatingSystemDescriptionUpdated.targetClassId == 12
        assert self.operatingSystemDescriptionUpdated.targetClassCode == 0x120
        assert self.operatingSystemDescriptionUpdated.targetComponentName == source.componentName
        assert self.operatingSystemDescriptionUpdated.targetComponentType == source.componentType
        assert self.operatingSystemDescriptionUpdated.targetSystemId == source.systemId
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDescriptionUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDescriptionUpdated.set_target_from_component(source) == False

        self.operatingSystemDescriptionUpdated.lock()
        assert self.operatingSystemDescriptionUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemDescriptionUpdated.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.operatingSystemDescriptionUpdated.modifiedKeys == ["tags"]
        assert self.operatingSystemDescriptionUpdated.metadataField == "tags"
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemDescriptionUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemDescriptionUpdated.targetComponentName == "new component"
        assert self.operatingSystemDescriptionUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemDescriptionUpdated.targetSystemId == 8
        assert self.operatingSystemDescriptionUpdated.targetId == 43
        assert self.operatingSystemDescriptionUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemDescriptionUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemDescriptionUpdated.targetClassId == 11
        assert self.operatingSystemDescriptionUpdated.targetClassCode == 257
        assert self.operatingSystemDescriptionUpdated.description == "updated"

        assert self.operatingSystemDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemDescriptionUpdated.update("not_a_dict") == False
        assert self.operatingSystemDescriptionUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemDescriptionUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemDescriptionUpdated.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemDescriptionUpdated.checksum
        assert "checksum" not in self.operatingSystemDescriptionUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemDescriptionUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemDescriptionUpdated.to_dict()) == True
        assert target == self.operatingSystemDescriptionUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemDescriptionUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemDescriptionUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemDescriptionUpdated)
        assert "metadataField: description" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.operatingSystemDescriptionUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemDescriptionUpdated.uuid == "restored-uuid"
        assert self.operatingSystemDescriptionUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemDescriptionUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemDescriptionUpdated.checksum
        assert self.operatingSystemDescriptionUpdated.restore_identity({}) == False
        assert self.operatingSystemDescriptionUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemDescriptionUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemDescriptionUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemDescriptionUpdated.clone()
            assert clone.uuid != self.operatingSystemDescriptionUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemDescriptionUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemDescriptionUpdated = self.build_operatingSystemDescriptionUpdated(readOnly=True)
        assert lockedOperatingSystemDescriptionUpdated.unlock() == True
        assert lockedOperatingSystemDescriptionUpdated.instanceVersion == 2
        assert lockedOperatingSystemDescriptionUpdated.unlock() == False
        assert lockedOperatingSystemDescriptionUpdated.instanceVersion == 2
