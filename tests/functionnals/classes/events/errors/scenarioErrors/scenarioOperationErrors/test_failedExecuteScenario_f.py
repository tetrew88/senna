"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedExecuteScenario import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedExecuteScenario_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedExecuteScenario

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedExecuteScenario
    target = ScenarioTarget()
