"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerAccessEvents.scenarioTriggerAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerAccessEvent
    target = ScenarioTriggerTarget()
