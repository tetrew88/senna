"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioLockedError
    target = ScenarioTarget()
