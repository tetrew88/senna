"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.failedChangeScenarioState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeScenarioState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeScenarioState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeScenarioState
    target = ScenarioTarget()
