"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.failedDeserializeScenarioAction import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeScenarioAction_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeScenarioAction

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeScenarioAction
    target = ScenarioActionTarget()
