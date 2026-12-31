"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedUpdateScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateScenarioAction
    target = ScenarioActionTarget()
