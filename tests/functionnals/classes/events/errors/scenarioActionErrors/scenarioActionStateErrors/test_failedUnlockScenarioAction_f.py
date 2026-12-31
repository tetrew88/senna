"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedUnlockScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockScenarioAction
    target = ScenarioActionTarget()
