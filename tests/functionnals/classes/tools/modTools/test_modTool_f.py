"""extra import"""
import os
import unittest

"""core imports"""
from classes.tools.modTools.modTool import *
from tests.commons.testHelpers.testMods import *

class Test_modTool_f(ModTests, unittest.TestCase):
    """
        functional testing class of the ModTool

            heritage:
                ModTests

            test scenarios:
                1. The tool is saved, transmitted and built again
                2. An author corrects its mod with the help of the errors, then the user authorizes it and it is loaded
                3. A new version of a mod must be authorized again
                4. Two mods have files with the same names
    """

    def test_scenario_serialization_pipeline(self):
        source = ModTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = ModTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum
        assert "toolName: exported tool" in str(received)

    def test_scenario_correction_of_a_mod(self):
        path = self.create_folder("clock", startFile="my-clock.py", sennaVersion="last")
        assert ModTool.find_mods(self.modsDirectory) == []
        assert ModTool.find_refused_mods(self.modsDirectory) == [path]
        assert len(ModTool.get_mod_errors(path)) == 2

        assert ModTool.write_mod_sheet(path, {"name": "clock", "startFile": "clock.py"}) == True
        assert ModTool.get_mod_errors(path) == ["startFile is not found"]

        self.write_file(os.path.join(path, "clock.py"), SIMPLE_CODE)
        assert ModTool.find_mods(self.modsDirectory) == [path]
        self.authorize_folder(path)
        assert ModTool.load_mod_class(path, Mod)["modClass"].__name__ == "TestedMod"

    def test_scenario_new_version(self):
        path = self.create_folder()
        firstChecksum = ModTool.get_mod_checksum(path)
        assert ModTool.authorize_mod(path, firstChecksum) == True

        self.write_file(os.path.join(path, "main.py"), SIMPLE_CODE + "\n# new version\n")
        assert ModTool.is_mod_authorized(path) == False

        # the content shown to the user is not the current one
        assert ModTool.authorize_mod(path, firstChecksum) == False
        assert ModTool.authorize_mod(path, ModTool.get_mod_checksum(path)) == True
        assert ModTool.is_mod_authorized(path) == True

    def test_scenario_same_names(self):
        code = "from .helper import NAME\nfrom classes.mods.mod import Mod\nclass TestedMod(Mod):\n    name = NAME\n"
        classes = []

        for name in ("weather", "clock"):
            path = self.create_folder(name, code)
            self.write_file(os.path.join(path, "helper.py"), f"NAME = {name!r}")
            self.authorize_folder(path)
            classes.append(ModTool.load_mod_class(path, Mod)["modClass"])

        assert [modClass.name for modClass in classes] == ["weather", "clock"]
