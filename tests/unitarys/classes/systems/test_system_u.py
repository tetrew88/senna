"""extra import"""
import json
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.systems.system import *

class Test_system_u(unittest.TestCase):
    """
        testing class of the System

            test list:
                class_conformity
                creation
                components_are_not_shared
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                get_component_class
                check_component_conformity
                copy_components
                component_to_dict
                component_from_dict
                text_properties
                datetime_properties
                systemComponents
                check_attributes_conformity
                have_component
                add_component
                remove_component
                restore_system_informations
                update
                to_dict
                from_dict
                __str__
    """

    def setUp(self):
        self.processor = Processor(id=2, componentName="test processor", processorCoreCount=8, readOnly=False)
        self.ram = Ram(id=3, componentName="ram", stockageTotalMemory=1000, readOnly=False)
        self.firstStockage = SystemStockage(id=4, componentName="first disk", readOnly=False)
        self.secondStockage = SystemStockage(id=5, componentName="second disk", readOnly=False)

        self.system = System(
            id=1,
            systemName="office-computer",
            systemMachine="AMD64",
            systemMacAddress="02:00:00:aa:bb:01",
            systemIp="198.51.100.7",
            systemBootDatetime=datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc),
            systemDatetime=datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc),
            systemComponents={"processor": self.processor, "ram": self.ram, "stockages": [self.firstStockage, self.secondStockage]},
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["testTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    def test_class_conformity(self):
        assert isinstance(self.system, System)
        assert isinstance(self.system, MainClass)
        assert self.system.id == 1
        assert self.system.systemName == "office-computer"
        assert self.system.systemMachine == "AMD64"
        assert self.system.systemMacAddress == "02:00:00:aa:bb:01"
        assert self.system.systemIp == "198.51.100.7"
        assert self.system.systemBootDatetime == datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc)
        assert self.system.systemBootDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"
        assert self.system.systemDatetime == datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc)
        assert self.system.systemDatetimeIsoFormat == "2026-01-01T10:00:00+00:00"
        assert self.system.systemComponents["processor"] is self.processor
        assert self.system.systemComponents["stockages"] == [self.firstStockage, self.secondStockage]
        assert self.system.isConform == True

    def test_creation(self):
        defaultSystem = System()
        assert defaultSystem.readOnly == True
        assert defaultSystem.classType == "System"
        assert defaultSystem.systemName == ""
        assert defaultSystem.systemMachine == ""
        assert defaultSystem.systemMacAddress == ""
        assert defaultSystem.systemIp == ""
        assert defaultSystem.systemBootDatetime == None
        assert defaultSystem.systemBootDatetimeIsoFormat == ""
        assert defaultSystem.systemDatetime == None
        assert defaultSystem.systemDatetimeIsoFormat == ""
        assert defaultSystem.systemComponents == {}
        assert defaultSystem.isConform == True

        for attributeName in ["systemName", "systemMachine", "systemMacAddress", "systemIp", "systemBootDatetime", "systemDatetime"]:
            with self.assertRaises(TypeError):
                System(**{attributeName: 123})

        for badComponents in ["bad", {"processor": "bad"}, {12: self.processor}, {"stockages": [self.firstStockage, "bad"]}]:
            with self.assertRaises(TypeError):
                System(systemComponents=badComponents)
            with self.assertRaises(TypeError):
                System(systemComponents=badComponents, readOnly=False)

    def test_components_are_not_shared(self):
        assert System().systemComponents is not System().systemComponents

        stockages = [self.firstStockage]
        components = {"stockages": stockages}
        system = System(systemComponents=components, readOnly=False)
        components["forged"] = self.ram
        stockages.append(self.secondStockage)
        assert system.systemComponents == {"stockages": [self.firstStockage]}

    """init methods tests"""
    def test__init_from_dict__(self):
        createdSystem = System.__init_from_dict__(self.system.to_dict())
        assert isinstance(createdSystem, System)
        assert createdSystem == self.system
        assert createdSystem.checksum == self.system.checksum

        with self.assertRaises(TypeError):
            System.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            System.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        assert System.__init_from_json__(self.system.to_json()) == self.system

        with self.assertRaises(TypeError):
            System.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            System.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        assert System.__init_from_bytes__(self.system.to_bytes()) == self.system

        with self.assertRaises(TypeError):
            System.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            System.__init_from_bytes__(b"\xff\xfe")

    """components static methods tests"""
    def test_get_component_class(self):
        for componentClass in [SystemComponent, OperatingSystem, Processor, SystemStockage, Ram]:
            assert System.get_component_class(componentClass().componentType) == componentClass

        assert System.get_component_class("unknownComponent") == SystemComponent

    def test_check_component_conformity(self):
        assert System.check_component_conformity(self.processor) == True
        assert System.check_component_conformity([]) == True
        assert System.check_component_conformity([self.firstStockage, self.secondStockage]) == True
        assert System.check_component_conformity(SystemComponent(componentType="graphicCard")) == True

        for badComponent in ["bad", None, {}, MainClass(), ["bad", self.firstStockage], [[self.firstStockage]]]:
            assert System.check_component_conformity(badComponent) == False

        # the class must be the one of its type
        assert System.check_component_conformity(SystemComponent(componentType="processor")) == False

        self.processor._componentName = 123
        assert System.check_component_conformity(self.processor) == False

    def test_copy_components(self):
        components = {"processor": self.processor, "stockages": [self.firstStockage]}
        copiedComponents = System.copy_components(components)
        assert copiedComponents == components
        assert copiedComponents is not components
        assert copiedComponents["processor"] is self.processor
        assert copiedComponents["stockages"] is not components["stockages"]

    def test_component_to_dict(self):
        assert System.component_to_dict(self.processor) == self.processor.to_dict()
        assert System.component_to_dict([self.firstStockage]) == [self.firstStockage.to_dict()]
        assert "checksum" not in System.component_to_dict(self.processor, excludeChecksum=True).keys()

    def test_component_from_dict(self):
        assert System.component_from_dict(self.processor.to_dict()) == self.processor
        assert System.component_from_dict([self.firstStockage.to_dict(), self.secondStockage.to_dict()]) == [self.firstStockage, self.secondStockage]

        with self.assertRaises(TypeError):
            System.component_from_dict("bad")
        with self.assertRaises(KeyError):
            System.component_from_dict({})

    """properties tests"""
    def test_text_properties(self):
        for attributeName in ["systemName", "systemMachine", "systemMacAddress", "systemIp"]:
            setattr(self.system, attributeName, "new value")
            assert getattr(self.system, attributeName) == "new value"

            with self.assertRaises(TypeError):
                setattr(self.system, attributeName, 123)

        self.system.lock()

        for attributeName in ["systemName", "systemMachine", "systemMacAddress", "systemIp"]:
            with self.assertRaises(PermissionError):
                setattr(self.system, attributeName, "forged")

    def test_convert_system_datetime(self):
        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert System.convert_system_datetime(None, "systemDatetime") is None
        assert System.convert_system_datetime(localDatetime, "systemDatetime") == localDatetime.astimezone(timezone.utc)
        assert System.convert_system_datetime(localDatetime, "systemDatetime").tzinfo is timezone.utc

        with self.assertRaises(ValueError):
            System.convert_system_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2))), "systemDatetime")

    def test_checksum_without_local_datetimes(self):
        cleanedData = System.remove_local_datetimes(self.system.to_dict(excludeChecksum=True))
        assert "strInstantiationDatetime" not in json.dumps(cleanedData)
        assert "instantiationDatetimeIsoFormat" in json.dumps(cleanedData["systemComponents"])

    def test_datetime_properties(self):
        for attributeName in ["systemBootDatetime", "systemDatetime"]:
            setattr(self.system, attributeName, datetime(2027, 1, 1, tzinfo=timezone.utc))
            assert getattr(self.system, attributeName) == datetime(2027, 1, 1, tzinfo=timezone.utc)
            assert getattr(self.system, f"{attributeName}IsoFormat") == "2027-01-01T00:00:00+00:00"

            setattr(self.system, attributeName, None)
            assert getattr(self.system, f"{attributeName}IsoFormat") == ""

            with self.assertRaises(TypeError):
                setattr(self.system, attributeName, "2027-01-01")
            with self.assertRaises(PermissionError):
                setattr(self.system, f"{attributeName}IsoFormat", "2027-01-01")

        self.system.lock()

        for attributeName in ["systemBootDatetime", "systemDatetime"]:
            with self.assertRaises(PermissionError):
                setattr(self.system, attributeName, None)

    def test_systemComponents(self):
        self.system.systemComponents = {"ram": self.ram}
        assert self.system.systemComponents == {"ram": self.ram}

        for badComponents in ["bad", None, {"processor": "bad"}]:
            with self.assertRaises(TypeError):
                self.system.systemComponents = badComponents
            assert self.system.systemComponents == {"ram": self.ram}

        self.system.lock()
        with self.assertRaises(PermissionError):
            self.system.systemComponents = {}

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.system.check_attributes_conformity() == True

        for attributeName in ["systemName", "systemMachine", "systemMacAddress", "systemIp", "systemComponents"]:
            value = getattr(self.system, f"_{attributeName}")
            setattr(self.system, f"_{attributeName}", 123)
            assert getattr(self.system, f"check_{attributeName}_conformity")() == False
            assert self.system.check_attributes_conformity() == False
            assert self.system.to_dict() == {}
            assert str(self.system) == NOT_CONFORM_TEXT

            setattr(self.system, f"_{attributeName}", value)
            assert getattr(self.system, f"check_{attributeName}_conformity")() == True

        for attributeName in ["systemBootDatetime", "systemDatetime"]:
            value = getattr(self.system, f"_{attributeName}")
            setattr(self.system, f"_{attributeName}", 123)
            assert getattr(self.system, f"check_{attributeName}_conformity")() == False
            assert self.system.check_attributes_conformity() == False

            # date whose text is not usable
            setattr(self.system, f"_{attributeName}", mock.Mock(isoformat=mock.Mock(return_value=None)))
            assert getattr(self.system, f"check_{attributeName}IsoFormat_conformity")() == False

            setattr(self.system, f"_{attributeName}", value)
            assert self.system.check_attributes_conformity() == True

    """components methods tests"""
    def test_have_component(self):
        assert self.system.have_component("processor") == True
        assert self.system.have_component("graphicCard") == False
        assert self.system.have_component(12) == False

    def test_add_component(self):
        graphicCard = SystemComponent(componentName="card", componentType="graphicCard")
        assert self.system.add_component("graphicCard", graphicCard) == True
        assert self.system.systemComponents["graphicCard"] is graphicCard

        # an existing key is refused
        assert self.system.add_component("graphicCard", self.ram) == False
        assert self.system.add_component("other", "bad") == False
        assert self.system.add_component(12, self.ram) == False

        self.system.lock()
        assert self.system.add_component("other", self.ram) == False
        assert self.system.have_component("other") == False

    def test_remove_component(self):
        assert self.system.remove_component("processor") == True
        assert self.system.have_component("processor") == False
        assert self.system.remove_component("processor") == False

        self.system.lock()
        assert self.system.remove_component("ram") == False
        assert self.system.have_component("ram") == True

    """restore methods tests"""
    def test_restore_system_informations(self):
        data = self.system.to_dict()
        assert self.system.restore_system_informations(data) == True
        assert self.system.to_dict() == data

        for key in ["systemName", "systemMachine", "systemMacAddress", "systemIp", "systemBootDatetimeIsoFormat", "systemDatetimeIsoFormat", "systemComponents"]:
            with self.assertRaises(TypeError):
                self.system.restore_system_informations(data | {key: 123})

        with self.assertRaises(ValueError):
            self.system.restore_system_informations(data | {"systemDatetimeIsoFormat": "not a date"})

        assert self.system.restore_system_informations(data | {"systemDatetimeIsoFormat": ""}) == True
        assert self.system.systemDatetime == None

    """update methods tests"""
    def test_update(self):
        assert self.system.update({
            "systemName": "new-computer",
            "systemMachine": "arm64",
            "systemMacAddress": "02:00:00:aa:bb:02",
            "systemIp": "198.51.100.8",
            "systemBootDatetime": datetime(2027, 1, 1, tzinfo=timezone.utc),
            "systemDatetime": datetime(2027, 1, 2, tzinfo=timezone.utc),
            "systemComponents": {"ram": self.ram},
            "description": "updated"
        }) == True
        assert self.system.systemName == "new-computer"
        assert self.system.systemMachine == "arm64"
        assert self.system.systemMacAddress == "02:00:00:aa:bb:02"
        assert self.system.systemIp == "198.51.100.8"
        assert self.system.systemBootDatetime == datetime(2027, 1, 1, tzinfo=timezone.utc)
        assert self.system.systemDatetime == datetime(2027, 1, 2, tzinfo=timezone.utc)
        assert self.system.systemComponents == {"ram": self.ram}
        assert self.system.description == "updated"

        assert self.system.update({"unknownKey": 1}) == False
        assert self.system.update("not_a_dict") == False
        self.system.lock()
        assert self.system.update({"systemName": "forged"}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.system.to_dict()
        assert data["systemName"] == "office-computer"
        assert data["systemBootDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"
        assert data["systemComponents"]["processor"] == self.processor.to_dict()
        assert len(data["systemComponents"]["stockages"]) == 2
        assert data["checksum"] == self.system.checksum
        assert "checksum" not in self.system.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = System(readOnly=False)
        assert target.from_dict(self.system.to_dict()) == True
        assert target == self.system

        checksum = target.checksum
        assert target.from_dict(self.system.to_dict() | {"systemName": 123}) == False
        assert target.from_dict(self.system.to_dict() | {"id": "bad"}) == False
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        target.lock()
        assert target.from_dict(self.system.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.system)
        assert "systemName: office-computer" in text
        assert "systemComponents: ['processor', 'ram', 'stockages']" in text
