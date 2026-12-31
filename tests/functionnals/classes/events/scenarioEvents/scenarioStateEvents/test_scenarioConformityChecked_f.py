"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioConformityChecked
    target = ScenarioTarget()
