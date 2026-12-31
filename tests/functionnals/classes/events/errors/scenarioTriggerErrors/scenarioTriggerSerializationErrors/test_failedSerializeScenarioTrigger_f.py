"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.failedSerializeScenarioTrigger import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeScenarioTrigger_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeScenarioTrigger

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeScenarioTrigger
    target = ScenarioTriggerTarget()
