"""extra import"""
import unittest

"""core imports"""
from classes.tools.homeAutomationTools.scenarioTool import *
from tests.commons.commonToolTests_s import *

class Test_scenarioTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTool

            test list:
                CommonToolTests_s
    """

    coreClass = ScenarioTool

    def setUp(self):
        self.lockedTool = ScenarioTool()