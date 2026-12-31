"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.failedDeserializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeScenarioTrigger
    target = ScenarioTriggerTarget()
