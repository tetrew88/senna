"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.failedResetScenarioMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetScenarioMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetScenarioMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetScenarioMonitorTimeToLive
    target = ScenarioMonitorTarget()
