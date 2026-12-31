"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTriggerTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTriggerTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTriggerTagsEvent
    target = ScenarioTriggerTarget()
