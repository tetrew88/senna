"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.invalidScenarioMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidScenarioMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidScenarioMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidScenarioMonitorChecksum
    target = ScenarioMonitorTarget()
