"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.failedAddScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddScenarioAction
    target = ScenarioTarget()
