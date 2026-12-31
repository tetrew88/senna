"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionError
    target = ScenarioActionTarget()
