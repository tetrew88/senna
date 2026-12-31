"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioUnlocked
    target = ScenarioTarget()
