"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionUnlocked
    target = ScenarioActionTarget()
