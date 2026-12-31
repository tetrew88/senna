"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedLockScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockScenarioAction
    target = ScenarioActionTarget()
