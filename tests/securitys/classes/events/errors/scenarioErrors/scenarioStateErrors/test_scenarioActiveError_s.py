"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActiveError
    target = ScenarioTarget()
