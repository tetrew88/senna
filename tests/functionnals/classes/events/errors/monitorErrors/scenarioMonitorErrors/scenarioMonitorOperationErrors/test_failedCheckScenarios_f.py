"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.failedCheckScenarios import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckScenarios_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckScenarios

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckScenarios
    target = ScenarioMonitorTarget()
