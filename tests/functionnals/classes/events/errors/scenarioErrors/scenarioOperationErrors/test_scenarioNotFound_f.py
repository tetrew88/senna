"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioOperationErrors.scenarioNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioNotFound
    target = ScenarioTarget()
