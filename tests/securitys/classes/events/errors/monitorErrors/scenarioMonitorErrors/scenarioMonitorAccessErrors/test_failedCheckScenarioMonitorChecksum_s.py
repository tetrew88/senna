"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.failedCheckScenarioMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarioMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarioMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarioMonitorChecksum
    target = ScenarioMonitorTarget()
