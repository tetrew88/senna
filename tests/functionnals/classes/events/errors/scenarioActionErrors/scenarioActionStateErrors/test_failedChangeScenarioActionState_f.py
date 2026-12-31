"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.failedChangeScenarioActionState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioActionState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioActionState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioActionState
    target = ScenarioActionTarget()
