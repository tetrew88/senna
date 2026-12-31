"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerSerializationErrors.scenarioTriggerSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerSerializationError
    target = ScenarioTriggerTarget()
