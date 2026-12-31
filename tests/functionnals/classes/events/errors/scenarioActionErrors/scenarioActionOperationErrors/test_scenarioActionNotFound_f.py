"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionOperationErrors.scenarioActionNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionNotFound
    target = ScenarioActionTarget()
