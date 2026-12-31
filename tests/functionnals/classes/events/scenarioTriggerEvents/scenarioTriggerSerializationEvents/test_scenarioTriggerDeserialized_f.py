"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerDeserialized
    target = ScenarioTriggerTarget()
