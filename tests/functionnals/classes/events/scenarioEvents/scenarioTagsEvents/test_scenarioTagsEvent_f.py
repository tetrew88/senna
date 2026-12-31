"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioTagsEvents.scenarioTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioTagsEvent
    target = ScenarioTarget()
