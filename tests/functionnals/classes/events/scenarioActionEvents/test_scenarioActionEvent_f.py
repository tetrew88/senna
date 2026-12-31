"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionEvent
    target = ScenarioActionTarget()
