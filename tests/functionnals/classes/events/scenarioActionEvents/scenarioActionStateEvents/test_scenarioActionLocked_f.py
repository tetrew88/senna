"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionStateEvents.scenarioActionLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionLocked
    target = ScenarioActionTarget()
