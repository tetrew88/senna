"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedInitializeScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeScenarioAction
    target = ScenarioActionTarget()
