"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTriggerTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTriggerTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTriggerTagsEvent
    target = ScenarioTriggerTarget()
