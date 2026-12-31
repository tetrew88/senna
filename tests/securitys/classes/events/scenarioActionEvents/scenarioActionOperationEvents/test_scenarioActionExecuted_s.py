"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionExecuted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionExecuted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionExecuted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionExecuted
    target = ScenarioActionTarget()
