"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionUnlockedError
    target = ScenarioActionTarget()
