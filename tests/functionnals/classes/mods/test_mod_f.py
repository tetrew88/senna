"""extra import"""
import json
import unittest

"""core imports"""
from classes.events.event import Event
from classes.events.modEvents.modOperationEvents.modEnabled import ModEnabled
from classes.mods.mod import *
from tests.commons.testHelpers.testMods import *

class Test_mod_f(ModTests, unittest.TestCase):
    """
        functional testing class of the Mod

            heritage:
                ModTests

            test scenarios:
                1. The user sees the informations of a mod, authorizes it, then changes its sheet
                2. The informations of a mod are saved, then loaded
                3. An event about a mod is sent to another program
    """

    def test_scenario_authorization(self):
        mod = Mod.__init_from_directory__(self.create_folder(author="tetrew", description="add the weather"), readOnly=False)
        assert (mod.modAuthor, mod.modDescription, mod.is_authorized()) == ("tetrew", "add the weather", False)
        assert mod.authorize() == True

        # the mod can work without losing its authorization
        assert mod.write_log("work") == True
        assert mod.is_authorized() == True

        assert mod.update({"modVersion": "1.1.0", "modRequiredMods": ["garden"]}) == True
        assert mod.save_sheet() == True
        assert mod.is_authorized() == False
        assert mod.authorize() == True

    def test_scenario_saved_mod(self):
        path = self.create_folder(requiredMods=["garden"])
        mod = Mod.__init_from_directory__(path, readOnly=False)
        text = mod.to_json()

        # the saved informations are given, even if the files changed since
        assert ModTool.write_mod_sheet(path, {"name": "changed"}) == True
        loaded = Mod.__init_from_json__(text)
        assert loaded == mod
        assert (loaded.modName, loaded.modRequiredMods) == ("weather", ["garden"])
        assert loaded.reload() == True
        assert loaded.modName == "changed"

    def test_scenario_event(self):
        event = ModEnabled(readOnly=False)
        assert event.set_target_from_mod(Mod(modName="weather")) == True
        received = ClassRegistry().create_instance_from_dict(json.loads(event.to_json()), awaitedClass=Event)
        assert type(received) is ModEnabled
        assert received.targetModName == "weather"
