"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioStateEvent
    target = ScenarioTarget()
