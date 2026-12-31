"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioStateError
    target = ScenarioTarget()
