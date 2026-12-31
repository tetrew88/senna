"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioOperationEvent
    target = ScenarioTarget()
