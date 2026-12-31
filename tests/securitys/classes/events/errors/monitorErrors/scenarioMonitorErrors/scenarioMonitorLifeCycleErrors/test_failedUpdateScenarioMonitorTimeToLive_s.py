"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedUpdateScenarioMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioMonitorTimeToLive
    target = ScenarioMonitorTarget()
