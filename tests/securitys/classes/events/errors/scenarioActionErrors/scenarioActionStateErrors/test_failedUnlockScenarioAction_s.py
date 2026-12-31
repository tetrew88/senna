"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedUnlockScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockScenarioAction
    target = ScenarioActionTarget()
