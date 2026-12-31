"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionAccessEvents.scenarioActionInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionInspected
    target = ScenarioActionTarget()
