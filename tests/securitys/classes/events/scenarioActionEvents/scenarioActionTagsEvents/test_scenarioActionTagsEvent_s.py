"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionTagsEvent
    target = ScenarioActionTarget()
