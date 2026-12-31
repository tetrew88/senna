"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerOperationEvents.scenarioTriggerOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerOperationEvent
    target = ScenarioTriggerTarget()
