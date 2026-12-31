"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedCheckScenarios import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckScenarios_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckScenarios

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckScenarios
    target = ScenarioMonitorTarget()
