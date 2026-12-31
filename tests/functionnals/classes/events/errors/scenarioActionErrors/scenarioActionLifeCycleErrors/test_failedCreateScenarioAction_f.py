"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedCreateScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateScenarioAction
    target = ScenarioActionTarget()
