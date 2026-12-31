"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerPriorityChanged
    target = ScenarioTriggerTarget()
