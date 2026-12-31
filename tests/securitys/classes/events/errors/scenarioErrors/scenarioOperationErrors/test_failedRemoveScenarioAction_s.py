"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedRemoveScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveScenarioAction
    target = ScenarioTarget()
