"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.failedDeserializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeScenarioTrigger
    target = ScenarioTriggerTarget()
