"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionConformityChecked
    target = ScenarioActionTarget()
