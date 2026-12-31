"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedExecuteScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedExecuteScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedExecuteScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedExecuteScenario
    target = ScenarioTarget()
