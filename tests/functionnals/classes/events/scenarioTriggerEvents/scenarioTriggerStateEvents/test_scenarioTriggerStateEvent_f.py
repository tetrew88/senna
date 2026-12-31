"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerStateEvent
    target = ScenarioTriggerTarget()
