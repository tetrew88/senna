"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionOperationEvent
    target = ScenarioActionTarget()
