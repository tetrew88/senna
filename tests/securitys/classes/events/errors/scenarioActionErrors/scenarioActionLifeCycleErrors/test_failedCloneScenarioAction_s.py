"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedCloneScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneScenarioAction
    target = ScenarioActionTarget()
