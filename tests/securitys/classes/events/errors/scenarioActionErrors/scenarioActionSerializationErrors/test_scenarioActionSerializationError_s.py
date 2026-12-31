"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.scenarioActionSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_scenarioActionSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ScenarioActionSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ScenarioActionSerializationError
    target = ScenarioActionTarget()
