"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioTagsEvent
    target = ScenarioTarget()
