"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioAccessEvents.scenarioInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioInspected
    target = ScenarioTarget()
