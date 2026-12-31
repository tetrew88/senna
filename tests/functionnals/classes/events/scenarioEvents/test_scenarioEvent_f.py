"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioEvent
    target = ScenarioTarget()
