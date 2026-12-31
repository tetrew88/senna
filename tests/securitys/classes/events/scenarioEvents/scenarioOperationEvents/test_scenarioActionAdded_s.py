"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioOperationEvents.scenarioActionAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionAdded
    target = ScenarioTarget()
