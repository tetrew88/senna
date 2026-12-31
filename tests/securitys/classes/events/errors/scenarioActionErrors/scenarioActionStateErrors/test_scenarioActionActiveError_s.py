"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionActiveError
    target = ScenarioActionTarget()
