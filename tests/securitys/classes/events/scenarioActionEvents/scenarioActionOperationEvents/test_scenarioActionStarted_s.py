"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionOperationEvents.scenarioActionStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionStarted
    target = ScenarioActionTarget()
