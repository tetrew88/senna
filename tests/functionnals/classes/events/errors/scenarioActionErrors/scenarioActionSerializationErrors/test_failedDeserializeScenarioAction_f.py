"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.failedDeserializeScenarioAction import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeScenarioAction_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeScenarioAction

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeScenarioAction
    target = ScenarioActionTarget()
