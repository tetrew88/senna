"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedCreateScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateScenarioAction
    target = ScenarioActionTarget()
