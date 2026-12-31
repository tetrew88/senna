"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.scenarioTriggerSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerSerializationError
    target = ScenarioTriggerTarget()
