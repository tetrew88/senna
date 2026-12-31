"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerStateChanged
    target = ScenarioTriggerTarget()
