"""extra import"""
import os
import unittest

"""core imports"""
from classes.events.modEvents.modOperationEvents.modEnabled import ModEnabled
from classes.mods.mod import *
from tests.commons.testHelpers.testMods import *

class Test_mod_s(ModTests, unittest.TestCase):
    """
        security testing class of the Mod

            heritage:
                ModTests

            test scenarios:
                1. The code of the user is never executed by the class which describes the mod
                2. The folder and the description are never in an event
                3. A text can not write a false line
                4. A false saved mod does not give an authorization
    """

    def test_security_code_never_executed(self):
        proof = os.path.join(self.directory, "executed.txt")
        mod = Mod.__init_from_directory__(self.create_folder(code=f"open({proof!r}, 'w').close()"), readOnly=False)
        assert (mod.authorize(), mod.reload(), mod.save_sheet()) == (True, True, True)
        mod.on_enable()
        assert os.path.exists(proof) == False

    def test_security_informations_never_in_an_event(self):
        mod = Mod(modDirectory=self.directory, modName="weather", modDescription="valeur-secrete")
        event = ModEnabled(readOnly=False)
        assert event.set_target_from_mod(mod) == True
        for text in (str(event), str(event.to_dict())):
            assert os.path.basename(self.directory) not in text
            assert "valeur-secrete" not in text

    def test_security_texts_on_several_lines(self):
        mod = Mod.__init_from_directory__(self.create_folder(), readOnly=False)
        for name in ("modName", "modVersion", "modAuthor", "modDescription", "modSennaVersion"):
            for text in ("a\nERROR false line", "a\r", "a\u202eb"):
                with self.assertRaises(TypeError):
                    setattr(mod, name, text)
        with self.assertRaises(TypeError):
            mod.modRequiredMods = ["a\nERROR false line"]

        # the log keeps each message on only one line
        assert mod.write_log("message\nERROR false line") == True
        assert len(self.read_log(mod.modDirectory).splitlines()) == 1

    def test_security_false_saved_mod(self):
        path = self.create_folder()
        data = Mod.__init_from_directory__(path).to_dict() | {"modState": "enabled", "isAuthorized": True}
        mod = Mod.__init_from_dict__(data)
        assert mod.modState == "enabled"
        assert mod.is_authorized() == False

        manager = ModManager(readOnly=False)
        assert mod.unlock() == True
        assert manager.add_mod(mod) == True
        assert manager.enabledModsNames == []
        assert manager.enable_mod("weather") == False
