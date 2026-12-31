"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorAccessErrors.failedCheckScenarioMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarioMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarioMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarioMonitorChecksum
    target = ScenarioMonitorTarget()
