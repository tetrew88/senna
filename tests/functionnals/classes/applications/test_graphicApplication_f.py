"""extra import"""
import base64
import threading
import unittest

"""core imports"""
from tests.commons.testHelpers.testGraphicApplications import *
from classes.applications.widgets.widgetClient import WidgetClient

class Test_graphicApplication_f(GraphicApplicationTests, unittest.TestCase):
    """
        functional testing class of the GraphicApplication

            test scenarios:
                1. senna starts an application with a window in its own program, then stops it
                2. senna asks to the application to stop: the window closes
                3. The user installs the futuristic mod: the theme and the gauges change, then the mod is disabled
                4. The example "house" is used with the finger
                5. The home page sees the window of an application in its own program, asks its picture, then closes it
    """

    def test_scenario_real_program(self):
        application = self.create_application("window", GRAPHIC_CODE)
        assert application.start() == True
        assert self.wait_until(lambda: "application started" in self.read_log(application)) == True
        assert application.get_state() == APPLICATION_RUNNING
        assert application.stop() == True
        assert "ERROR" not in self.read_log(application)

    def test_scenario_shared_window(self):
        application = self.create_application("window", GRAPHIC_CODE)
        assert application.start() == True
        client = WidgetClient(applicationDirectory=application.applicationDirectory, readOnly=False)
        assert client.start() == True
        self.addCleanup(client.stop)
        assert self.wait_until(lambda: client.get_window_state().get("isVisible") == True) == True
        assert client.get_window_state()["picture"] == ""
        assert client.send_window_action(WINDOW_ACTION_PICTURE) == True
        assert self.wait_until(lambda: client.get_window_state().get("picture", "") != "") == True
        assert QtTool.read_picture(base64.b64decode(client.get_window_state()["picture"])) is not None
        assert client.send_window_action(WINDOW_ACTION_SHOW) == True
        assert client.send_window_action(WINDOW_ACTION_CLOSE) == True
        assert self.wait_until(lambda: client.get_window_state() == {}) == True
        assert self.wait_until(lambda: application.get_state() == APPLICATION_STOPPED) == True
        assert "ERROR" not in self.read_log(application)

    def test_scenario_stop(self):
        application = self.create_graphic_application()
        timer = threading.Timer(0.2, application.ask_stop)
        timer.start()
        application.on_start()
        assert application.is_stop_asked() == True
        timer.join()

    def test_scenario_mod(self):
        application = self.create_graphic_application()
        self.install_mod(application)
        application.enable_mods()
        GraphicElement.set_class_registry(application.get_class_registry())
        theme = application.create_theme()
        GraphicElement.set_graphic_theme(theme)
        assert (theme.themeName, theme.is_option_enabled("corners")) == ("spaceship", True)
        assert "mod enabled: spaceship" in self.read_log(application)

        # the gauge uses the part of the mod
        gauge = application.get_element_class("RoundGauge")(gaugeValue=50, readOnly=False)
        assert type(gauge.get_part("line")).__module__ != "classes.graphics.elements.parts.arcPart"
        picture = self.draw_in_picture(gauge.draw, 200, 200)
        assert picture.pixelColor(100, 2).alpha() != 0
        assert gauge.get_part("line").elementArea == [0, 0, 200, 200]

        application.end_window()
        assert application.get_mod_manager().enabledModsNames == []
        assert application.create_theme().themeName == BASIC_THEME_NAME

    def test_scenario_house(self):
        from classes.applications.application import Application
        from classes.tools.applicationTools.applicationTool import ApplicationTool

        directory = os.path.join(self.applicationsDirectory, "house")
        shutil.copytree(os.path.join(EXAMPLES_DIRECTORY, "applications", "house"), directory, ignore=shutil.ignore_patterns("__pycache__"))
        application = ApplicationTool.load_application_class(directory, Application).__init_from_directory__(directory, readOnly=False)
        application._window = application.create_window()
        widget = application.create_widget()
        application.create_content(application.get_window())
        assert application.get_window().open() == True

        element = application.get_element
        QTest.mouseClick(element("lightSwitch").get_widget(), Qt.MouseButton.LeftButton)
        assert (element("lightGauge").gaugeValue, element("lightSlider").sliderValue) == (0, 0)

        # the widget of the home page shows the same light, and changes it too
        assert (widget.get_element("widgetGauge").gaugeValue, widget.get_element("widgetSwitch").switchIsOn) == (0, False)
        assert widget.get_element("widgetSlider").receive_change(40) == True
        assert (element("lightGauge").gaugeValue, element("lightSwitch").switchIsOn) == (40, True)
        assert widget.get_element("widgetSlider").receive_change(0) == True
        QTest.mouseClick(element("lightSwitch").get_widget(), Qt.MouseButton.LeftButton)
        assert (element("lightGauge").gaugeValue, element("lightSlider").sliderValue) == (80, 80)

        QTest.mouseClick(element("lightSlider").get_widget(), Qt.MouseButton.LeftButton)
        assert 45 < element("lightGauge").gaugeValue < 55

        QTest.mouseClick(element("hot").get_widget(), Qt.MouseButton.LeftButton)
        assert (element("hot").buttonIsMain, element("cold").buttonIsMain, element("airGauge").displayText) == (True, False, "Chaud")

        QTest.keyClicks(element("temperature")._field, "19")
        assert element("airGauge").gaugeValue == 19
        assert element("clock").displayText != ""
        assert self.receivedErrors == []
        application.end_window()
