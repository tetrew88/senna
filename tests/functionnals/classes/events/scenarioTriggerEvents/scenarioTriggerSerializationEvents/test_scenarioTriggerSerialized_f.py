"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerSerializationEvents.scenarioTriggerSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerSerialized
    target = ScenarioTriggerTarget()
