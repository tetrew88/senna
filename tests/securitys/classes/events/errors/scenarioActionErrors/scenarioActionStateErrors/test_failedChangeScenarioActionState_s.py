"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedChangeScenarioActionState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioActionState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioActionState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioActionState
    target = ScenarioActionTarget()
