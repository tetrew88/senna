"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerEvent
    target = ScenarioTriggerTarget()
