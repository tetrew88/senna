"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedLockScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockScenarioAction
    target = ScenarioActionTarget()
