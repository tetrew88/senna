"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemDeserialized import *

class Test_operatingSystemDeserialized_u(unittest.TestCase):
    """
        testing class of the OperatingSystemDeserialized

            attribute:
                operatingSystemDeserialized: class to test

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

    def build_operatingSystemDeserialized(self, readOnly: bool = False):
        return OperatingSystemDeserialized(
            id=1,
            serializationFormat="json",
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
            eventType="operatingSystemDeserialized",
            event="operating system deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemDeserialized",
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
            self.operatingSystemDeserialized = self.build_operatingSystemDeserialized()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemDeserialized, OperatingSystemDeserialized)
        assert isinstance(self.operatingSystemDeserialized, OperatingSystemSerializationEvent)
        assert isinstance(self.operatingSystemDeserialized, OperatingSystemEvent)
        assert isinstance(self.operatingSystemDeserialized, SystemComponentDeserialized)
        assert isinstance(self.operatingSystemDeserialized, SystemComponentSerializationEvent)
        assert isinstance(self.operatingSystemDeserialized, SystemComponentEvent)
        assert isinstance(self.operatingSystemDeserialized, ClassSerializationEvent)
        assert isinstance(self.operatingSystemDeserialized, ClassEvent)
        assert isinstance(self.operatingSystemDeserialized, Event)
        assert isinstance(self.operatingSystemDeserialized, MainClass)
        assert isinstance(self.operatingSystemDeserialized, Exception)

        assert self.operatingSystemDeserialized.id == 1
        assert self.operatingSystemDeserialized.serializationFormat == "json"
        assert self.operatingSystemDeserialized.targetOperatingSystemRelease == "11"
        assert self.operatingSystemDeserialized.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemDeserialized.targetComponentName == "test component"
        assert self.operatingSystemDeserialized.targetComponentType == "graphicCard"
        assert self.operatingSystemDeserialized.targetSystemId == 7
        assert self.operatingSystemDeserialized.targetId == 42
        assert self.operatingSystemDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemDeserialized.targetClassName == "TestTarget"
        assert self.operatingSystemDeserialized.targetClassId == 10
        assert self.operatingSystemDeserialized.targetClassCode == 256
        assert self.operatingSystemDeserialized.eventType == "operatingSystemDeserialized"
        assert self.operatingSystemDeserialized.event == "operating system deserialized"
        assert self.operatingSystemDeserialized.classType == "OperatingSystemDeserialized"
        assert self.operatingSystemDeserialized.className == "OperatingSystemDeserialized"
        assert self.operatingSystemDeserialized.isConform == True

    def test_creation(self):
        defaultOperatingSystemDeserialized = OperatingSystemDeserialized()
        assert defaultOperatingSystemDeserialized.id == 0
        assert defaultOperatingSystemDeserialized.readOnly == True
        assert defaultOperatingSystemDeserialized.serializationFormat == "json"
        assert defaultOperatingSystemDeserialized.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemDeserialized.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemDeserialized.targetComponentName == ""
        assert defaultOperatingSystemDeserialized.targetComponentType == ""
        assert defaultOperatingSystemDeserialized.targetSystemId == 0
        assert defaultOperatingSystemDeserialized.targetId == 0
        assert defaultOperatingSystemDeserialized.targetClassUuid == ""
        assert defaultOperatingSystemDeserialized.targetClassName == ""
        assert defaultOperatingSystemDeserialized.targetClassId == 0
        assert defaultOperatingSystemDeserialized.targetClassCode == 0
        assert defaultOperatingSystemDeserialized.eventType == "operatingSystemSerializationEvent"
        assert defaultOperatingSystemDeserialized.event == "operating system deserialized"
        assert defaultOperatingSystemDeserialized.eventCode == 0
        assert defaultOperatingSystemDeserialized.eventLevel == 0
        assert defaultOperatingSystemDeserialized.classType == "OperatingSystemDeserialized"
        assert defaultOperatingSystemDeserialized.className == "OperatingSystemDeserialized"
        assert defaultOperatingSystemDeserialized.isConform == True

        with self.assertRaises(OperatingSystemDeserialized):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(OperatingSystemSerializationEvent):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(SystemComponentDeserialized):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemDeserialized
        with self.assertRaises(Event):
            raise defaultOperatingSystemDeserialized

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                OperatingSystemDeserialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemDeserialized.to_dict()
        createdOperatingSystemDeserialized = OperatingSystemDeserialized.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemDeserialized, OperatingSystemDeserialized)
        assert createdOperatingSystemDeserialized == self.operatingSystemDeserialized
        assert createdOperatingSystemDeserialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDeserialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemDeserialized = OperatingSystemDeserialized.__init_from_json__(self.operatingSystemDeserialized.to_json())
        assert isinstance(createdOperatingSystemDeserialized, OperatingSystemDeserialized)
        assert createdOperatingSystemDeserialized == self.operatingSystemDeserialized

        with self.assertRaises(TypeError):
            OperatingSystemDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDeserialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemDeserialized = OperatingSystemDeserialized.__init_from_bytes__(self.operatingSystemDeserialized.to_bytes())
        assert isinstance(createdOperatingSystemDeserialized, OperatingSystemDeserialized)
        assert createdOperatingSystemDeserialized == self.operatingSystemDeserialized

        with self.assertRaises(TypeError):
            OperatingSystemDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemDeserialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.operatingSystemDeserialized, attributeName, newValue)
            assert getattr(self.operatingSystemDeserialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemDeserialized, attributeName, badValue)
            assert getattr(self.operatingSystemDeserialized, attributeName) == newValue

            self.operatingSystemDeserialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemDeserialized, attributeName, newValue)
            self.operatingSystemDeserialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemDeserialized.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.operatingSystemDeserialized, attributeName)
            setattr(self.operatingSystemDeserialized, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemDeserialized, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemDeserialized.check_attributes_conformity() == False
            assert self.operatingSystemDeserialized.isConform == False
            assert str(self.operatingSystemDeserialized) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemDeserialized, f"_{attributeName}", value)
            assert getattr(self.operatingSystemDeserialized, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemDeserialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemDeserialized.set_target_from_instance(source) == True
        assert self.operatingSystemDeserialized.targetId == 55
        assert self.operatingSystemDeserialized.targetClassUuid == source.uuid
        assert self.operatingSystemDeserialized.targetClassName == source.className
        assert self.operatingSystemDeserialized.targetClassId == 12
        assert self.operatingSystemDeserialized.targetClassCode == 0x120
        assert self.operatingSystemDeserialized.targetComponentName == source.componentName
        assert self.operatingSystemDeserialized.targetComponentType == source.componentType
        assert self.operatingSystemDeserialized.targetSystemId == source.systemId
        assert self.operatingSystemDeserialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDeserialized.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDeserialized.set_target_from_instance(badSource) == False
        assert self.operatingSystemDeserialized.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDeserialized.set_target_from_instance(source) == False

        self.operatingSystemDeserialized.lock()
        assert self.operatingSystemDeserialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemDeserialized.set_target_from_component(source) == True
        assert self.operatingSystemDeserialized.targetId == 55
        assert self.operatingSystemDeserialized.targetClassUuid == source.uuid
        assert self.operatingSystemDeserialized.targetClassName == source.className
        assert self.operatingSystemDeserialized.targetClassId == 12
        assert self.operatingSystemDeserialized.targetClassCode == 0x120
        assert self.operatingSystemDeserialized.targetComponentName == source.componentName
        assert self.operatingSystemDeserialized.targetComponentType == source.componentType
        assert self.operatingSystemDeserialized.targetSystemId == source.systemId
        assert self.operatingSystemDeserialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemDeserialized.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemDeserialized.set_target_from_component(badSource) == False
        assert self.operatingSystemDeserialized.targetId == 55

        source._componentName = 123
        assert self.operatingSystemDeserialized.set_target_from_component(source) == False

        self.operatingSystemDeserialized.lock()
        assert self.operatingSystemDeserialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemDeserialized.update({
            "serializationFormat": "bytes",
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
        assert self.operatingSystemDeserialized.serializationFormat == "bytes"
        assert self.operatingSystemDeserialized.targetOperatingSystemRelease == "12"
        assert self.operatingSystemDeserialized.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemDeserialized.targetComponentName == "new component"
        assert self.operatingSystemDeserialized.targetComponentType == "soundCard"
        assert self.operatingSystemDeserialized.targetSystemId == 8
        assert self.operatingSystemDeserialized.targetId == 43
        assert self.operatingSystemDeserialized.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemDeserialized.targetClassName == "NewTarget"
        assert self.operatingSystemDeserialized.targetClassId == 11
        assert self.operatingSystemDeserialized.targetClassCode == 257
        assert self.operatingSystemDeserialized.description == "updated"

        assert self.operatingSystemDeserialized.update({"unknownKey": 1}) == False
        assert self.operatingSystemDeserialized.update("not_a_dict") == False
        assert self.operatingSystemDeserialized.update({"readOnly": True}) == True
        assert self.operatingSystemDeserialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemDeserialized.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.operatingSystemDeserialized.checksum
        assert "checksum" not in self.operatingSystemDeserialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemDeserialized(readOnly=False)
        assert target.from_dict(self.operatingSystemDeserialized.to_dict()) == True
        assert target == self.operatingSystemDeserialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemDeserialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemDeserialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemDeserialized)
        assert "serializationFormat: json" in text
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
        assert self.operatingSystemDeserialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemDeserialized.uuid == "restored-uuid"
        assert self.operatingSystemDeserialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemDeserialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemDeserialized.checksum
        assert self.operatingSystemDeserialized.restore_identity({}) == False
        assert self.operatingSystemDeserialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemDeserialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemDeserialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemDeserialized.clone()
            assert clone.uuid != self.operatingSystemDeserialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemDeserialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemDeserialized = self.build_operatingSystemDeserialized(readOnly=True)
        assert lockedOperatingSystemDeserialized.unlock() == True
        assert lockedOperatingSystemDeserialized.instanceVersion == 2
        assert lockedOperatingSystemDeserialized.unlock() == False
        assert lockedOperatingSystemDeserialized.instanceVersion == 2
