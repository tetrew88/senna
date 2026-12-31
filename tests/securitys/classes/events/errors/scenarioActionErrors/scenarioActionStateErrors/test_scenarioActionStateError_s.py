"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionStateError
    target = ScenarioActionTarget()
