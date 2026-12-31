"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionStateErrors.scenarioActionActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_scenarioActionActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ScenarioActionActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ScenarioActionActiveError
    target = ScenarioActionTarget()
