"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionSerializationErrors.scenarioActionSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionSerializationError
    target = ScenarioActionTarget()
