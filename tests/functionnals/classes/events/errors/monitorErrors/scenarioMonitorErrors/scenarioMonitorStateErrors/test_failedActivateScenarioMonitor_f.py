"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedActivateScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateScenarioMonitor
    target = ScenarioMonitorTarget()
