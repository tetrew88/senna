"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerTagAdded
    target = ScenarioTriggerTarget()
