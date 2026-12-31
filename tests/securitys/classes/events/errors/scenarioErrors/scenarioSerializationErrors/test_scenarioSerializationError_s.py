"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.scenarioSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioSerializationError
    target = ScenarioTarget()
