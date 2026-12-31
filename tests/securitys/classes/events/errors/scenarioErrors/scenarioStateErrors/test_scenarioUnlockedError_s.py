"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioUnlockedError
    target = ScenarioTarget()
