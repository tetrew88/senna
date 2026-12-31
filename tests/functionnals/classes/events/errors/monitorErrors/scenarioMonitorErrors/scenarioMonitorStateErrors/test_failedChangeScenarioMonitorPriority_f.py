"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedChangeScenarioMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioMonitorPriority
    target = ScenarioMonitorTarget()
