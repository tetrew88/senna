"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionTagsEvents.scenarioActionTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionTagsEvent
    target = ScenarioActionTarget()
