"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioSerializationErrors.scenarioSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioSerializationError
    target = ScenarioTarget()
