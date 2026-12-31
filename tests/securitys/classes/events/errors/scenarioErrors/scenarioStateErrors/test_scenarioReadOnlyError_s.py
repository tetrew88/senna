"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioStateErrors.scenarioReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioReadOnlyError
    target = ScenarioTarget()
