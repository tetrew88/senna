"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.invalidScenarioMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidScenarioMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidScenarioMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidScenarioMonitorChecksum
    target = ScenarioMonitorTarget()
