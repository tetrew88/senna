"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioConformityChecked
    target = ScenarioTarget()
