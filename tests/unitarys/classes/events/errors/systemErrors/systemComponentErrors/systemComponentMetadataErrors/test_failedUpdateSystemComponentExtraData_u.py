"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentExtraData import *

class Test_failedUpdateSystemComponentExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentExtraData

            attribute:
                failedUpdateSystemComponentExtraData: class to test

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

    def build_failedUpdateSystemComponentExtraData(self, readOnly: bool = False):
        return FailedUpdateSystemComponentExtraData(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemComponentExtraData",
            event="failed update system component extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentExtraData",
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
            self.failedUpdateSystemComponentExtraData = self.build_failedUpdateSystemComponentExtraData()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemComponentExtraData, FailedUpdateSystemComponentExtraData)
        assert isinstance(self.failedUpdateSystemComponentExtraData, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateSystemComponentExtraData, SystemComponentError)
        assert isinstance(self.failedUpdateSystemComponentExtraData, SystemComponentEvent)
        assert isinstance(self.failedUpdateSystemComponentExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemComponentExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemComponentExtraData, ClassError)
        assert isinstance(self.failedUpdateSystemComponentExtraData, ClassEvent)
        assert isinstance(self.failedUpdateSystemComponentExtraData, Error)
        assert isinstance(self.failedUpdateSystemComponentExtraData, Event)
        assert isinstance(self.failedUpdateSystemComponentExtraData, MainClass)
        assert isinstance(self.failedUpdateSystemComponentExtraData, Exception)

        assert self.failedUpdateSystemComponentExtraData.id == 1
        assert self.failedUpdateSystemComponentExtraData.metadataField == "description"
        assert self.failedUpdateSystemComponentExtraData.modifiedKeys == ["description"]
        assert self.failedUpdateSystemComponentExtraData.targetComponentName == "test component"
        assert self.failedUpdateSystemComponentExtraData.targetComponentType == "graphicCard"
        assert self.failedUpdateSystemComponentExtraData.targetSystemId == 7
        assert self.failedUpdateSystemComponentExtraData.targetId == 42
        assert self.failedUpdateSystemComponentExtraData.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemComponentExtraData.targetClassName == "TestTarget"
        assert self.failedUpdateSystemComponentExtraData.targetClassId == 10
        assert self.failedUpdateSystemComponentExtraData.targetClassCode == 256
        assert self.failedUpdateSystemComponentExtraData.eventType == "failedUpdateSystemComponentExtraData"
        assert self.failedUpdateSystemComponentExtraData.event == "failed update system component extra data"
        assert self.failedUpdateSystemComponentExtraData.classType == "FailedUpdateSystemComponentExtraData"
        assert self.failedUpdateSystemComponentExtraData.className == "FailedUpdateSystemComponentExtraData"
        assert self.failedUpdateSystemComponentExtraData.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemComponentExtraData = FailedUpdateSystemComponentExtraData()
        assert defaultFailedUpdateSystemComponentExtraData.id == 0
        assert defaultFailedUpdateSystemComponentExtraData.readOnly == True
        assert defaultFailedUpdateSystemComponentExtraData.metadataField == "extraData"
        assert defaultFailedUpdateSystemComponentExtraData.modifiedKeys == []
        assert defaultFailedUpdateSystemComponentExtraData.targetComponentName == ""
        assert defaultFailedUpdateSystemComponentExtraData.targetComponentType == ""
        assert defaultFailedUpdateSystemComponentExtraData.targetSystemId == 0
        assert defaultFailedUpdateSystemComponentExtraData.targetId == 0
        assert defaultFailedUpdateSystemComponentExtraData.targetClassUuid == ""
        assert defaultFailedUpdateSystemComponentExtraData.targetClassName == ""
        assert defaultFailedUpdateSystemComponentExtraData.targetClassId == 0
        assert defaultFailedUpdateSystemComponentExtraData.targetClassCode == 0
        assert defaultFailedUpdateSystemComponentExtraData.eventType == "systemComponentMetadataError"
        assert defaultFailedUpdateSystemComponentExtraData.event == "failed update system component extra data"
        assert defaultFailedUpdateSystemComponentExtraData.eventCode == 500
        assert defaultFailedUpdateSystemComponentExtraData.eventLevel == 2
        assert defaultFailedUpdateSystemComponentExtraData.classType == "FailedUpdateSystemComponentExtraData"
        assert defaultFailedUpdateSystemComponentExtraData.className == "FailedUpdateSystemComponentExtraData"
        assert defaultFailedUpdateSystemComponentExtraData.isConform == True

        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemComponentExtraData
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemComponentExtraData

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                FailedUpdateSystemComponentExtraData(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemComponentExtraData.to_dict()
        createdFailedUpdateSystemComponentExtraData = FailedUpdateSystemComponentExtraData.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemComponentExtraData, FailedUpdateSystemComponentExtraData)
        assert createdFailedUpdateSystemComponentExtraData == self.failedUpdateSystemComponentExtraData
        assert createdFailedUpdateSystemComponentExtraData.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentExtraData.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemComponentExtraData = FailedUpdateSystemComponentExtraData.__init_from_json__(self.failedUpdateSystemComponentExtraData.to_json())
        assert isinstance(createdFailedUpdateSystemComponentExtraData, FailedUpdateSystemComponentExtraData)
        assert createdFailedUpdateSystemComponentExtraData == self.failedUpdateSystemComponentExtraData

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentExtraData.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemComponentExtraData = FailedUpdateSystemComponentExtraData.__init_from_bytes__(self.failedUpdateSystemComponentExtraData.to_bytes())
        assert isinstance(createdFailedUpdateSystemComponentExtraData, FailedUpdateSystemComponentExtraData)
        assert createdFailedUpdateSystemComponentExtraData == self.failedUpdateSystemComponentExtraData

        with self.assertRaises(TypeError):
            FailedUpdateSystemComponentExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemComponentExtraData.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedUpdateSystemComponentExtraData, attributeName, newValue)
            assert getattr(self.failedUpdateSystemComponentExtraData, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemComponentExtraData, attributeName, badValue)
            assert getattr(self.failedUpdateSystemComponentExtraData, attributeName) == newValue

            self.failedUpdateSystemComponentExtraData.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentExtraData, attributeName, newValue)
            self.failedUpdateSystemComponentExtraData.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemComponentExtraData.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedUpdateSystemComponentExtraData, attributeName)
            setattr(self.failedUpdateSystemComponentExtraData, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemComponentExtraData, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemComponentExtraData.check_attributes_conformity() == False
            assert self.failedUpdateSystemComponentExtraData.isConform == False
            assert str(self.failedUpdateSystemComponentExtraData) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemComponentExtraData, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemComponentExtraData, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemComponentExtraData.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentExtraData.targetId == 55
        assert self.failedUpdateSystemComponentExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentExtraData.targetClassName == source.className
        assert self.failedUpdateSystemComponentExtraData.targetClassId == 12
        assert self.failedUpdateSystemComponentExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentExtraData.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentExtraData.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentExtraData.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentExtraData.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemComponentExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentExtraData.set_target_from_instance(source) == False

        self.failedUpdateSystemComponentExtraData.lock()
        assert self.failedUpdateSystemComponentExtraData.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentExtraData.set_target_from_component(source) == True
        assert self.failedUpdateSystemComponentExtraData.targetId == 55
        assert self.failedUpdateSystemComponentExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentExtraData.targetClassName == source.className
        assert self.failedUpdateSystemComponentExtraData.targetClassId == 12
        assert self.failedUpdateSystemComponentExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemComponentExtraData.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentExtraData.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentExtraData.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedUpdateSystemComponentExtraData.set_target_from_component(badSource) == False
        assert self.failedUpdateSystemComponentExtraData.targetId == 55

        source._componentName = 123
        assert self.failedUpdateSystemComponentExtraData.set_target_from_component(source) == False

        self.failedUpdateSystemComponentExtraData.lock()
        assert self.failedUpdateSystemComponentExtraData.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemComponentExtraData.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.failedUpdateSystemComponentExtraData.metadataField == "tags"
        assert self.failedUpdateSystemComponentExtraData.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemComponentExtraData.targetComponentName == "new component"
        assert self.failedUpdateSystemComponentExtraData.targetComponentType == "soundCard"
        assert self.failedUpdateSystemComponentExtraData.targetSystemId == 8
        assert self.failedUpdateSystemComponentExtraData.targetId == 43
        assert self.failedUpdateSystemComponentExtraData.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemComponentExtraData.targetClassName == "NewTarget"
        assert self.failedUpdateSystemComponentExtraData.targetClassId == 11
        assert self.failedUpdateSystemComponentExtraData.targetClassCode == 257
        assert self.failedUpdateSystemComponentExtraData.description == "updated"

        assert self.failedUpdateSystemComponentExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemComponentExtraData.update("not_a_dict") == False
        assert self.failedUpdateSystemComponentExtraData.update({"readOnly": True}) == True
        assert self.failedUpdateSystemComponentExtraData.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemComponentExtraData.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystemComponentExtraData.checksum
        assert "checksum" not in self.failedUpdateSystemComponentExtraData.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemComponentExtraData(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemComponentExtraData.to_dict()) == True
        assert target == self.failedUpdateSystemComponentExtraData

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemComponentExtraData.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemComponentExtraData.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemComponentExtraData)
        assert "metadataField: description" in text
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
        assert self.failedUpdateSystemComponentExtraData.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemComponentExtraData.uuid == "restored-uuid"
        assert self.failedUpdateSystemComponentExtraData.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemComponentExtraData.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemComponentExtraData.checksum
        assert self.failedUpdateSystemComponentExtraData.restore_identity({}) == False
        assert self.failedUpdateSystemComponentExtraData.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemComponentExtraData.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemComponentExtraData.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemComponentExtraData.clone()
            assert clone.uuid != self.failedUpdateSystemComponentExtraData.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemComponentExtraData.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemComponentExtraData = self.build_failedUpdateSystemComponentExtraData(readOnly=True)
        assert lockedFailedUpdateSystemComponentExtraData.unlock() == True
        assert lockedFailedUpdateSystemComponentExtraData.instanceVersion == 2
        assert lockedFailedUpdateSystemComponentExtraData.unlock() == False
        assert lockedFailedUpdateSystemComponentExtraData.instanceVersion == 2
