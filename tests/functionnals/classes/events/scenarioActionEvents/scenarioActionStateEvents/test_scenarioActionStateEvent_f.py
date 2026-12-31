"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionStateEvent
    target = ScenarioActionTarget()
