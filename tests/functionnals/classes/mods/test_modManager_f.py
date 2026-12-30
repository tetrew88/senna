"""extra import"""
import json
import os
import unittest

"""core imports"""
from classes.events.event import Event
from classes.mods.modManager import *
from tests.commons.testHelpers.testMods import *

class Test_modManager_f(ModTests, unittest.TestCase):
    """
        functional testing class of the ModManager

            heritage:
                ModTests

            test scenarios:
                1. The user authorizes its mods, they are enabled again at the next start of the program
                2. A mod adds an event, the program creates it and sends it to another program
                3. A mod replaces a class of senna, then the class of senna comes back
                4. A mod crashes during its work: the others continue, and it stays disabled at the next start
                5. A mod uses the class of another mod
                6. A new version of a mod is installed without stopping the program
    """

    def test_scenario_authorization_and_new_start(self):
        self.create_folder("garden", requiredMods=["weather"])
        self.create_folder("weather")
        manager = self.create_manager()
        assert manager.enable_mods() == []
        assert manager.read_events() == [("ModNotAuthorized", "garden"), ("ModNotAuthorized", "weather")]

        for name in manager.get_unauthorized_mods():
            assert manager.authorize_mod(name) == True
        assert manager.enable_mod("garden") == True
        assert manager.enabledModsNames == ["weather", "garden"]
        assert manager.disable_mods() == True

        # new manager: like after a new start of the program
        manager = self.create_manager()
        assert manager.enable_mods() == ["weather", "garden"]
        assert manager.disable_mod("garden") == True

        manager = self.create_manager()
        assert manager.enable_mods() == ["weather"]

    def test_scenario_event_of_a_mod(self):
        self.create_folder("rain", CLASS_CODE)
        sender = self.create_manager("rain")
        receiver = self.create_manager()
        assert (sender.enable_mods(), receiver.enable_mods()) == (["rain"], ["rain"])

        event = sender.classRegistry.get_class("RainDetected")(event="rain detected")
        name = sender.classRegistry.get_class_name(event)
        received = receiver.classRegistry.create_instance_from_dict(json.loads(event.to_json()), name, Event)
        assert type(received).__name__ == "RainDetected"
        assert received.event == "rain detected"

        # a program which disabled the mod refuses the event
        assert receiver.disable_mod("rain") == True
        assert receiver.classRegistry.create_instance_from_dict(json.loads(event.to_json()), name, Event) is None

    def test_scenario_replaced_class(self):
        code = "from classes.mods.mod import Mod\nfrom classes.networks.hosts.host import Host as SennaHost\nclass Host(SennaHost):\n    color = 'blue'\nclass TestedMod(Mod):\n    def on_enable(self):\n        self.register_class(Host, replaceClass=True)\n"
        self.create_folder("blueHost", code)
        registry = ClassRegistry(readOnly=False)
        coreClass = registry.get_class("Host")
        manager = self.create_manager("blueHost")
        assert manager.set_class_registry(registry) == True

        assert manager.enable_mod("blueHost") == True
        assert registry.get_class("Host").color == "blue"
        assert issubclass(registry.get_class("Host"), coreClass)
        assert manager.disable_mod("blueHost") == True
        assert registry.get_class("Host") is coreClass

    def test_scenario_crash(self):
        self.create_folder("clock")
        self.create_folder("weather")
        manager = self.create_manager("clock", "weather")
        assert manager.enable_mods() == ["clock", "weather"]

        assert manager.call_mod("weather", "divide", 0) is None
        assert manager.call_mod("clock", "divide", 5) == 2
        assert manager.enabledModsNames == ["clock"]

        manager = self.create_manager()
        assert manager.enable_mods() == ["clock"]

        # the user tries again
        assert manager.enable_mod("weather") == True
        assert self.create_manager().enable_mods() == ["clock", "weather"]

    def test_scenario_class_of_another_mod(self):
        code = "from classes.mods.mod import Mod\nclass TestedMod(Mod):\n    def on_enable(self):\n        self.register_class(type('StormDetected', (self.get_class('RainDetected'),), {}))\n"
        self.create_folder("rain", CLASS_CODE)
        self.create_folder("astorm", code, requiredMods=["rain"])
        manager = self.create_manager("rain", "astorm")
        assert manager.enable_mods() == ["rain", "astorm"]
        assert issubclass(manager.classRegistry.get_class("StormDetected"), manager.classRegistry.get_class("RainDetected"))

        assert manager.disable_mod("rain") == True
        assert manager.classRegistry.modClasses == {}

    def test_scenario_new_version(self):
        path = self.create_folder()
        manager = self.create_manager("weather")
        assert manager.enable_mod("weather") == True
        self.write_file(os.path.join(path, "main.py"), SIMPLE_CODE.replace("10 / number", "100 / number"))

        # the code already loaded continues
        assert manager.call_mod("weather", "divide", 2) == 5
        assert manager.disable_mod("weather") == True
        assert manager.enable_mod("weather") == False
        assert manager.authorize_mod("weather") == False

        assert manager.find_mods() == []
        assert manager.authorize_mod("weather") == True
        assert manager.enable_mod("weather") == True
        assert manager.call_mod("weather", "divide", 2) == 50
