"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testGraphicApplications import *

class Test_graphicApplication_s(GraphicApplicationTests, unittest.TestCase):
    """
        security testing class of the GraphicApplication

            test list:
                mod not authorized
                mod changed after its authorization
                error in create_content
                error in a method called by the window
                window and mods never saved
    """

    def test_mod_not_authorized(self):
        application = self.create_graphic_application()
        self.install_mod(application, isAuthorized=False)
        application.enable_mods()
        assert application.create_theme().themeName == BASIC_THEME_NAME
        assert "mod not authorized: spaceship" in self.read_log(application)

    def test_changed_mod(self):
        application = self.create_graphic_application()
        self.install_mod(application)

        with open(application.get_data_path(os.path.join(GRAPHIC_MODS_FOLDER_NAME, "spaceship", "mod.py")), "a", encoding="utf-8") as file:
            file.write("raise RuntimeError('the code must not be executed')")

        application.enable_mods()
        assert application.get_mod_manager().enabledModsNames == []

    def test_error_in_create_content(self):
        class BadApplication(GraphicApplication):
            def create_content(self, window):
                raise ValueError("bad content")

        application = self.create_graphic_application(BadApplication)

        with self.assertRaises(ValueError):
            application.on_start()

        # the window and the timers are cleaned
        assert application._timers == []
        assert application.get_window().get_widget() is None

    def test_error_in_a_method(self):
        application = self.create_graphic_application()

        def fail():
            raise ValueError("bad method")

        application.repeat(fail, 0.01)
        application.repeat(application.ask_stop, 0.3)
        application.on_start()
        assert "ValueError: bad method" in self.read_log(application)

    def test_values_never_saved(self):
        application = self.create_graphic_application()
        application._window = application.create_window()
        application.get_mod_manager()
        assert "GraphicWindow" not in str(application.to_dict())
        assert "ModManager" not in str(application.to_dict())
