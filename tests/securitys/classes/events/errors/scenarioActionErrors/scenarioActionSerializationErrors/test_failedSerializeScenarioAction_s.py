"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.failedSerializeScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeScenarioAction
    target = ScenarioActionTarget()
