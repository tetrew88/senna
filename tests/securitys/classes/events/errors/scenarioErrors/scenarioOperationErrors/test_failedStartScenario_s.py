"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedStartScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartScenario
    target = ScenarioTarget()
