"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedResetScenarioMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetScenarioMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetScenarioMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetScenarioMonitorTimeToLive
    target = ScenarioMonitorTarget()
