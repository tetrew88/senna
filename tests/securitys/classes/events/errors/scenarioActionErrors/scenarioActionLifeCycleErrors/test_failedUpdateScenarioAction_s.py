"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateScenarioAction
    target = ScenarioActionTarget()
