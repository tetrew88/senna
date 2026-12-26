"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemExtraDataUpdated import *

class Test_operatingSystemExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemExtraDataUpdated

            attribute:
                operatingSystemExtraDataUpdated: class to test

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

    def build_operatingSystemExtraDataUpdated(self, readOnly: bool = False):
        return OperatingSystemExtraDataUpdated(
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
            eventType="operatingSystemExtraDataUpdated",
            event="operating system extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemExtraDataUpdated",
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
            self.operatingSystemExtraDataUpdated = self.build_operatingSystemExtraDataUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemExtraDataUpdated, OperatingSystemExtraDataUpdated)
        assert isinstance(self.operatingSystemExtraDataUpdated, OperatingSystemMetadataEvent)
        assert isinstance(self.operatingSystemExtraDataUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert isinstance(self.operatingSystemExtraDataUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.operatingSystemExtraDataUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.operatingSystemExtraDataUpdated, ClassEvent)
        assert isinstance(self.operatingSystemExtraDataUpdated, Event)
        assert isinstance(self.operatingSystemExtraDataUpdated, MainClass)
        assert isinstance(self.operatingSystemExtraDataUpdated, Exception)

        assert self.operatingSystemExtraDataUpdated.id == 1
        assert self.operatingSystemExtraDataUpdated.modifiedKeys == ["description"]
        assert self.operatingSystemExtraDataUpdated.metadataField == "description"
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemExtraDataUpdated.targetComponentName == "test component"
        assert self.operatingSystemExtraDataUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemExtraDataUpdated.targetSystemId == 7
        assert self.operatingSystemExtraDataUpdated.targetId == 42
        assert self.operatingSystemExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemExtraDataUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemExtraDataUpdated.targetClassId == 10
        assert self.operatingSystemExtraDataUpdated.targetClassCode == 256
        assert self.operatingSystemExtraDataUpdated.eventType == "operatingSystemExtraDataUpdated"
        assert self.operatingSystemExtraDataUpdated.event == "operating system extra data updated"
        assert self.operatingSystemExtraDataUpdated.classType == "OperatingSystemExtraDataUpdated"
        assert self.operatingSystemExtraDataUpdated.className == "OperatingSystemExtraDataUpdated"
        assert self.operatingSystemExtraDataUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemExtraDataUpdated = OperatingSystemExtraDataUpdated()
        assert defaultOperatingSystemExtraDataUpdated.id == 0
        assert defaultOperatingSystemExtraDataUpdated.readOnly == True
        assert defaultOperatingSystemExtraDataUpdated.modifiedKeys == []
        assert defaultOperatingSystemExtraDataUpdated.metadataField == "extraData"
        assert defaultOperatingSystemExtraDataUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemExtraDataUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemExtraDataUpdated.targetComponentName == ""
        assert defaultOperatingSystemExtraDataUpdated.targetComponentType == ""
        assert defaultOperatingSystemExtraDataUpdated.targetSystemId == 0
        assert defaultOperatingSystemExtraDataUpdated.targetId == 0
        assert defaultOperatingSystemExtraDataUpdated.targetClassUuid == ""
        assert defaultOperatingSystemExtraDataUpdated.targetClassName == ""
        assert defaultOperatingSystemExtraDataUpdated.targetClassId == 0
        assert defaultOperatingSystemExtraDataUpdated.targetClassCode == 0
        assert defaultOperatingSystemExtraDataUpdated.eventType == "operatingSystemMetadataEvent"
        assert defaultOperatingSystemExtraDataUpdated.event == "operating system extra data updated"
        assert defaultOperatingSystemExtraDataUpdated.eventCode == 0
        assert defaultOperatingSystemExtraDataUpdated.eventLevel == 0
        assert defaultOperatingSystemExtraDataUpdated.classType == "OperatingSystemExtraDataUpdated"
        assert defaultOperatingSystemExtraDataUpdated.className == "OperatingSystemExtraDataUpdated"
        assert defaultOperatingSystemExtraDataUpdated.isConform == True

        with self.assertRaises(OperatingSystemExtraDataUpdated):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(OperatingSystemMetadataEvent):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemExtraDataUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemExtraDataUpdated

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
                OperatingSystemExtraDataUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemExtraDataUpdated.to_dict()
        createdOperatingSystemExtraDataUpdated = OperatingSystemExtraDataUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemExtraDataUpdated, OperatingSystemExtraDataUpdated)
        assert createdOperatingSystemExtraDataUpdated == self.operatingSystemExtraDataUpdated
        assert createdOperatingSystemExtraDataUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExtraDataUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemExtraDataUpdated = OperatingSystemExtraDataUpdated.__init_from_json__(self.operatingSystemExtraDataUpdated.to_json())
        assert isinstance(createdOperatingSystemExtraDataUpdated, OperatingSystemExtraDataUpdated)
        assert createdOperatingSystemExtraDataUpdated == self.operatingSystemExtraDataUpdated

        with self.assertRaises(TypeError):
            OperatingSystemExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExtraDataUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemExtraDataUpdated = OperatingSystemExtraDataUpdated.__init_from_bytes__(self.operatingSystemExtraDataUpdated.to_bytes())
        assert isinstance(createdOperatingSystemExtraDataUpdated, OperatingSystemExtraDataUpdated)
        assert createdOperatingSystemExtraDataUpdated == self.operatingSystemExtraDataUpdated

        with self.assertRaises(TypeError):
            OperatingSystemExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExtraDataUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemExtraDataUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemExtraDataUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemExtraDataUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemExtraDataUpdated, attributeName) == newValue

            self.operatingSystemExtraDataUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemExtraDataUpdated, attributeName, newValue)
            self.operatingSystemExtraDataUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemExtraDataUpdated.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemExtraDataUpdated, attributeName)
            setattr(self.operatingSystemExtraDataUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemExtraDataUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemExtraDataUpdated.check_attributes_conformity() == False
            assert self.operatingSystemExtraDataUpdated.isConform == False
            assert str(self.operatingSystemExtraDataUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemExtraDataUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemExtraDataUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemExtraDataUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemExtraDataUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemExtraDataUpdated.targetId == 55
        assert self.operatingSystemExtraDataUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemExtraDataUpdated.targetClassName == source.className
        assert self.operatingSystemExtraDataUpdated.targetClassId == 12
        assert self.operatingSystemExtraDataUpdated.targetClassCode == 0x120
        assert self.operatingSystemExtraDataUpdated.targetComponentName == source.componentName
        assert self.operatingSystemExtraDataUpdated.targetComponentType == source.componentType
        assert self.operatingSystemExtraDataUpdated.targetSystemId == source.systemId
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemExtraDataUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemExtraDataUpdated.set_target_from_instance(source) == False

        self.operatingSystemExtraDataUpdated.lock()
        assert self.operatingSystemExtraDataUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemExtraDataUpdated.set_target_from_component(source) == True
        assert self.operatingSystemExtraDataUpdated.targetId == 55
        assert self.operatingSystemExtraDataUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemExtraDataUpdated.targetClassName == source.className
        assert self.operatingSystemExtraDataUpdated.targetClassId == 12
        assert self.operatingSystemExtraDataUpdated.targetClassCode == 0x120
        assert self.operatingSystemExtraDataUpdated.targetComponentName == source.componentName
        assert self.operatingSystemExtraDataUpdated.targetComponentType == source.componentType
        assert self.operatingSystemExtraDataUpdated.targetSystemId == source.systemId
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemExtraDataUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemExtraDataUpdated.set_target_from_component(source) == False

        self.operatingSystemExtraDataUpdated.lock()
        assert self.operatingSystemExtraDataUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemExtraDataUpdated.update({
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
        assert self.operatingSystemExtraDataUpdated.modifiedKeys == ["tags"]
        assert self.operatingSystemExtraDataUpdated.metadataField == "tags"
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemExtraDataUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemExtraDataUpdated.targetComponentName == "new component"
        assert self.operatingSystemExtraDataUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemExtraDataUpdated.targetSystemId == 8
        assert self.operatingSystemExtraDataUpdated.targetId == 43
        assert self.operatingSystemExtraDataUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemExtraDataUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemExtraDataUpdated.targetClassId == 11
        assert self.operatingSystemExtraDataUpdated.targetClassCode == 257
        assert self.operatingSystemExtraDataUpdated.description == "updated"

        assert self.operatingSystemExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemExtraDataUpdated.update("not_a_dict") == False
        assert self.operatingSystemExtraDataUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemExtraDataUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemExtraDataUpdated.to_dict()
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
        assert data["checksum"] == self.operatingSystemExtraDataUpdated.checksum
        assert "checksum" not in self.operatingSystemExtraDataUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemExtraDataUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemExtraDataUpdated.to_dict()) == True
        assert target == self.operatingSystemExtraDataUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemExtraDataUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemExtraDataUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemExtraDataUpdated)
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
        assert self.operatingSystemExtraDataUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemExtraDataUpdated.uuid == "restored-uuid"
        assert self.operatingSystemExtraDataUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemExtraDataUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemExtraDataUpdated.checksum
        assert self.operatingSystemExtraDataUpdated.restore_identity({}) == False
        assert self.operatingSystemExtraDataUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemExtraDataUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemExtraDataUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemExtraDataUpdated.clone()
            assert clone.uuid != self.operatingSystemExtraDataUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemExtraDataUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemExtraDataUpdated = self.build_operatingSystemExtraDataUpdated(readOnly=True)
        assert lockedOperatingSystemExtraDataUpdated.unlock() == True
        assert lockedOperatingSystemExtraDataUpdated.instanceVersion == 2
        assert lockedOperatingSystemExtraDataUpdated.unlock() == False
        assert lockedOperatingSystemExtraDataUpdated.instanceVersion == 2
