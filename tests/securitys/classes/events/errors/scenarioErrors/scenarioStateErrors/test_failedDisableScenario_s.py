"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedDisableScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableScenario
    target = ScenarioTarget()
