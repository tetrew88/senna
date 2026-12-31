"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.deviceScenarioTool import *
from tests.commons.commonToolTests_s import *

class Test_deviceScenarioTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the DeviceScenarioTool

            test list:
                CommonToolTests_s
    """

    coreClass = DeviceScenarioTool

    def setUp(self):
        self.lockedTool = DeviceScenarioTool()