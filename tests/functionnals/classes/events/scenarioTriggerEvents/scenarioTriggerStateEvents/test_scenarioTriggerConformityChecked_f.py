"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerStateEvents.scenarioTriggerConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerConformityChecked
    target = ScenarioTriggerTarget()
