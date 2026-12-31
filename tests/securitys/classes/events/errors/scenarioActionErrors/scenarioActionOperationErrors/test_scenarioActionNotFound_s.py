"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionNotFound
    target = ScenarioActionTarget()
