"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedChangeScenarioState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeScenarioState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeScenarioState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeScenarioState
    target = ScenarioTarget()
