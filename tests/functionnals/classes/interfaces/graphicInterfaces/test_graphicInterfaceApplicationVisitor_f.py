"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *

@unittest.skipIf(QT_IS_INSTALLED == False, QT_MISSING_TEXT)
class Test_graphicInterfaceApplicationVisitor_f(HomeTests, unittest.TestCase):
    """
        functional testing class of the GraphicInterfaceApplication shown to a visitor in a browser

            test scenarios:
                1. The screen and a visitor show the widget of the same application: a change made by one is seen by the other
    """

    def test_scenario_same_widget(self):
        screen = self.open_home()
        self.install()
        screen.show_widget("music", True)
        screen.open_application("music")
        self.wait_state("music", "running")
        visitor = self.create_home()
        visitor._webWindow = mock.Mock()
        visitor._homeMonitor = visitor.create_monitor()
        self.addCleanup(visitor.on_stop)
        assert visitor._homeMonitor.check() == True
        # the application writes its number at the end of its start
        assert self.wait_for(lambda: visitor.get_application_state("music") == "running", 20) == True
        assert visitor._homeMonitor.get_process_state("music") == ""
        visitor.refresh_clients()

        for home in (screen, visitor):
            assert self.wait_for(lambda: home._widgetClients["music"].get_description() != {}, 20) == True
        assert screen._widgetClients["music"].get_description()["elementName"] == visitor._widgetClients["music"].get_description()["elementName"]
