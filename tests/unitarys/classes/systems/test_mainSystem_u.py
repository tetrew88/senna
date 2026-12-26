"""extra import"""
import json
import unittest
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.systems.mainSystem import *

class Test_mainSystem_u(unittest.TestCase):
    """
        testing class of the MainSystem

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                readonly_attributes
                search_system_components
                search_system_informations
                refresh
                update
                from_dict
                __str__
    """

    def setUp(self):
        # false values: the tests give the same result on all the computers
        self.informations = {
            "name": "office-computer",
            "machine": "AMD64",
            "macAddress": "02:00:00:aa:bb:01",
            "ip": "198.51.100.7",
            "bootDatetime": datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc),
            "datetime": datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc)
        }

        for tool, methodName, value in [
            (SystemTool, "get_system_informations", self.informations),
            (SystemStockageTool, "get_stockage_paths", ["first/disk", "second/disk"]),
            (ProcessorTool, "get_processor_usage_percentage", 12.5)
        ]:
            toolPatch = mock.patch.object(tool, methodName, return_value=value)
            toolPatch.start()
            self.addCleanup(toolPatch.stop)

        self.mainSystem = MainSystem(id=1, readOnly=False, description="testDescription", timeToLive=60)

    def test_class_conformity(self):
        assert isinstance(self.mainSystem, MainSystem)
        assert isinstance(self.mainSystem, System)
        assert isinstance(self.mainSystem, MainClass)
        assert self.mainSystem.systemName == "office-computer"
        assert self.mainSystem.systemMachine == "AMD64"
        assert self.mainSystem.systemMacAddress == "02:00:00:aa:bb:01"
        assert self.mainSystem.systemIp == "198.51.100.7"
        assert self.mainSystem.systemBootDatetime == datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc)
        assert self.mainSystem.systemDatetime == datetime(2026, 1, 1, 10, 0, tzinfo=timezone.utc)
        assert self.mainSystem.isConform == True

    def test_creation(self):
        defaultMainSystem = MainSystem()
        assert defaultMainSystem.readOnly == True
        assert defaultMainSystem.classType == "MainSystem"
        assert defaultMainSystem.className == "MainSystem"
        assert defaultMainSystem.have_component("processor") == True
        assert defaultMainSystem.isConform == True

        with self.assertRaises(TypeError):
            MainSystem(id="bad")

    """init methods tests"""
    def test__init_from_dict__(self):
        createdMainSystem = MainSystem.__init_from_dict__(self.mainSystem.to_dict())
        assert isinstance(createdMainSystem, MainSystem)
        assert createdMainSystem == self.mainSystem
        assert createdMainSystem.checksum == self.mainSystem.checksum

        with self.assertRaises(TypeError):
            MainSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MainSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        assert MainSystem.__init_from_json__(self.mainSystem.to_json()) == self.mainSystem

        with self.assertRaises(TypeError):
            MainSystem.__init_from_json__(False)
        with self.assertRaises(json.JSONDecodeError):
            MainSystem.__init_from_json__("{invalid_json")

    def test__init_from_bytes__(self):
        assert MainSystem.__init_from_bytes__(self.mainSystem.to_bytes()) == self.mainSystem

        with self.assertRaises(TypeError):
            MainSystem.__init_from_bytes__("not_bytes")
        with self.assertRaises(UnicodeDecodeError):
            MainSystem.__init_from_bytes__(b"\xff\xfe")

    """properties tests"""
    def test_readonly_attributes(self):
        for attributeName in ["systemName", "systemMachine", "systemMacAddress", "systemIp", "systemBootDatetime", "systemDatetime", "systemComponents"]:
            value = getattr(self.mainSystem, attributeName)

            with self.assertRaises(PermissionError):
                setattr(self.mainSystem, attributeName, value)

    """search methods tests"""
    def test_search_system_components(self):
        components = self.mainSystem.search_system_components()
        assert list(components.keys()) == ["processor", "operatingSystem", "ram", "stockages"]
        assert isinstance(components["processor"], MainProcessor)
        assert isinstance(components["operatingSystem"], MainOperatingSystem)
        assert isinstance(components["ram"], MainRam)
        assert len(components["stockages"]) == 2

        for stockage in components["stockages"]:
            assert isinstance(stockage, MainSystemStockage)
            assert stockage.systemId == 1

    def test_search_system_informations(self):
        self.informations["name"] = "renamed-computer"
        assert self.mainSystem.search_system_informations() == True
        assert self.mainSystem.systemName == "renamed-computer"

    """refresh methods tests"""
    def test_refresh(self):
        self.informations["ip"] = "198.51.100.8"
        graphicCard = SystemComponent(componentName="card", componentType="graphicCard")
        assert self.mainSystem.add_component("graphicCard", graphicCard) == True
        oldProcessor = self.mainSystem.systemComponents["processor"]

        assert self.mainSystem.refresh() == True
        assert self.mainSystem.systemIp == "198.51.100.8"
        assert self.mainSystem.systemComponents["processor"] is not oldProcessor
        # the component added by the user is kept
        assert self.mainSystem.systemComponents["graphicCard"] is graphicCard

        self.mainSystem.lock()
        assert self.mainSystem.refresh() == False

    """update methods tests"""
    def test_update(self):
        assert self.mainSystem.update({"description": "updated", "systemName": "forged"}) == True
        assert self.mainSystem.description == "updated"
        assert self.mainSystem.systemName == "office-computer"
        assert self.mainSystem.update({"systemName": "forged"}) == False

    """trans type methods tests"""
    def test_from_dict(self):
        target = MainSystem(readOnly=False)
        assert target.from_dict(self.mainSystem.to_dict()) == True
        assert target == self.mainSystem
        assert target.from_dict({}) == False
        assert target == self.mainSystem

    """base methods tests"""
    def test__str__(self):
        assert "systemComponents: ['processor', 'operatingSystem', 'ram', 'stockages']" in str(self.mainSystem)
