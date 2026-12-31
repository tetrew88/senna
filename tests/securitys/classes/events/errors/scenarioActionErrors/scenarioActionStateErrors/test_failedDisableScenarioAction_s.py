"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedDisableScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableScenarioAction
    target = ScenarioActionTarget()
