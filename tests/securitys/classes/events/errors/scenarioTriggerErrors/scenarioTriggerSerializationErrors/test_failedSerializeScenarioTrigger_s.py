"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.failedSerializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeScenarioTrigger_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeScenarioTrigger

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeScenarioTrigger
    target = ScenarioTriggerTarget()
