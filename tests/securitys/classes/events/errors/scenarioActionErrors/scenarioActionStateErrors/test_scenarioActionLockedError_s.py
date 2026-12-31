"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionLockedError
    target = ScenarioActionTarget()
