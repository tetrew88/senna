"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerTagRemoved
    target = ScenarioTriggerTarget()
