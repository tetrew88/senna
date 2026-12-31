"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedUnlockScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockScenarioMonitor
    target = ScenarioMonitorTarget()
