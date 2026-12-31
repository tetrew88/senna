"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedCloneScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneScenarioAction
    target = ScenarioActionTarget()
