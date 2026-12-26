"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAttributeNotConform import *

class Test_operatingSystemAttributeNotConform_u(unittest.TestCase):
    """
        testing class of the OperatingSystemAttributeNotConform

            attribute:
                operatingSystemAttributeNotConform: class to test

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

    def build_operatingSystemAttributeNotConform(self, readOnly: bool = False):
        return OperatingSystemAttributeNotConform(
            id=1,
            attributeName="description",
            expectedType="str",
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
            eventType="operatingSystemAttributeNotConform",
            event="operating system attribute not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemAttributeNotConform",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemAttributeNotConform",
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
            self.operatingSystemAttributeNotConform = self.build_operatingSystemAttributeNotConform()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemAttributeNotConform, OperatingSystemAttributeNotConform)
        assert isinstance(self.operatingSystemAttributeNotConform, OperatingSystemError)
        assert isinstance(self.operatingSystemAttributeNotConform, OperatingSystemEvent)
        assert isinstance(self.operatingSystemAttributeNotConform, SystemComponentAttributeNotConform)
        assert isinstance(self.operatingSystemAttributeNotConform, SystemComponentError)
        assert isinstance(self.operatingSystemAttributeNotConform, SystemComponentEvent)
        assert isinstance(self.operatingSystemAttributeNotConform, ClassAttributeNotConform)
        assert isinstance(self.operatingSystemAttributeNotConform, ClassError)
        assert isinstance(self.operatingSystemAttributeNotConform, ClassEvent)
        assert isinstance(self.operatingSystemAttributeNotConform, Error)
        assert isinstance(self.operatingSystemAttributeNotConform, Event)
        assert isinstance(self.operatingSystemAttributeNotConform, MainClass)
        assert isinstance(self.operatingSystemAttributeNotConform, Exception)

        assert self.operatingSystemAttributeNotConform.id == 1
        assert self.operatingSystemAttributeNotConform.attributeName == "description"
        assert self.operatingSystemAttributeNotConform.expectedType == "str"
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemRelease == "11"
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemAttributeNotConform.targetComponentName == "test component"
        assert self.operatingSystemAttributeNotConform.targetComponentType == "graphicCard"
        assert self.operatingSystemAttributeNotConform.targetSystemId == 7
        assert self.operatingSystemAttributeNotConform.targetId == 42
        assert self.operatingSystemAttributeNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemAttributeNotConform.targetClassName == "TestTarget"
        assert self.operatingSystemAttributeNotConform.targetClassId == 10
        assert self.operatingSystemAttributeNotConform.targetClassCode == 256
        assert self.operatingSystemAttributeNotConform.eventType == "operatingSystemAttributeNotConform"
        assert self.operatingSystemAttributeNotConform.event == "operating system attribute not conform"
        assert self.operatingSystemAttributeNotConform.classType == "OperatingSystemAttributeNotConform"
        assert self.operatingSystemAttributeNotConform.className == "OperatingSystemAttributeNotConform"
        assert self.operatingSystemAttributeNotConform.isConform == True

    def test_creation(self):
        defaultOperatingSystemAttributeNotConform = OperatingSystemAttributeNotConform()
        assert defaultOperatingSystemAttributeNotConform.id == 0
        assert defaultOperatingSystemAttributeNotConform.readOnly == True
        assert defaultOperatingSystemAttributeNotConform.attributeName == ""
        assert defaultOperatingSystemAttributeNotConform.expectedType == ""
        assert defaultOperatingSystemAttributeNotConform.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemAttributeNotConform.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemAttributeNotConform.targetComponentName == ""
        assert defaultOperatingSystemAttributeNotConform.targetComponentType == ""
        assert defaultOperatingSystemAttributeNotConform.targetSystemId == 0
        assert defaultOperatingSystemAttributeNotConform.targetId == 0
        assert defaultOperatingSystemAttributeNotConform.targetClassUuid == ""
        assert defaultOperatingSystemAttributeNotConform.targetClassName == ""
        assert defaultOperatingSystemAttributeNotConform.targetClassId == 0
        assert defaultOperatingSystemAttributeNotConform.targetClassCode == 0
        assert defaultOperatingSystemAttributeNotConform.eventType == "operatingSystemError"
        assert defaultOperatingSystemAttributeNotConform.event == "operating system attribute not conform"
        assert defaultOperatingSystemAttributeNotConform.eventCode == 422
        assert defaultOperatingSystemAttributeNotConform.eventLevel == 2
        assert defaultOperatingSystemAttributeNotConform.classType == "OperatingSystemAttributeNotConform"
        assert defaultOperatingSystemAttributeNotConform.className == "OperatingSystemAttributeNotConform"
        assert defaultOperatingSystemAttributeNotConform.isConform == True

        with self.assertRaises(OperatingSystemAttributeNotConform):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(SystemComponentAttributeNotConform):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(ClassAttributeNotConform):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(Error):
            raise defaultOperatingSystemAttributeNotConform
        with self.assertRaises(Event):
            raise defaultOperatingSystemAttributeNotConform

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
                OperatingSystemAttributeNotConform(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemAttributeNotConform.to_dict()
        createdOperatingSystemAttributeNotConform = OperatingSystemAttributeNotConform.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemAttributeNotConform, OperatingSystemAttributeNotConform)
        assert createdOperatingSystemAttributeNotConform == self.operatingSystemAttributeNotConform
        assert createdOperatingSystemAttributeNotConform.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemAttributeNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAttributeNotConform.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemAttributeNotConform = OperatingSystemAttributeNotConform.__init_from_json__(self.operatingSystemAttributeNotConform.to_json())
        assert isinstance(createdOperatingSystemAttributeNotConform, OperatingSystemAttributeNotConform)
        assert createdOperatingSystemAttributeNotConform == self.operatingSystemAttributeNotConform

        with self.assertRaises(TypeError):
            OperatingSystemAttributeNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAttributeNotConform.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemAttributeNotConform = OperatingSystemAttributeNotConform.__init_from_bytes__(self.operatingSystemAttributeNotConform.to_bytes())
        assert isinstance(createdOperatingSystemAttributeNotConform, OperatingSystemAttributeNotConform)
        assert createdOperatingSystemAttributeNotConform == self.operatingSystemAttributeNotConform

        with self.assertRaises(TypeError):
            OperatingSystemAttributeNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAttributeNotConform.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("attributeName", "tags", 123),
            ("expectedType", "list", 123),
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
            setattr(self.operatingSystemAttributeNotConform, attributeName, newValue)
            assert getattr(self.operatingSystemAttributeNotConform, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemAttributeNotConform, attributeName, badValue)
            assert getattr(self.operatingSystemAttributeNotConform, attributeName) == newValue

            self.operatingSystemAttributeNotConform.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemAttributeNotConform, attributeName, newValue)
            self.operatingSystemAttributeNotConform.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemAttributeNotConform.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("attributeName", 123),
            ("expectedType", 123),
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
            value = getattr(self.operatingSystemAttributeNotConform, attributeName)
            setattr(self.operatingSystemAttributeNotConform, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemAttributeNotConform, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemAttributeNotConform.check_attributes_conformity() == False
            assert self.operatingSystemAttributeNotConform.isConform == False
            assert str(self.operatingSystemAttributeNotConform) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemAttributeNotConform, f"_{attributeName}", value)
            assert getattr(self.operatingSystemAttributeNotConform, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemAttributeNotConform.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemAttributeNotConform.set_target_from_instance(source) == True
        assert self.operatingSystemAttributeNotConform.targetId == 55
        assert self.operatingSystemAttributeNotConform.targetClassUuid == source.uuid
        assert self.operatingSystemAttributeNotConform.targetClassName == source.className
        assert self.operatingSystemAttributeNotConform.targetClassId == 12
        assert self.operatingSystemAttributeNotConform.targetClassCode == 0x120
        assert self.operatingSystemAttributeNotConform.targetComponentName == source.componentName
        assert self.operatingSystemAttributeNotConform.targetComponentType == source.componentType
        assert self.operatingSystemAttributeNotConform.targetSystemId == source.systemId
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAttributeNotConform.set_target_from_instance(badSource) == False
        assert self.operatingSystemAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAttributeNotConform.set_target_from_instance(source) == False

        self.operatingSystemAttributeNotConform.lock()
        assert self.operatingSystemAttributeNotConform.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemAttributeNotConform.set_target_from_component(source) == True
        assert self.operatingSystemAttributeNotConform.targetId == 55
        assert self.operatingSystemAttributeNotConform.targetClassUuid == source.uuid
        assert self.operatingSystemAttributeNotConform.targetClassName == source.className
        assert self.operatingSystemAttributeNotConform.targetClassId == 12
        assert self.operatingSystemAttributeNotConform.targetClassCode == 0x120
        assert self.operatingSystemAttributeNotConform.targetComponentName == source.componentName
        assert self.operatingSystemAttributeNotConform.targetComponentType == source.componentType
        assert self.operatingSystemAttributeNotConform.targetSystemId == source.systemId
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAttributeNotConform.set_target_from_component(badSource) == False
        assert self.operatingSystemAttributeNotConform.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAttributeNotConform.set_target_from_component(source) == False

        self.operatingSystemAttributeNotConform.lock()
        assert self.operatingSystemAttributeNotConform.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemAttributeNotConform.update({
            "attributeName": "tags",
            "expectedType": "list",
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
        assert self.operatingSystemAttributeNotConform.attributeName == "tags"
        assert self.operatingSystemAttributeNotConform.expectedType == "list"
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemRelease == "12"
        assert self.operatingSystemAttributeNotConform.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemAttributeNotConform.targetComponentName == "new component"
        assert self.operatingSystemAttributeNotConform.targetComponentType == "soundCard"
        assert self.operatingSystemAttributeNotConform.targetSystemId == 8
        assert self.operatingSystemAttributeNotConform.targetId == 43
        assert self.operatingSystemAttributeNotConform.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemAttributeNotConform.targetClassName == "NewTarget"
        assert self.operatingSystemAttributeNotConform.targetClassId == 11
        assert self.operatingSystemAttributeNotConform.targetClassCode == 257
        assert self.operatingSystemAttributeNotConform.description == "updated"

        assert self.operatingSystemAttributeNotConform.update({"unknownKey": 1}) == False
        assert self.operatingSystemAttributeNotConform.update("not_a_dict") == False
        assert self.operatingSystemAttributeNotConform.update({"readOnly": True}) == True
        assert self.operatingSystemAttributeNotConform.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemAttributeNotConform.to_dict()
        assert data["attributeName"] == "description"
        assert data["expectedType"] == "str"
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
        assert data["checksum"] == self.operatingSystemAttributeNotConform.checksum
        assert "checksum" not in self.operatingSystemAttributeNotConform.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemAttributeNotConform(readOnly=False)
        assert target.from_dict(self.operatingSystemAttributeNotConform.to_dict()) == True
        assert target == self.operatingSystemAttributeNotConform

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemAttributeNotConform.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemAttributeNotConform.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemAttributeNotConform)
        assert "attributeName: description" in text
        assert "expectedType: str" in text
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
        assert self.operatingSystemAttributeNotConform.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemAttributeNotConform.uuid == "restored-uuid"
        assert self.operatingSystemAttributeNotConform.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemAttributeNotConform.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemAttributeNotConform.checksum
        assert self.operatingSystemAttributeNotConform.restore_identity({}) == False
        assert self.operatingSystemAttributeNotConform.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemAttributeNotConform.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemAttributeNotConform.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemAttributeNotConform.clone()
            assert clone.uuid != self.operatingSystemAttributeNotConform.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemAttributeNotConform.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemAttributeNotConform = self.build_operatingSystemAttributeNotConform(readOnly=True)
        assert lockedOperatingSystemAttributeNotConform.unlock() == True
        assert lockedOperatingSystemAttributeNotConform.instanceVersion == 2
        assert lockedOperatingSystemAttributeNotConform.unlock() == False
        assert lockedOperatingSystemAttributeNotConform.instanceVersion == 2
