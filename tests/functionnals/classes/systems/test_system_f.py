"""extra import"""
import unittest
from datetime import datetime, timezone

"""core imports"""
from classes.systems.system import *

class Test_system_f(unittest.TestCase):
    """
        functional testing class of the System

            test scenarios:
                transmission_then_clone
                change_of_a_component
                component_without_its_own_class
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

    def test_scenario_transmission_then_clone(self):
        received = self.system

        for number in range(3):
            received = System.__init_from_bytes__(received.to_bytes())

        assert received == self.system
        assert received.checksum == self.system.checksum
        assert isinstance(received.systemComponents["ram"], Ram)
        assert isinstance(received.systemComponents["stockages"][1], SystemStockage)

        clone = received.clone(readOnly=False)
        assert clone.uuid != received.uuid
        assert list(clone.systemComponents.keys()) == ["processor", "ram", "stockages"]

    def test_scenario_change_of_a_component(self):
        newProcessor = Processor(componentName="new processor", processorCoreCount=16)
        checksum = self.system.checksum

        assert self.system.remove_component("processor") == True
        assert self.system.add_component("processor", newProcessor) == True
        assert self.system.systemComponents["processor"].processorCoreCount == 16
        assert self.system.checksum != checksum

    def test_scenario_component_without_its_own_class(self):
        graphicCard = SystemComponent(componentName="card", componentType="graphicCard")
        assert self.system.add_component("graphicCard", graphicCard) == True

        received = System.__init_from_json__(self.system.to_json())
        assert received.systemComponents["graphicCard"] == graphicCard
        assert received.systemComponents["graphicCard"].componentType == "graphicCard"
