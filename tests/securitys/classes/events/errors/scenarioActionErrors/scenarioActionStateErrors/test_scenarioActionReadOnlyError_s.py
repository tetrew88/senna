"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionReadOnlyError
    target = ScenarioActionTarget()
