"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionConformityChecked
    target = ScenarioActionTarget()
