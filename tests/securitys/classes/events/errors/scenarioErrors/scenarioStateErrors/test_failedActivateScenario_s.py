"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedActivateScenario import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateScenario_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateScenario

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateScenario
    target = ScenarioTarget()
