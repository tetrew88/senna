"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionLifeCycleErrors.failedInitializeScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeScenarioAction
    target = ScenarioActionTarget()
