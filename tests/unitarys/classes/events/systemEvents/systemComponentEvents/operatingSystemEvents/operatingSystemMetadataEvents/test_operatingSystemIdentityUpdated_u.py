"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemIdentityUpdated import *

class Test_operatingSystemIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemIdentityUpdated

            attribute:
                operatingSystemIdentityUpdated: class to test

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

    def build_operatingSystemIdentityUpdated(self, readOnly: bool = False):
        return OperatingSystemIdentityUpdated(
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
            eventType="operatingSystemIdentityUpdated",
            event="operating system identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemIdentityUpdated",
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
            self.operatingSystemIdentityUpdated = self.build_operatingSystemIdentityUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemIdentityUpdated, OperatingSystemIdentityUpdated)
        assert isinstance(self.operatingSystemIdentityUpdated, OperatingSystemMetadataEvent)
        assert isinstance(self.operatingSystemIdentityUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemIdentityUpdated, SystemComponentIdentityUpdated)
        assert isinstance(self.operatingSystemIdentityUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.operatingSystemIdentityUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.operatingSystemIdentityUpdated, ClassEvent)
        assert isinstance(self.operatingSystemIdentityUpdated, Event)
        assert isinstance(self.operatingSystemIdentityUpdated, MainClass)
        assert isinstance(self.operatingSystemIdentityUpdated, Exception)

        assert self.operatingSystemIdentityUpdated.id == 1
        assert self.operatingSystemIdentityUpdated.modifiedKeys == ["description"]
        assert self.operatingSystemIdentityUpdated.metadataField == "description"
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemIdentityUpdated.targetComponentName == "test component"
        assert self.operatingSystemIdentityUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemIdentityUpdated.targetSystemId == 7
        assert self.operatingSystemIdentityUpdated.targetId == 42
        assert self.operatingSystemIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemIdentityUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemIdentityUpdated.targetClassId == 10
        assert self.operatingSystemIdentityUpdated.targetClassCode == 256
        assert self.operatingSystemIdentityUpdated.eventType == "operatingSystemIdentityUpdated"
        assert self.operatingSystemIdentityUpdated.event == "operating system identity updated"
        assert self.operatingSystemIdentityUpdated.classType == "OperatingSystemIdentityUpdated"
        assert self.operatingSystemIdentityUpdated.className == "OperatingSystemIdentityUpdated"
        assert self.operatingSystemIdentityUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemIdentityUpdated = OperatingSystemIdentityUpdated()
        assert defaultOperatingSystemIdentityUpdated.id == 0
        assert defaultOperatingSystemIdentityUpdated.readOnly == True
        assert defaultOperatingSystemIdentityUpdated.modifiedKeys == []
        assert defaultOperatingSystemIdentityUpdated.metadataField == "identity"
        assert defaultOperatingSystemIdentityUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemIdentityUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemIdentityUpdated.targetComponentName == ""
        assert defaultOperatingSystemIdentityUpdated.targetComponentType == ""
        assert defaultOperatingSystemIdentityUpdated.targetSystemId == 0
        assert defaultOperatingSystemIdentityUpdated.targetId == 0
        assert defaultOperatingSystemIdentityUpdated.targetClassUuid == ""
        assert defaultOperatingSystemIdentityUpdated.targetClassName == ""
        assert defaultOperatingSystemIdentityUpdated.targetClassId == 0
        assert defaultOperatingSystemIdentityUpdated.targetClassCode == 0
        assert defaultOperatingSystemIdentityUpdated.eventType == "operatingSystemMetadataEvent"
        assert defaultOperatingSystemIdentityUpdated.event == "operating system identity updated"
        assert defaultOperatingSystemIdentityUpdated.eventCode == 0
        assert defaultOperatingSystemIdentityUpdated.eventLevel == 0
        assert defaultOperatingSystemIdentityUpdated.classType == "OperatingSystemIdentityUpdated"
        assert defaultOperatingSystemIdentityUpdated.className == "OperatingSystemIdentityUpdated"
        assert defaultOperatingSystemIdentityUpdated.isConform == True

        with self.assertRaises(OperatingSystemIdentityUpdated):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(OperatingSystemMetadataEvent):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemIdentityUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemIdentityUpdated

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
                OperatingSystemIdentityUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemIdentityUpdated.to_dict()
        createdOperatingSystemIdentityUpdated = OperatingSystemIdentityUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemIdentityUpdated, OperatingSystemIdentityUpdated)
        assert createdOperatingSystemIdentityUpdated == self.operatingSystemIdentityUpdated
        assert createdOperatingSystemIdentityUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemIdentityUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemIdentityUpdated = OperatingSystemIdentityUpdated.__init_from_json__(self.operatingSystemIdentityUpdated.to_json())
        assert isinstance(createdOperatingSystemIdentityUpdated, OperatingSystemIdentityUpdated)
        assert createdOperatingSystemIdentityUpdated == self.operatingSystemIdentityUpdated

        with self.assertRaises(TypeError):
            OperatingSystemIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemIdentityUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemIdentityUpdated = OperatingSystemIdentityUpdated.__init_from_bytes__(self.operatingSystemIdentityUpdated.to_bytes())
        assert isinstance(createdOperatingSystemIdentityUpdated, OperatingSystemIdentityUpdated)
        assert createdOperatingSystemIdentityUpdated == self.operatingSystemIdentityUpdated

        with self.assertRaises(TypeError):
            OperatingSystemIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemIdentityUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemIdentityUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemIdentityUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemIdentityUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemIdentityUpdated, attributeName) == newValue

            self.operatingSystemIdentityUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemIdentityUpdated, attributeName, newValue)
            self.operatingSystemIdentityUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemIdentityUpdated.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemIdentityUpdated, attributeName)
            setattr(self.operatingSystemIdentityUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemIdentityUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemIdentityUpdated.check_attributes_conformity() == False
            assert self.operatingSystemIdentityUpdated.isConform == False
            assert str(self.operatingSystemIdentityUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemIdentityUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemIdentityUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemIdentityUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemIdentityUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemIdentityUpdated.targetId == 55
        assert self.operatingSystemIdentityUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemIdentityUpdated.targetClassName == source.className
        assert self.operatingSystemIdentityUpdated.targetClassId == 12
        assert self.operatingSystemIdentityUpdated.targetClassCode == 0x120
        assert self.operatingSystemIdentityUpdated.targetComponentName == source.componentName
        assert self.operatingSystemIdentityUpdated.targetComponentType == source.componentType
        assert self.operatingSystemIdentityUpdated.targetSystemId == source.systemId
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemIdentityUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemIdentityUpdated.set_target_from_instance(source) == False

        self.operatingSystemIdentityUpdated.lock()
        assert self.operatingSystemIdentityUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemIdentityUpdated.set_target_from_component(source) == True
        assert self.operatingSystemIdentityUpdated.targetId == 55
        assert self.operatingSystemIdentityUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemIdentityUpdated.targetClassName == source.className
        assert self.operatingSystemIdentityUpdated.targetClassId == 12
        assert self.operatingSystemIdentityUpdated.targetClassCode == 0x120
        assert self.operatingSystemIdentityUpdated.targetComponentName == source.componentName
        assert self.operatingSystemIdentityUpdated.targetComponentType == source.componentType
        assert self.operatingSystemIdentityUpdated.targetSystemId == source.systemId
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemIdentityUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemIdentityUpdated.set_target_from_component(source) == False

        self.operatingSystemIdentityUpdated.lock()
        assert self.operatingSystemIdentityUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemIdentityUpdated.update({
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
        assert self.operatingSystemIdentityUpdated.modifiedKeys == ["tags"]
        assert self.operatingSystemIdentityUpdated.metadataField == "tags"
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemIdentityUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemIdentityUpdated.targetComponentName == "new component"
        assert self.operatingSystemIdentityUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemIdentityUpdated.targetSystemId == 8
        assert self.operatingSystemIdentityUpdated.targetId == 43
        assert self.operatingSystemIdentityUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemIdentityUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemIdentityUpdated.targetClassId == 11
        assert self.operatingSystemIdentityUpdated.targetClassCode == 257
        assert self.operatingSystemIdentityUpdated.description == "updated"

        assert self.operatingSystemIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemIdentityUpdated.update("not_a_dict") == False
        assert self.operatingSystemIdentityUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemIdentityUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemIdentityUpdated.to_dict()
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
        assert data["checksum"] == self.operatingSystemIdentityUpdated.checksum
        assert "checksum" not in self.operatingSystemIdentityUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemIdentityUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemIdentityUpdated.to_dict()) == True
        assert target == self.operatingSystemIdentityUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemIdentityUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemIdentityUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemIdentityUpdated)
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
        assert self.operatingSystemIdentityUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemIdentityUpdated.uuid == "restored-uuid"
        assert self.operatingSystemIdentityUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemIdentityUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemIdentityUpdated.checksum
        assert self.operatingSystemIdentityUpdated.restore_identity({}) == False
        assert self.operatingSystemIdentityUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemIdentityUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemIdentityUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemIdentityUpdated.clone()
            assert clone.uuid != self.operatingSystemIdentityUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemIdentityUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemIdentityUpdated = self.build_operatingSystemIdentityUpdated(readOnly=True)
        assert lockedOperatingSystemIdentityUpdated.unlock() == True
        assert lockedOperatingSystemIdentityUpdated.instanceVersion == 2
        assert lockedOperatingSystemIdentityUpdated.unlock() == False
        assert lockedOperatingSystemIdentityUpdated.instanceVersion == 2
