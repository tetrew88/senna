"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioStateEvents.scenarioLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioLocked
    target = ScenarioTarget()
