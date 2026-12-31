"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioInactiveError
    target = ScenarioTarget()
