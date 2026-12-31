"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedStartScenarioMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartScenarioMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartScenarioMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartScenarioMonitor
    target = ScenarioMonitorTarget()
